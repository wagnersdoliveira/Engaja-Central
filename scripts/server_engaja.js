const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 3005;
const FILE_PATH = path.join(__dirname, '../ui/omnihub_dashboard.html');

const server = http.createServer((req, res) => {
    // Rota simples para API de status ou posts se necessário
    if (req.url === '/api/status') {
        res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
        res.end(JSON.stringify({ status: 'Online', queueActive: true, timestamp: new Date() }));
        return;
    }

    fs.readFile(FILE_PATH, 'utf8', (err, content) => {
        if (err) {
            res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
            res.end('Erro ao carregar o painel Engaja Empresas: ' + err.message);
        } else {
            res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
            res.end(content);
        }
    });
});

server.listen(PORT, '127.0.0.1', () => {
    console.log(`[Engaja Empresas] Servidor rodando em http://127.0.0.1:${PORT}`);
});
