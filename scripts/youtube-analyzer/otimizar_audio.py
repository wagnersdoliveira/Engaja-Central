import os
import subprocess
import argparse

def converter_para_web(input_path, output_path=None):
    if not os.path.exists(input_path):
        print(f"[-] Arquivo não encontrado: {input_path}")
        return

    if not output_path:
        base, _ = os.path.splitext(input_path)
        output_path = f"{base}_web.mp4"

    print(f"[+] Re-codificando '{input_path}' para o padrão web (H.264 / AAC) para tocar com áudio no VS Code...")

    # Comando ffmpeg para converter vídeo para H.264 e áudio para AAC (compatível com HTML5 / VS Code)
    cmd = [
        "ffmpeg", "-i", input_path,
        "-c:v", "libx264", "-preset", "fast", "-crf", "22",
        "-c:a", "aac", "-b:a", "192k",
        "-y", output_path
    ]

    try:
        subprocess.run(cmd, check=True)
        print(f"[+] Vídeo otimizado com sucesso! Salvo em: {output_path}")
        print("[+] Agora você pode abrir este arquivo novo no VS Code e o áudio funcionará perfeitamente.")
    except Exception as e:
        print(f"[-] Erro ao converter o vídeo com ffmpeg: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Otimiza vídeos para reprodução com áudio no VS Code.")
    parser.add_argument("--input", required=True, help="Caminho do arquivo de vídeo original")
    parser.add_argument("--output", default=None, help="Caminho do arquivo de saída opcional")
    args = parser.parse_args()

    converter_para_web(args.input, args.output)
