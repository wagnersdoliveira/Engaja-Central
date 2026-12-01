// =====================================================================
//  Engaja Ferramentas - servidor MCP (streamable HTTP) para o Continue
//  Ferramentas: pesquisar_web, ler_pagina, salvar_memoria,
//               buscar_memoria, listar_memorias, apagar_memoria
//  Usa o OmniRoute local para a busca na web. Sem dependencias externas.
//  Rodar:  node servidor-ferramentas.mjs
//  Endereco para o Continue:  http://IP-DO-SERVIDOR:20129/mcp?key=CHAVE
// =====================================================================
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const PORT = Number(process.env.FERRAMENTAS_PORT || 20129);
const OMNI = process.env.OMNIROUTE_URL || 'http://127.0.0.1:20128';
const KEY = process.env.OMNIROUTE_KEY || 'sk-8832d526e9ee2d05-8b9813-58d9f0d7';
const DIR = path.join(os.homedir(), '.omniroute-ferramentas');
const MEM = path.join(DIR, 'memoria.json');
fs.mkdirSync(DIR, { recursive: true });

const log = (...a) => console.log(new Date().toISOString(), ...a);

// ---------- memoria (arquivo JSON compartilhado entre os computadores) ----------
function lerMem() { try { return JSON.parse(fs.readFileSync(MEM, 'utf8')); } catch { return []; } }
function gravarMem(itens) {
  const tmp = MEM + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(itens, null, 2), 'utf8');
  fs.renameSync(tmp, MEM);
}
const norm = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

// ---------- ferramentas ----------
const TOOLS = [
  { name: 'pesquisar_web', description: 'Pesquisa na internet e retorna titulos, links e resumos atuais. Use para noticias, precos, dados recentes ou qualquer fato que possa ter mudado.',
    inputSchema: { type: 'object', properties: { consulta: { type: 'string', description: 'O que pesquisar' }, quantidade: { type: 'number', description: 'Numero de resultados (1-10, padrao 5)' } }, required: ['consulta'] } },
  { name: 'ler_pagina', description: 'Abre uma pagina da internet (URL) e retorna o texto dela. Use depois de pesquisar_web para ler um resultado em detalhe.',
    inputSchema: { type: 'object', properties: { url: { type: 'string', description: 'Endereco completo, comecando com http' } }, required: ['url'] } },
  { name: 'salvar_memoria', description: 'Guarda uma informacao duravel para lembrar em conversas futuras (preferencias, decisoes, contexto de projetos). Nao guarde senhas ou chaves.',
    inputSchema: { type: 'object', properties: { texto: { type: 'string' }, tags: { type: 'array', items: { type: 'string' } } }, required: ['texto'] } },
  { name: 'buscar_memoria', description: 'Procura informacoes guardadas em conversas anteriores. Use no inicio de tarefas para recuperar contexto.',
    inputSchema: { type: 'object', properties: { consulta: { type: 'string' } }, required: ['consulta'] } },
  { name: 'listar_memorias', description: 'Lista as informacoes guardadas mais recentes.',
    inputSchema: { type: 'object', properties: { limite: { type: 'number' } } } },
  { name: 'apagar_memoria', description: 'Apaga uma memoria pelo id (somente quando o usuario pedir).',
    inputSchema: { type: 'object', properties: { id: { type: 'string' } }, required: ['id'] } },
];

