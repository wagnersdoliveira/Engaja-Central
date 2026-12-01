const express = require('express');
const path = require('path');

const app = express();
const PORT = 3005;
const ROOT_DIR = path.resolve(__dirname, '..');

app.use(express.static(path.join(ROOT_DIR, 'ui')));
app.use(express.static(ROOT_DIR));

app.get('/', (req, res) => {
    res.sendFile(path.join(ROOT_DIR, 'ui', 'omnihub_dashboard.html'));
});

app.get('/api/status', (req, res) => {
    res.json({ status: 'Online', queueActive: true, timestamp: new Date() });
});

app.listen(PORT, '127.0.0.1', () => {
    console.log(`[Engaja Central] Servidor Express rodando em http://127.0.0.1:${PORT}`);
});
