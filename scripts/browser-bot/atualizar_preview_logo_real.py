import os

def atualizar_preview_com_logo_real():
    html_content = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Smart Care Campinas - Cards com Logo Oficial</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Poppins', sans-serif; }
  body { background: #070D18; color: #fff; padding: 40px 20px; }
  h1 { text-align: center; margin-bottom: 8px; font-size: 32px; color: #5CE1E6; letter-spacing: 1px; }
  p.subtitle { text-align: center; color: #94A3B8; margin-bottom: 40px; font-size: 15px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 40px; max-width: 1400px; margin: 0 auto; }

  .instagram-card {
    width: 360px;
    height: 520px;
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

  .card-top-bar {
    background: #070D18;
    padding: 10px 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid rgba(92, 225, 230, 0.2);
  }

  .brand-logo-container {
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .brand-logo-img {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    object-fit: cover;
    border: 1px solid #5CE1E6;
    background: #fff;
  }

  .brand-text {
    display: flex;
    flex-direction: column;
  }

  .brand-name {
    font-size: 11px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: 0.5px;
    text-transform: uppercase;
  }

  .brand-sub {
    font-size: 9px;
    color: #5CE1E6;
    font-weight: 600;
  }

  .card-date {
    font-size: 10px;
    color: #5CE1E6;
    font-weight: 600;
    background: rgba(92, 225, 230, 0.1);
    padding: 4px 8px;
    border-radius: 6px;
  }

  .card-image-area {
    width: 100%;
    height: 170px;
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
    height: 40px;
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
    font-size: 17px;
    font-weight: 700;
    line-height: 1.25;
    color: #FFFFFF;
    margin-bottom: 6px;
  }

  .card-desc {
    font-size: 11.5px;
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

  <h1>Smart Care Campinas — Cards com Logo Oficial</h1>
  <p class="subtitle">Integrando a identidade visual oficial da pasta da marca em cada card da semana</p>

  <div class="grid">

    <!-- SEGUNDA -->
    <div class="instagram-card">
      <div class="card-top-bar">
        <div class="brand-logo-container">
          <img src="marcas/Smart Care/logo/smartcare-logo-colorido.png" alt="Smart Care Logo" class="brand-logo-img" onerror="this.src='marcas/Smart Care/Logo tecnológico Smart Care Campinas.png'">
          <div class="brand-text">
            <span class="brand-name">Smart Care</span>
            <span class="brand-sub">Campinas</span>
          </div>
        </div>
        <div class="card-date">09/11 · Seg</div>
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
      <div class="card-top-bar">
        <div class="brand-logo-container">
          <img src="marcas/Smart Care/logo/smartcare-logo-colorido.png" alt="Smart Care Logo" class="brand-logo-img">
          <div class="brand-text">
            <span class="brand-name">Smart Care</span>
            <span class="brand-sub">Campinas</span>
          </div>
        </div>
        <div class="card-date">10/11 · Ter (Afiliado)</div>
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
      <div class="card-top-bar">
        <div class="brand-logo-container">
          <img src="marcas/Smart Care/logo/smartcare-logo-colorido.png" alt="Smart Care Logo" class="brand-logo-img">
          <div class="brand-text">
            <span class="brand-name">Smart Care</span>
            <span class="brand-sub">Campinas</span>
          </div>
        </div>
        <div class="card-date">11/11 · Qua</div>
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
      <div class="card-top-bar">
        <div class="brand-logo-container">
          <img src="marcas/Smart Care/logo/smartcare-logo-colorido.png" alt="Smart Care Logo" class="brand-logo-img">
          <div class="brand-text">
            <span class="brand-name">Smart Care</span>
            <span class="brand-sub">Campinas</span>
          </div>
        </div>
        <div class="card-date">12/11 · Qui (Afiliado)</div>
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
      <div class="card-top-bar">
        <div class="brand-logo-container">
          <img src="marcas/Smart Care/logo/smartcare-logo-colorido.png" alt="Smart Care Logo" class="brand-logo-img">
          <div class="brand-text">
            <span class="brand-name">Smart Care</span>
            <span class="brand-sub">Campinas</span>
          </div>
        </div>
        <div class="card-date">13/11 · Sex</div>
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
    print(f"Preview com logo oficial atualizado em: {caminho}")

if __name__ == "__main__":
    atualizar_preview_com_logo_real()
