import os

def gerar_html_cards_smartcare():
    html_content = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Smart Care Campinas - Cards da Semana</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Poppins', sans-serif; }
  body { background: #070D18; color: #fff; padding: 40px 20px; }
  h1 { text-align: center; margin-bottom: 8px; font-size: 32px; color: #5CE1E6; letter-spacing: 1px; }
  p.subtitle { text-align: center; color: #94A3B8; margin-bottom: 40px; font-size: 15px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 40px; max-width: 1400px; margin: 0 auto; }

  .instagram-card {
    width: 360px;
    height: 450px;
    background: #0D1A2C;
    border-radius: 16px;
    overflow: hidden;
    position: relative;
    box-shadow: 0 15px 35px rgba(0,0,0,0.6);
    border: 2px solid #5CE1E6;
    display: flex;
    flex-direction: column;
    margin: 0 auto;
  }

  .card-header {
    background: #5CE1E6;
    color: #0D1A2C;
    padding: 10px 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-weight: 800;
    font-size: 11px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }

  .card-brand {
    background: #0D1A2C;
    color: #5CE1E6;
    padding: 3px 8px;
    border-radius: 6px;
    font-size: 10px;
    font-weight: 800;
  }

  .card-body {
    flex: 1;
    padding: 24px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: linear-gradient(135deg, #0D1A2C 0%, #132238 100%);
  }

  .card-tagline {
    font-size: 11px;
    font-weight: 700;
    color: #5CE1E6;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
  }

  .card-title {
    font-size: 22px;
    font-weight: 700;
    line-height: 1.3;
    color: #FFFFFF;
    margin-bottom: 12px;
  }

  .card-desc {
    font-size: 13px;
    color: #CBD5E1;
    line-height: 1.4;
    margin-bottom: 16px;
  }

  .card-footer {
    border-top: 1px solid rgba(255,255,255,0.15);
    padding-top: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 11px;
    color: #5CE1E6;
    font-weight: 600;
  }
</style>
</head>
<body>

  <h1>Smart Care Campinas — Cards da Semana</h1>
  <p class="subtitle">Prévia visual oficial dos posts programados (Foco em Computadores, Notebooks, Mac e Afiliados)</p>

  <div class="grid">

    <!-- SEGUNDA -->
    <div class="instagram-card">
      <div class="card-header">
        <span>Segunda-feira · 09/11</span>
        <span class="card-brand">SMART CARE</span>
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
    print(f"Preview criado em: {caminho}")

if __name__ == "__main__":
    gerar_html_cards_smartcare()
