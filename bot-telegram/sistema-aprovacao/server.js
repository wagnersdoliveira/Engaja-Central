// AVISO: DESATIVADO em 25/11/2026.
// O fluxo de envio/aprovação oficial é o Entregador de Cards (E:\Engaja-Central\_ferramentas\entregador-cards\).
// O painel consolidado é a Central Engaja (porta 5600).
// Porta alterada para 3001 para evitar conflito caso seja reativado manualmente.
const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();
const PORT = 3001;

app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, 'public')));
app.use('/marcas', express.static(path.resolve(__dirname, '../../marcas')));

function getMarcasData() {
  const marcasDir = path.resolve(__dirname, '../../marcas');
  if (!fs.existsSync(marcasDir)) return [];
  const marcas = fs.readdirSync(marcasDir).filter(f => {
    const p = path.join(marcasDir, f);
    return fs.statSync(p).isDirectory() && f !== 'PMG';
  });
  
  let result = [];
  marcas.forEach(marca => {
    const entregasDir = path.join(marcasDir, marca, 'entregas');
    let posts = [];
    if (fs.existsSync(entregasDir)) {
      const items = fs.readdirSync(entregasDir);
      items.forEach(item => {
        if (item.startsWith('.')) return;
        const itemPath = path.join(entregasDir, item);
        const stats = fs.statSync(itemPath);
        let imagePath = '';
        
        if (stats.isDirectory()) {
          const subFiles = fs.readdirSync(itemPath).filter(sf => sf.endsWith('.png') || sf.endsWith('.jpg') || sf.endsWith('.webp'));
          if (subFiles.length > 0) {
            imagePath = `/marcas/${marca}/entregas/${item}/${subFiles[0]}`;
          }
        } else if (item.endsWith('.png') || item.endsWith('.jpg') || item.endsWith('.webp')) {
          imagePath = `/marcas/${marca}/entregas/${item}`;
        }
        
        if (imagePath) {
          posts.push({
            id: `${marca}_${item}`.replace(/[^a-zA-Z0-9_]/g, '_'),
            marca: marca,
            nome: item,
            imagem: imagePath,
            status: 'pendente',
            legenda: `Confira nossas novidades e soluções exclusivas!\n\nFale com a gente: (19) 98182-1478.\n\n#${marca} #MarketingDigital #Campinas #Negocios #Empreendedorismo`
          });
        }
      });
    }
    if (posts.length > 0) {
      result.push({ marca, posts });
    }
  });
  return result;
}

app.get('/api/marcas', (req, res) => {
  res.json(getMarcasData());
});

app.post('/api/acao', (req, res) => {
  const { postId, acao, legenda, dataAgendamento } = req.body;
  console.log(`Ação recebida para ${postId}: ${acao}`, { legenda, dataAgendamento });
  res.json({ success: true, message: `Post atualizado com status: ${acao}` });
});

app.listen(PORT, () => {
  console.log(`🚀 Sistema de Aprovação rodando em http://localhost:${PORT}`);
});
