import os
from PIL import Image, ImageOps
SRC = r"E:\Engaja-Central\marcas\Engaja Empresas"
DST = r"E:\Engaja-Central\producao\Engaja Empresas\_fotos-serie2-1600"
os.makedirs(DST, exist_ok=True)
NAMES = ["bold-marketing-message-holding-megaphone-advertising-photography-style.jpg","hand-holding-smartphone-outside.jpg","top-view-hand-holding-smartphone.jpg","student-employee-browsing-internet-smartphone-using-social-media-app-text-messages-work-break-home-working-remote-job-with-laptop-mobile-phone-searching-online-information.jpg","close-up-handshake-with-diverse-business-team-graph-overlay.jpg","young-woman-designer-sitting-indoors-night-drawing-sketches.jpg","marketing-ideas-share-research-planning-concept.jpg","business-people-sitting-table-working-with-computer-documents-meeting-office.jpg","entrepreneurs-discussing-work-results-meeting.jpg","creative-individual-working-late-stylish-office-surrounded-by-plants-notes.jpg","edit-software-templates-design-graphics-concept.jpg","handshake.jpg","cute-text-messages-mobile-phone-screen-media-mix.jpg","graphic-designers-working-their-desk.jpg","hand-holding-smartphone-outside.jpg"]
for n in dict.fromkeys(NAMES):
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, n))).convert("RGB")
    im.thumbnail((1800, 1800), Image.LANCZOS)
    im.save(os.path.join(DST, n), quality=90)
    print(n[:40], im.size)
im = Image.open(os.path.join(SRC, "logo", "engaja-icone-avatar-fundo-navy.png")); im.save(os.path.join(DST, "avatar.png")); print("avatar", im.size)
