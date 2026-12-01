from fpdf import FPDF

with open('E:\\Engaja-Central\\conteudo_pdf_completo.txt', 'r', encoding='utf-8') as f:
    texto = f.read()

import unicodedata
texto = unicodedata.normalize('NFKD', texto)
texto = texto.encode('ascii', 'ignore').decode('ascii')

pdf = FPDF()
pdf.add_page()
pdf.set_font('helvetica', 'B', 14)
pdf.cell(0, 10, 'Ferramentas disponiveis no Engaja-Central', new_x='LMARGIN', new_y='NEXT', align='C')
pdf.ln(3)
pdf.set_font('helvetica', '', 9)
for linha in texto.split('\n'):
    pdf.multi_cell(190, 4, linha)

pdf.output('E:\\Engaja-Central\\ferramentas-disponiveis.pdf')
print('PDF gerado com sucesso')
