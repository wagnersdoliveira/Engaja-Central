const fs = require('fs');
const path = require('path');
const dir = 'marcas/fashion/entregas/black-friday';
if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });

// Card 1
const svg1 = `<svg width="1080" height="1350" xmlns="http://www.w3.org/2000/svg">
  <rect width="1080" height="1350" fill="#FBE7D7"/>
  <rect x="80" y="120" width="920" height="720" rx="24" fill="#FFFFFF"/>
  <text x="540" y="480" font-family="sans-serif" font-size="32" fill="#888888" text-anchor="middle">[ Foto Real do Produto - Boticário / Eudora ]</text>
  
  <rect x="80" y="80" width="280" height="60" rx="30" fill="#AA4A4A"/>
  <text x="220" y="120" font-family="sans-serif" font-weight="bold" font-size="24" fill="#FFFFFF" text-anchor="middle">ESPECIAL BLACK FRIDAY</text>

  <text x="80" y="940" font-family="sans-serif" font-weight="bold" font-size="52" fill="#552525">Antecipe seus presentes</text>
  <text x="80" y="1010" font-family="sans-serif" font-weight="bold" font-style="italic" font-size="52" fill="#F574AC">com inteligência</text>

  <text x="80" y="1100" font-family="sans-serif" font-weight="bold" font-size="40" fill="#AA4A4A">Kits Exclusivos Disponíveis</text>
  <text x="80" y="1160" font-family="sans-serif" font-size="32" fill="#333333">WhatsApp: (19) 97129-8930</text>

  <text x="540" y="1280" font-family="sans-serif" font-weight="bold" font-size="24" fill="#552525" text-anchor="middle">@_fashion_store_campinas_  |  Campinas/SP</text>
</svg>`;

// Card 2
const svg2 = `<svg width="1080" height="1350" xmlns="http://www.w3.org/2000/svg">
  <rect width="1080" height="1350" fill="#FBE7D7"/>
  <rect x="80" y="120" width="920" height="720" rx="24" fill="#FFFFFF"/>
  <text x="540" y="480" font-family="sans-serif" font-size="32" fill="#888888" text-anchor="middle">[ Foto Real do Produto - Pronta-Entrega ]</text>
  
  <rect x="80" y="80" width="280" height="60" rx="30" fill="#AA4A4A"/>
  <text x="220" y="120" font-family="sans-serif" font-weight="bold" font-size="24" fill="#FFFFFF" text-anchor="middle">BLACK FRIDAY</text>

  <text x="80" y="940" font-family="sans-serif" font-weight="bold" font-size="52" fill="#552525">Garantia de economia</text>
  <text x="80" y="1010" font-family="sans-serif" font-weight="bold" font-style="italic" font-size="52" fill="#F574AC">e sofisticação</text>

  <text x="80" y="1100" font-family="sans-serif" font-weight="bold" font-size="40" fill="#AA4A4A">Pronta-Entrega em Campinas</text>
  <text x="80" y="1160" font-family="sans-serif" font-size="32" fill="#333333">WhatsApp: (19) 97129-8930</text>

  <text x="540" y="1280" font-family="sans-serif" font-weight="bold" font-size="24" fill="#552525" text-anchor="middle">@_fashion_store_campinas_  |  Campinas/SP</text>
</svg>`;

// Card 3
const svg3 = `<svg width="1080" height="1350" xmlns="http://www.w3.org/2000/svg">
  <rect width="1080" height="1350" fill="#FBE7D7"/>
  <rect x="80" y="120" width="920" height="720" rx="24" fill="#FFFFFF"/>
  <text x="540" y="480" font-family="sans-serif" font-size="32" fill="#888888" text-anchor="middle">[ Foto Real do Produto - Kits Limitados ]</text>
  
  <rect x="80" y="80" width="280" height="60" rx="30" fill="#AA4A4A"/>
  <text x="220" y="120" font-family="sans-serif" font-weight="bold" font-size="24" fill="#FFFFFF" text-anchor="middle">ESTOQUE LIMITADO</text>

  <text x="80" y="940" font-family="sans-serif" font-weight="bold" font-size="52" fill="#552525">Exclusividade para</text>
  <text x="80" y="1010" font-family="sans-serif" font-weight="bold" font-style="italic" font-size="52" fill="#F574AC">quem decide rápido</text>

  <text x="80" y="1100" font-family="sans-serif" font-weight="bold" font-size="40" fill="#AA4A4A">Kits Exclusivos Black Friday</text>
  <text x="80" y="1160" font-family="sans-serif" font-size="32" fill="#333333">WhatsApp: (19) 97129-8930</text>

  <text x="540" y="1280" font-family="sans-serif" font-weight="bold" font-size="24" fill="#552525" text-anchor="middle">@_fashion_store_campinas_  |  Campinas/SP</text>
</svg>`;

fs.writeFileSync(path.join(dir, 'card_black_friday_1.svg'), svg1);
fs.writeFileSync(path.join(dir, 'card_black_friday_2.svg'), svg2);
fs.writeFileSync(path.join(dir, 'card_black_friday_3.svg'), svg3);
console.log('Todos os SVGs da Black Friday gerados com sucesso.');
