import re

with open('youtube_page.html', 'r', encoding='utf-8') as f:
    content = f.read()

matches = re.findall(r'href="(/playlist\?list=[^"]+)"', content)
print(f"Total de links encontrados: {len(matches)}")
for m in sorted(list(set(matches))):
    print("https://www.youtube.com" + m)
