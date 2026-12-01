#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
simular-continue.py - Roda um comando do Continue (/post, /semana...) fora do VS Code,
com o MESMO modelo, as MESMAS regras e o MESMO texto do comando do ~/.continue/config.yaml.
Serve para testar e ajustar regras/comandos. Não publica nem agenda nada.

Uso:
  python3 simular-continue.py post "smartcare formatação de notebook lento"
  python3 simular-continue.py semana "engaja" --modelo Engaja-Agente

Ferramentas oferecidas ao modelo (como no Continue): read_file, ls, create_new_file,
run_terminal_command. Por segurança, só roda comandos da rotina (engaja.py, cores.py,
html2png, ls, date, cat, code) e só grava dentro de ~/Documents/Engaja-Central.
"""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HOME = Path.home()
CENTRAL = HOME / "Documents" / "Engaja-Central"
KIT = HOME / "Documents" / "OmniRoute-Kit"
CFG = HOME / ".continue" / "config.yaml"
PERMITIDOS = ("python3", "ls", "date", "cat", "code", str(KIT / "skills" / "html2png"), "~/Documents/OmniRoute-Kit/skills/html2png")


def ler_yaml(caminho):
    """Lê o config.yaml do Continue com o Ruby do sistema (o macOS não traz PyYAML)."""
    r = subprocess.run(["/usr/bin/ruby", "-ryaml", "-rjson", "-e",
                        "puts JSON.generate(YAML.load_file(ARGV[0]))", str(caminho)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def chamar(base, chave, modelo, mensagens, ferramentas):
    corpo = {"model": modelo, "messages": mensagens, "tools": ferramentas, "max_tokens": 6000,
             "reasoning_effort": "low"}
    req = urllib.request.Request(base + "/chat/completions", json.dumps(corpo).encode(),
                                 {"Authorization": "Bearer " + chave, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=240) as r:
        return json.load(r)


def caminho_ok(p):
    p = Path(os.path.expanduser(p))
    if not p.is_absolute():
        p = CENTRAL / p
    return p.resolve()


def executar(nome, args):
    try:
        if nome == "read_file":
            p = caminho_ok(args["filepath"])
            return p.read_text(encoding="utf-8")[:20000]
        if nome == "ls":
            p = caminho_ok(args.get("dirPath", "."))
            return "\n".join(sorted(x.name + ("/" if x.is_dir() else "") for x in p.iterdir()))
        if nome == "create_new_file":
            p = caminho_ok(args["filepath"])
            if CENTRAL.resolve() not in p.parents:
                return "Erro: só é permitido gravar dentro de " + str(CENTRAL)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(args["contents"], encoding="utf-8")
            return f"Arquivo criado: {p}"
        if nome == "run_terminal_command":
            cmd = args["command"]
            primeiro = shlex.split(cmd)[0] if cmd.strip() else ""
            if not primeiro.startswith(PERMITIDOS) or re.search(r"[;&|`]|\$\(|\brm\b|\bmv\b", cmd.replace(">>", "")):
                return "Comando bloqueado pelo simulador (fora da rotina): " + cmd
            if ">>" in cmd and str(CENTRAL) not in os.path.expanduser(cmd) and "Engaja-Central" not in cmd:
                return "Comando bloqueado: >> só para arquivos da Engaja-Central"
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300, cwd=CENTRAL)
            return (r.stdout + r.stderr)[-6000:] or f"(sem saída, código {r.returncode})"
    except Exception as e:
        return f"Erro: {e}"
    return "Ferramenta desconhecida"


FERRAMENTAS = [
    {"type": "function", "function": {"name": "read_file", "description": "Lê um arquivo de texto.",
     "parameters": {"type": "object", "properties": {"filepath": {"type": "string"}}, "required": ["filepath"]}}},
    {"type": "function", "function": {"name": "ls", "description": "Lista uma pasta.",
     "parameters": {"type": "object", "properties": {"dirPath": {"type": "string"}}}}},
    {"type": "function", "function": {"name": "create_new_file", "description": "Cria um arquivo com o conteúdo dado.",
     "parameters": {"type": "object", "properties": {"filepath": {"type": "string"}, "contents": {"type": "string"}},
                    "required": ["filepath", "contents"]}}},
    {"type": "function", "function": {"name": "run_terminal_command", "description": "Roda um comando no terminal (pasta atual: a Engaja-Central).",
     "parameters": {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}}},
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comando", help="nome do comando sem a barra (post, semana, proximo...)")
    ap.add_argument("pedido", help="o que vem depois do comando")
    ap.add_argument("--modelo", default="Engaja-Agente")
    ap.add_argument("--passos", type=int, default=25)
    ap.add_argument("--log", help="salva a conversa completa em JSON")
    a = ap.parse_args()

    cfg = ler_yaml(CFG)
    prompt = next((p["prompt"] for p in cfg["prompts"] if p["name"] == a.comando), None)
    if not prompt:
        sys.exit("Comando não encontrado no config.yaml: " + a.comando)
    modelo_cfg = next(m for m in cfg["models"] if m.get("model") == a.modelo or m["name"] == a.modelo)
    base, chave = modelo_cfg["apiBase"], modelo_cfg["apiKey"]
    sistema = "\n".join(f"- {r}" for r in cfg["rules"])
    sistema += f"\n\nPasta de trabalho aberta no VS Code: {CENTRAL}. Hoje: {time.strftime('%A %d/%m/%Y %H:%M')}."
    msgs = [{"role": "system", "content": sistema},
            {"role": "user", "content": prompt + "\n\n" + a.pedido}]
    for passo in range(a.passos):
        resp = chamar(base, chave, a.modelo, msgs, FERRAMENTAS)
        msg = resp["choices"][0]["message"]
        msgs.append({k: v for k, v in msg.items() if k in ("role", "content", "tool_calls")})
        chamadas = msg.get("tool_calls") or []
        if not chamadas:
            print(f"\n=== RESPOSTA FINAL ({resp.get('model')}, {passo + 1} passos) ===\n{msg.get('content')}")
            break
        for c in chamadas:
            nome = c["function"]["name"]
            try:
                args = json.loads(c["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            saida = executar(nome, args)
            resumo = json.dumps(args, ensure_ascii=False)[:160]
            print(f"[{passo + 1}] {nome} {resumo} -> {saida[:200].replace(chr(10), ' ')}")
            msgs.append({"role": "tool", "tool_call_id": c["id"], "content": saida})
    else:
        print("Parou: limite de passos atingido.")
    if a.log:
        Path(a.log).write_text(json.dumps(msgs, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