async function pesquisarWeb({ consulta, quantidade = 5 }) {
  const n = Math.max(1, Math.min(10, Number(quantidade) || 5));
  const r = await fetch(`${OMNI}/v1/search`, { method: 'POST', headers: { Authorization: `Bearer ${KEY}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ query: consulta, max_results: n }), signal: AbortSignal.timeout(45000) });
  if (!r.ok) throw new Error(`Busca falhou (HTTP ${r.status})`);
  const d = await r.json();
  const res = (d.results || []).slice(0, n);
  if (!res.length) return `Nenhum resultado para "${consulta}".`;
  return res.map((x, i) => `${i + 1}. ${x.title || '(sem titulo)'}\n   ${x.url}\n   ${(x.snippet || x.content || '').toString().slice(0, 400)}`).join('\n\n');
}

function htmlParaTexto(h) {
  return h.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ').replace(/<noscript[\s\S]*?<\/noscript>/gi, ' ')
    .replace(/<(br|p|div|li|h[1-6]|tr)[^>]*>/gi, '\n').replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'")
    .replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n\n').trim();
}

async function lerPagina({ url }) {
  if (!/^https?:\/\//i.test(url || '')) throw new Error('URL precisa comecar com http:// ou https://');
  const u = new URL(url);
  if (/^(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.|0\.0\.0\.0)/.test(u.hostname)) throw new Error('Enderecos da rede interna nao sao permitidos.');
  const r = await fetch(url, { headers: { 'User-Agent': 'Mozilla/5.0 (Engaja Ferramentas)' }, redirect: 'follow', signal: AbortSignal.timeout(30000) });
  const tipo = r.headers.get('content-type') || '';
  if (!r.ok) throw new Error(`Pagina respondeu HTTP ${r.status}`);
  if (!/text|html|json|xml/.test(tipo)) return `A URL retornou um arquivo do tipo ${tipo}, que nao e texto.`;
  const txt = await r.text();
  const limpo = /html/.test(tipo) ? htmlParaTexto(txt) : txt;
  return limpo.length > 15000 ? limpo.slice(0, 15000) + '\n\n[... pagina cortada em 15.000 caracteres]' : limpo;
}

function salvarMemoria({ texto, tags = [] }) {
  const itens = lerMem();
  const item = { id: Date.now().toString(36), texto: String(texto).slice(0, 2000), tags, criado: new Date().toISOString() };
  itens.push(item); gravarMem(itens);
  return `Memoria salva (id ${item.id}).`;
}
function buscarMemoria({ consulta }) {
  const termos = norm(consulta).split(/\s+/).filter((t) => t.length > 2);
  const itens = lerMem().map((m) => ({ m, s: termos.reduce((a, t) => a + (norm(m.texto + ' ' + (m.tags || []).join(' ')).includes(t) ? 1 : 0), 0) }))
    .filter((x) => x.s > 0).sort((a, b) => b.s - a.s).slice(0, 10);
  if (!itens.length) return 'Nenhuma memoria encontrada.';
  return itens.map(({ m }) => `[${m.id}] ${m.texto}${m.tags?.length ? ' #' + m.tags.join(' #') : ''} (${m.criado.slice(0, 10)})`).join('\n');
}
function listarMemorias({ limite = 20 }) {
  const itens = lerMem().slice(-Math.max(1, Math.min(100, Number(limite) || 20))).reverse();
  if (!itens.length) return 'Nenhuma memoria guardada ainda.';
  return itens.map((m) => `[${m.id}] ${m.texto} (${m.criado.slice(0, 10)})`).join('\n');
}
function apagarMemoria({ id }) {
  const itens = lerMem(); const resto = itens.filter((m) => m.id !== id);
  if (resto.length === itens.length) return `Nao encontrei a memoria ${id}.`;
  gravarMem(resto); return `Memoria ${id} apagada.`;
}

const HANDLERS = { pesquisar_web: pesquisarWeb, ler_pagina: lerPagina, salvar_memoria: salvarMemoria, buscar_memoria: buscarMemoria, listar_memorias: listarMemorias, apagar_memoria: apagarMemoria };

// ---------- protocolo MCP (JSON-RPC sobre HTTP) ----------
async function tratar(msg) {
  const { id, method, params } = msg;
  if (id === undefined || id === null) return null; // notificacao
  const ok = (result) => ({ jsonrpc: '2.0', id, result });
  const erro = (code, message) => ({ jsonrpc: '2.0', id, error: { code, message } });
  switch (method) {
    case 'initialize':
      return ok({ protocolVersion: params?.protocolVersion || '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: 'engaja-ferramentas', version: '1.0.0' } });
    case 'ping': return ok({});
    case 'tools/list': return ok({ tools: TOOLS });
    case 'tools/call': {
      const fn = HANDLERS[params?.name];
      if (!fn) return erro(-32602, `Ferramenta desconhecida: ${params?.name}`);
      try {
        const texto = await fn(params.arguments || {});
        log('ferramenta', params.name, 'ok');
        return ok({ content: [{ type: 'text', text: String(texto) }] });
      } catch (e) {
        log('ferramenta', params.name, 'erro', e.message);
        return ok({ content: [{ type: 'text', text: `Erro: ${e.message}` }], isError: true });
      }
    }
    case 'resources/list': return ok({ resources: [] });
    case 'prompts/list': return ok({ prompts: [] });
    default: return erro(-32601, `Metodo nao suportado: ${method}`);
  }
}

function autorizado(req, url) {
  const h = req.headers.authorization || '';
  return h === `Bearer ${KEY}` || url.searchParams.get('key') === KEY;
}

http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname === '/saude') { res.writeHead(200, { 'Content-Type': 'application/json' }); return res.end('{"ok":true}'); }
  if (url.pathname !== '/mcp') { res.writeHead(404); return res.end(); }
  if (!autorizado(req, url)) { res.writeHead(401, { 'Content-Type': 'application/json' }); return res.end('{"error":"chave invalida"}'); }
  if (req.method === 'GET') { res.writeHead(405, { Allow: 'POST' }); return res.end(); }
  if (req.method === 'DELETE') { res.writeHead(200); return res.end(); }
  if (req.method !== 'POST') { res.writeHead(405); return res.end(); }
  let corpo = '';
  for await (const c of req) { corpo += c; if (corpo.length > 2e6) { res.writeHead(413); return res.end(); } }
  let msg;
  try { msg = JSON.parse(corpo); } catch { res.writeHead(400, { 'Content-Type': 'application/json' }); return res.end('{"jsonrpc":"2.0","id":null,"error":{"code":-32700,"message":"JSON invalido"}}'); }
  const lote = Array.isArray(msg) ? msg : [msg];
  const respostas = (await Promise.all(lote.map(tratar))).filter(Boolean);
  if (!respostas.length) { res.writeHead(202); return res.end(); }
  res.writeHead(200, { 'Content-Type': 'application/json', 'Mcp-Session-Id': 'engaja' });
  res.end(JSON.stringify(Array.isArray(msg) ? respostas : respostas[0]));
}).listen(PORT, '0.0.0.0', () => log(`Engaja Ferramentas ouvindo na porta ${PORT} (OmniRoute: ${OMNI})`));
