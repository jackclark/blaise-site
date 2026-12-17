import sys, re, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
A = os.path.join(out, "assets"); os.makedirs(A, exist_ok=True)

# images
hero = Image.open(os.path.join(src, "blaise-hero.webp")).convert("RGB")  # 1920x1280
face = hero.crop((727, 427, 1153, 853))
face.resize((240, 240), Image.LANCZOS).save(f"{A}/blaise-avatar.jpg", quality=84, optimize=True, progressive=True)
face.resize((180, 180), Image.LANCZOS).save(f"{out}/apple-touch-icon.png", optimize=True)
face.resize((48, 48), Image.LANCZOS).save(f"{out}/favicon.png", optimize=True)
for n in (192, 512):  # web app manifest icons, as on theodeblic.fr
    face.resize((n, n), Image.LANCZOS).save(f"{out}/icon-{n}.png", optimize=True)
# Share picture: Blaise's wing over the airport (a band holding the runway, wing and plane).
air = Image.open(os.path.join(src, "blaise-infinite2.jpg")).convert("RGB")  # 1500x1366
w, h = air.size; ch = round(w * 630 / 1200); top = 420
air.crop((0, top, w, top + ch)).resize((1200, 630), Image.LANCZOS).save(f"{A}/share.jpg", quality=82, optimize=True, progressive=True)
for name in ("blaise-infinite2.jpg", "blaise-work.jpg"):
    im = Image.open(os.path.join(src, name)).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    im.save(f"{A}/{name}", quality=80, optimize=True, progressive=True)

# html
html = open(os.path.join(src, "index.html"), encoding="utf-8").read()
start = html.index('<style>\n/* Layout')
end = html.index('</style>', start) + len('</style>')
style = html[start:end]
body = html[end:].strip()
body = body.replace('src="blaise-infinite2.jpg"', 'src="assets/blaise-infinite2.jpg"')
body = body.replace('src="blaise-work.jpg"', 'src="assets/blaise-work.jpg"')
body = body.replace('src="blaise-hero.webp"', 'src="assets/blaise-avatar.jpg" width="112" height="112"')
assert body.endswith('</body></html>'); body = body[:-len('</body></html>')].rstrip()
style = style.replace('.tree .av img{display:block;width:100%;height:100%;object-fit:cover;object-position:47% 44%;transform:scale(3)}',
                      '.tree .av img{display:block;width:100%;height:100%;object-fit:cover}')
assert 'transform:scale(3)' not in style
desc = "Blaise Brogan, paraglider and paramotor pilot. Who is Blaise? Not just a pilot. A movement."
url = "https://blaisebrogan.com/"
head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Blaise Brogan — paraglider and paramotor pilot</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#07050f">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="Who is Blaise?">
<meta property="og:description" content="Not just a pilot. A movement. This message will self-destruct.">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Blaise's Rise wing seen from above over an alpine airport, with a small aeroplane beneath him">
<meta name="twitter:card" content="summary_large_image">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"WebSite","@id":"https://blaisebrogan.com/#website","url":"https://blaisebrogan.com/","name":"Blaise Brogan","inLanguage":"en","about":{{"@id":"https://blaisebrogan.com/#blaise"}}}},{{"@type":"ProfilePage","@id":"https://blaisebrogan.com/#page","url":"https://blaisebrogan.com/","name":"Blaise Brogan — paraglider and paramotor pilot","inLanguage":"en","isPartOf":{{"@id":"https://blaisebrogan.com/#website"}},"mainEntity":{{"@id":"https://blaisebrogan.com/#blaise"}}}},{{"@type":"Person","@id":"https://blaisebrogan.com/#blaise","name":"Blaise Brogan","url":"https://blaisebrogan.com/","image":"https://blaisebrogan.com/assets/share.jpg","description":"Paraglider and paramotor pilot.","knowsAbout":["Paragliding","Paramotoring"],"affiliation":[{{"@type":"Organization","name":"Rise Paragliding","url":"https://www.riseparagliding.com/"}},{{"@type":"Organization","name":"Flying Stuff Ltd","url":"https://www.paramotorstuff.com"}}],"sameAs":["https://www.instagram.com/blaise_in_sky/","https://paramotor.flybgd.com/en/paramotor/blaise-brogan--pilot-142-2060-0.html"]}}]}}</script>
<style>img{{max-width:100%}}[hidden]:not([hidden=until-found i]){{display:none!important}}html{{scroll-padding-top:env(safe-area-inset-top,0px)}}</style>
{style}
</head>
<body>
'''
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(head + body + "\n</body>\n</html>\n")
