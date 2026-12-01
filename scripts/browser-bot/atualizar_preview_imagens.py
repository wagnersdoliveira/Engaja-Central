import os

def gerar_html_cards_com_imagens():
    html_content = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Smart Care Campinas - Cards Visuais da Semana</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Poppins', sans-serif; }
  body { background: #070D18; color: #fff; padding: 40px 20px; }
  h1 { text-align: center; margin-bottom: 8px; font-size: 32px; color: #5CE1E6; letter-spacing: 1px; }
  p.subtitle { text-align: center; color: #94A3B8; margin-bottom: 40px; font-size: 15px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 40px; max-width: 1400px; margin: 0 auto; }

  .instagram-card {
    width: 360px;
    height: 480px;
    background: #0D1A2C;
    border-radius: 16px;
    overflow: hidden;
    position: relative;
    box-shadow: 0 15px 35px rgba(0,0,0,0.7);
    border: 2px solid #5CE1E6;
    display: flex;
    flex-direction: column;
    margin: 0 auto;
  }

  .card-header {
    background: #5CE1E6;
    color: #0D1A2C;
    padding: 8px 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-weight: 800;
    font-size: 10px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    z-index: 2;
  }

  .card-brand {
    background: #0D1A2C;
    color: #5CE1E6;
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 9px;
    font-weight: 800;
  }

  .card-image-area {
    width: 100%;
    height: 180px;
    position: relative;
    overflow: hidden;
  }

  .card-image-area img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: brightness(0.85);
  }

  .image-overlay {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 50px;
    background: linear-gradient(to top, #0D1A2C, transparent);
  }

  .card-body {
    flex: 1;
    padding: 16px 20px 20px 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: #0D1A2C;
  }

  .card-tagline {
    font-size: 10px;
    font-weight: 700;
    color: #5CE1E6;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 4px;
  }

  .card-title {
    font-size: 18px;
    font-weight: 700;
    line-height: 1.25;
    color: #FFFFFF;
    margin-bottom: 8px;
  }

  .card-desc {
    font-size: 12px;
    color: #CBD5E1;
    line-height: 1.35;
    margin-bottom: 10px;
  }

  .card-footer {
    border-top: 1px solid rgba(255,255,255,0.15);
    padding-top: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 10px;
    color: #5CE1E6;
    font-weight: 600;
  }
</style>
</head>
<body>

  <h1>Smart Care Campinas — Cards Visuais com Imagens</h1>
  <p class="subtitle">Prévia oficial dos posts da semana com imagens reais de suporte técnico, hardware e home office</p>

  <div class="grid">

    <!-- SEGUNDA -->
    <div class="instagram-card">
      <div class="card-header">
        <span>Segunda-feira · 09/11</span>
        <span class="card-brand">SMART CARE</span>
      </div>
      <div class="card-image-area">
        <img src="https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?auto=format&fit=crop&w=800&q=80" alt="Manutenção de Notebook">
        <div class="image-overlay"></div>
      </div>
      <div class="card-body">
        <div>
          <div class="card-tagline">Manutenção Preventiva</div>
          <div class="card-title">Notebook travando ou esquentando muito?</div>
          <div class="card-desc">O acúmulo de poeira e pasta térmica ressecada sufocam o processador e derrubam sua produtividade.</div>
        </div>
        <div class="card-footer">
          <span>📲 Agende: (19) 98182-1478</span>
          <span>@smartcare.campinas</span>
        </div>
      </div>
    </div>

    <!-- TERÇA -->
    <div class="instagram-card">
      <div class="card-header">
        <span>Terça-feira · 10/11</span>
        <span class="card-brand">AFILIADO ML</span>
      </div>
      <div class="card-image-area">
        <img src="https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=800&q=80" alt="SSD NVMe Hardware">
        <div class="image-overlay"></div>
      </div>
      <div class="card-body">
        <div>
          <div class="card-tagline">Upgrade de Performance</div>
          <div class="card-title">Dobre a velocidade do seu notebook antigo!</div>
          <div class="card-desc">Substitua o HD mecânico por um SSD NVMe de alta velocidade e faça seu computador voar.</div>
        </div>
        <div class="card-footer">
          <span>🔗 Link no Achados Hub</span>
          <span>Mercado Livre</span>
        </div>
      </div>
    </div>

    <!-- QUARTA -->
    <div class="instagram-card">
      <div class="card-header">
        <span>Quarta-feira · 11/11</span>
        <span class="card-brand">SMART CARE</span>
      </div>
      <div class="card-image-area">
        <img src="https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?auto=format&fit=crop&w=800&q=80" alt="Segurança e Software">
        <div class="image-overlay"></div>
      </div>
      <div class="card-body">
        <div>
          <div class="card-tagline">Cuidado Técnico</div>
          <div class="card-title">O perigo dos "otimizadores" milagrosos de PC</div>
          <div class="card-desc">Softwares gratuitos duvidosos trazem malwares e corrompem o seu sistema. Conte com quem entende.</div>
        </div>
        <div class="card-footer">
          <span>📲 Agende: (19) 98182-1478</span>
          <span>@smartcare.campinas</span>
        </div>
      </div>
    </div>

    <!-- QUINTA -->
    <div class="instagram-card">
      <div class="card-header">
        <span>Quinta-feira · 12/11</span>
        <span class="card-brand">AFILIADO ML</span>
      </div>
      <div class="card-image-area">
        <img src="https://images.unsplash.com/photo-1593642632823-8f785ba67e45?auto=format&fit=crop&w=800&q=80" alt="Home Office e Ergonomia">
        <div class="image-overlay"></div>
      </div>
      <div class="card-body">
        <div>
          <div class="card-tagline">Ergonomia & Home Office</div>
          <div class="card-title">Dores nas costas trabalhando no notebook?</div>
          <div class="card-desc">Conheça os suportes ergonômicos ajustáveis que salvam sua postura e protegem seu equipamento.</div>
        </div>
        <div class="card-footer">
          <span>🔗 Link no Achados Hub</span>
          <span>Mercado Livre</span>
        </div>
      </div>
    </div>

    <!-- SEXTA -->
    <div class="instagram-card">
      <div class="card-header">
        <span>Sexta-feira · 13/11</span>
        <span class="card-brand">SMART CARE</span>
      </div>
      <div class="card-image-area">
        <img src="https://images.unsplash.com/photo-1531403009284-440f080d1e12?auto=format&fit=crop&w=800&q=80" alt="Trabalho e Produtividade">
        <div class="image-overlay"></div>
      </div>
      <div class="card-body">
        <div>
          <div class="card-tagline">Agenda Aberta</div>
          <div class="card-title">Vai esperar o seu computador parar de vez?</div>
          <div class="card-desc">Garanta sua manutenção preventiva para a próxima semana e evite surpresas nos seus prazos.</div>
        </div>
        <div class="card-footer">
          <span>📲 Agende: (19) 98182-1478</span>
          <span>@smartcare.campinas</span>
        </div>
      </div>
    </div>

  </div>

</body>
</html>
"""
    caminho = "preview_cards_smartcare.html"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Preview com imagens atualizado em: {caminho}")

if __name__ == "__main__":
    gerar_html_cards_com_imagens()
