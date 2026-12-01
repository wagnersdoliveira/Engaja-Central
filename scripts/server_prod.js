const express = require('express');
const path = require('path');

const app = express();
const PORT = 3005;
const ROOT_DIR = path.resolve(__dirname, '..');

app.use(express.static(path.join(ROOT_DIR, 'Sistemas-Dev5', 'omnihub-engaja', 'dist')));
app.use(express.static(ROOT_DIR));

app.get(/.*/, (req, res) => {
    res.sendFile(path.join(ROOT_DIR, 'Sistemas-Dev5', 'omnihub-engaja', 'dist', 'index.html'));
});

app.listen(PORT, '127.0.0.1', () => {
    console.log(`[Engaja Hub] Rodando em http://127.0.0.1:${PORT}`);
});
