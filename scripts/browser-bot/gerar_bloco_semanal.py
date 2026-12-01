import os
import datetime

def criar_posts_semana():
    hoje_dt = datetime.datetime.now()

    posts = [
        {
            "dia": "Segunda-feira (Dor & Produtividade)",
            "pasta_data": "2026-11-09",
            "titulo": "Notebook travando ou esquentando?",
            "conteúdo": """# Post de Segunda-Feira — Smart Care Campinas
**Tema:** Notebook travando ou esquentando muito durante o trabalho?
**WhatsApp para Agendamento:** (19) 98182-1478

## Legenda para o Instagram:
Seu notebook desliga sozinho ou parece uma verdadeira turbina de avião quando você abre poucas abas? 🛑💻

Isso não é normal. O acúmulo de poeira e a pasta térmica ressecada sufocam o processador, causando lentidão extrema, travamentos e risco de queimar componentes caros.

Na **Smart Care**, cuidamos do seu computador ou Mac com diagnóstico preciso, limpeza preventiva profissional e troca de pasta térmica. ⚡

Não deixe seu equipamento te deixar na mão bem no meio dos prazos!

📲 Mande **AGENDAR** no direct ou fale direto pelo WhatsApp (19) 98182-1478 para garantir sua manutenção esta semana.

#SmartCare #AssistenciaTecnica #ManutencaoDeNotebook #ConsertoDeComputador #Campinas #NotebookLento #MacBookCampinas
"""
        },
        {
            "dia": "Terça-feira (Monetização Afiliado — Mercado Livre)",
            "pasta_data": "2026-11-10",
            "titulo": "Upgrade de SSD NVMe",
            "conteúdo": """# Post de Terça-Feira — Smart Care Campinas (Afiliado Mercado Livre)
**Tema:** Dobre a velocidade do seu notebook antigo sem gastar em um computador novo.
**Vitrine:** Achados Hub / Mercado Livre

## Legenda para o Instagram:
Seu notebook antigo está demorando minutos só para ligar? 🐢💻

Antes de pensar em gastar uma fortuna em um computador novo, existe um upgrade que muda 100% o desempenho da sua máquina: a troca do HD antigo por um **SSD NVMe de alta velocidade**. 🚀

O sistema inicia em segundos, os programas abrem instantaneamente e você ganha anos de vida útil no seu equipamento.

💡 Separamos os melhores modelos de SSDs e acessórios testados e aprovados com envio rápido no Mercado Livre.

🔗 Acesse o **Achados Hub** no link da nossa bio e garanta o seu com total segurança!

#SmartCare #SSD #UpgradeDeNotebook #DicasTech #MercadoLivre #HomeOffice #Campinas
"""
        },
        {
            "dia": "Quarta-feira (Solução Técnica)",
            "pasta_data": "2026-11-11",
            "titulo": "O mito do limpador de PC milagroso",
            "conteúdo": """# Post de Quarta-Feira — Smart Care Campinas (Solução Técnica)
**Tema:** O perigo de usar programas piratas ou "otimizadores milagrosos".
**WhatsApp para Agendamento:** (19) 98182-1478

## Legenda para o Instagram:
Você já baixou algum programa "milagroso" prometendo dobrar a velocidade do seu PC com um clique? ⚠️ Cuidado!

A grande maioria desses softwares gratuitos traz malwares ocultos, enche seu computador de anúncios ou até corrompe os arquivos do Windows.

Otimização de verdade exige conhecimento técnico: limpeza de cache do sistema, remoção segura de processos em segundo plano, verificação de integridade de disco e checagem de vírus.

🛠️ Quer seu computador rodando liso e 100% seguro?

📲 Traga para quem entende. Agende sua avaliação técnica conosco em Campinas via WhatsApp: (19) 98182-1478.

#SmartCare #SegurancaDigital #ManutencaoDeComputador #Otimizacao #Campinas #SuporteTecnico
"""
        },
        {
            "dia": "Quinta-feira (Monetização Afiliado — Mercado Livre)",
            "pasta_data": "2026-11-12",
            "titulo": "Ergonomia e Suporte para Notebook",
            "conteúdo": """# Post de Quinta-Feira — Smart Care Campinas (Afiliado Mercado Livre)
**Tema:** Dores nas costas ou no punho trabalhando no notebook?
**Vitrine:** Achados Hub / Mercado Livre

## Legenda para o Instagram:
Trabalhar horas com a cabeça abaixada olhando para a tela do notebook é receita certa para dor na cervical e fadiga. 🛑🧘‍♂️

Um **suporte ajustável para notebook** aliado a um mouse e teclado externos mudam completamente a sua postura, além de manterem a ventilação do aparelho livre de superaquecimento. 💻✨

Separamos os suportes ergonômicos e acessórios mais bem avaliados do Mercado Livre para transformar o seu home office.

🔗 Confira a vitrine completa no **Achados Hub** (link na bio)!

#SmartCare #HomeOffice #Ergonomia #SuporteParaNotebook #DicasDeTrabalho #MercadoLivre #Campinas
"""
        },
        {
            "dia": "Sexta-feira (Decisão & Agendamento)",
            "pasta_data": "2026-11-13",
            "titulo": "Agenda aberta para a próxima semana",
            "conteúdo": """# Post de Sexta-Feira — Smart Care Campinas (Decisão)
**Tema:** Fechamento da semana — Agenda aberta para revisões.
**WhatsApp para Agendamento:** (19) 98182-1478

## Legenda para o Instagram:
Vai esperar o seu computador parar de vez bem no dia de entregar aquele relatório importante? ⏰💻

Prevenir é sempre muito mais rápido e econômico do que remediar. Nossa agenda de suporte e manutenção preventiva para computadores, notebooks e Macs está aberta para a próxima semana em Campinas e região.

🔧 Diagnóstico transparente, peças de qualidade e serviço garantido.

📲 Não deixe para última hora. Mande **AGENDAR** no direct ou chame no WhatsApp: (19) 98182-1478.

#SmartCare #AssistenciaCampinas #ManutencaoPreventiva #Notebooks #MacBook #CampinasSp #Produtividade
"""
        }
    ]

    for p in posts:
        pasta = f"producao/Smart Care/{p['pasta_data']}"
        os.makedirs(pasta, exist_ok=True)
        caminho = os.path.join(pasta, "roteiro_legenda.md")
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(p["conteúdo"])
        print(f"Criado: {caminho}")

if __name__ == "__main__":
    criar_posts_semana()
