const express = require('express');
const path = require('path');
const Database = require('./database/db.js');
const SchedulerWorker = require('./scheduler/worker.js');

const app = express();
app.use(express.json());
app.use(express.static(path.join(__dirname, 'ui')));

// Porta alterada de 3000 para 3090 para evitar conflitos de porta no ambiente.
// O painel principal das redes segue na Central Engaja: http://localhost:5600.
const PORT = process.env.PORT || 3090;

app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'ui', 'index.html'));
});

app.get('/api/posts', (req, res) => {
  res.json(Database.getPosts());
});

app.post('/api/posts', (req, res) => {
  const newPost = Database.savePost(req.body);
  res.status(201).json(newPost);
});

app.get('/api/status', (req, res) => {
  res.json({ status: 'Online', queueActive: true, timestamp: new Date() });
});

SchedulerWorker.init();

app.listen(PORT, () => {
  console.log(`Engaja Hub rodando localmente em http://localhost:${PORT}`);
});
