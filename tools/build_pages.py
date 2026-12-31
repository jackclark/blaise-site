"""Builds gallery/index.html and reviews/index.html. Run from the repo root: python3 tools/build_pages.py

To fill a gap in the gallery, save the picture as gallery/photos/<slug>.jpg (slugs are below) and run this again.
The reviews and the review form are read from the home page, index.html, so there is one copy to edit.
"""
import html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://blaisebrogan.com/"
IG = "https://www.instagram.com/"
OPENS = "2027-01-01T01:00:00Z"  # before this, the new pages send visitors to the home page

# slug, title, place, date, views, credit, gradient, Instagram path
FEATURED = ("murren", "Swiss survival POV", "Mürren, Switzerland", "Dec 2026", "22k", "", "#7FB2E8,#5E7FA8 60%,#24365C", "reel/DggH-Rcxm1L/")
REELS = [
 ("villeneuve", "Parakite KISS 2", "Villeneuve", "Oct 2026", "45k", "Credit: César / Moontain", "#A8D8F0,#2E7FA8 60%,#173E63", "reel/DeZo3D2OVh5/"),
 ("morocco", "BGD team", "Morocco", "Apr 2026", "18k", "", "#F2C894,#A85E3E 65%,#5E3428", "reel/DXU3MUHDpWG/"),
 ("chambery", "Summer training", "Chambéry, France", "Jun 2026", "43k", "Credit: Fanny Meyer", "#B8E4F2,#3E9A8E 60%,#1C5A54", "reel/DZI83ZmtNM4/"),
 ("france-pov", "Inside / outside POV", "France", "Jun 2026", "49k", "", "#8FC7EE,#5E9A6B 65%,#274A38", "reel/DaJNj0BOMiK/"),
 ("oludeniz-pov", "Twisted POV", "Ölüdeniz, Turkey", "Oct 2025", "22k", "", "#7FD4E8,#1E7A7E 60%,#14504E", "reel/DQCXxGoiAq1/"),
]
OTHERS = [
 ("oludeniz-reserve", "Reserve moment", "Ölüdeniz, Turkey", "May 2026", "178k", "Filmed by Selay Karasu", "#9ADCF0,#1C7E96 65%,#0E4460", "reel/DYc2B53OqY-/"),
 ("dunstable-cure3", "Flying the Cure 3", "Dunstable Downs, UK", "Nov 2025", "40k", "Filmed by Jack Clark", "#F5C98A,#7A5A6B 70%,#2E2A4E", "reel/DRCwBqRCOq5/"),
]
STILLS = [
 ("oludeniz-sunset", "Sunset flight, pilot Gabi Fonck", "Ölüdeniz, Turkey", "Oct 2022", "", "", "#2B3A7A,#B04A6B 55%,#FF9A4D", "p/CkHDu-vDNBs/"),
 ("super-moon", "Sunset and super moon", "UK", "Jan 2026", "", "", "#1C2450,#7A3E6E 60%,#E87A4D", "p/DTGLOkFiBkQ/"),
 ("dunstable-patchwork", "Patchwork fields", "Dunstable Downs, UK", "Jun 2023", "", "", "#8FCB7A,#4E8F5A 50%,#3E6B4F", "p/Ct1mj-FNWsb/"),
 ("dunstable-cure2", "Hills from the Cure 2", "Dunstable Downs, UK", "Mar 2023", "", "", "#9FD0F2,#6FA86B 65%,#2F5D43", "p/Cp-f0_Et5Fz/"),
 ("nice", "Diva 2 over Nice", "Nice, France", "Sep 2023", "", "", "#5AA2FF,#2E7FA8 60%,#123B63", "p/Cw7zfgpNvGq/"),
 ("family-sunset", "Sunset with the family", "Ölüdeniz, Turkey", "Oct 2022", "", "", "#3A2E6B,#C25E6B 60%,#FFA25E", "p/CkMHHnxAcr5/"),
 ("chamonix", "Flying the Alps", "Chamonix, France", "Feb 2023", "", "", "#A9C8EC,#7E97B8 55%,#2C3E5E", "p/CpNxZGFNEUr/"),
 ("display-licence", "Display licence weekend", "UK", "Jan 2024", "", "", "#A5D8F5,#7AB06B 65%,#38603E", "p/C2F_TlaidnP/"),
]
WING = '<svg class="wing" viewBox="0 0 200 120" aria-hidden="true"><path d="M12 50Q100-22 188 50Q100 14 12 50Z"/><path d="M30 41L96 104M64 26L98 104M100 22V104M136 26L102 104M170 41L104 104"/><circle cx="100" cy="109" r="5"/></svg>'
PLAY = '<svg class="play" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23"/><path d="M19 15l15 9-15 9z"/></svg>'

def tile(t, reel, head="h3", ask=None):
    slug, title, place, date, views, credit, grad, path = t
    e = html.escape
    photo = f"photos/{slug}.jpg"
    if os.path.exists(os.path.join(ROOT, "gallery", photo)):
        pic = f'<span class="pic"><img src="{photo}" alt="{e(title)}, {e(place)}" loading="lazy">'
    else:
        what = "your clip here" if reel else "your photo here"
        pic = f'<span class="pic gap" style="--g:{grad}">{WING}<span class="ask">{ask or "Blaise,<br>" + what}</span>'
    pic += (PLAY if reel else "") + (f'<span class="views">{views} views</span>' if views else "") + "</span>"
    where = "Watch" if reel else "See it"
    return (f'<a class="tile" href="{IG}{path}" target="_blank" rel="noopener">{pic}<{head}>{e(title)}</{head}>'
            f'<span class="meta">{e(place)} · {date}</span>'
            + (f'<span class="credit">{e(credit)}</span>' if credit else "")
            + f'<span class="vh">{where} on Instagram</span></a>')

CSS = """
@font-face{font-family:Inter;font-weight:400;font-display:swap;src:url(../fonts/inter-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Inter;font-weight:500;font-display:swap;src:url(../fonts/inter-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:"Space Grotesk";font-weight:500;font-display:swap;src:url(../fonts/space-grotesk-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:"Space Grotesk";font-weight:700;font-display:swap;src:url(../fonts/space-grotesk-latin-700-normal.woff2) format("woff2")}
:root{--bg:#0A1022;--panel:#111A33;--line:#24325A;--ink:#EAF0FF;--soft:#A9B8DD;--accent:#5AA2FF;--pad:clamp(16px,4vw,48px);--head:"Space Grotesk",system-ui,sans-serif;color-scheme:dark}
*{box-sizing:border-box}
html{background:var(--bg);scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
a{color:inherit;text-decoration:none}a:focus-visible{outline:2px solid var(--accent);outline-offset:4px;border-radius:4px}
h1,h2,h3{font-family:var(--head);margin:0}
header{position:sticky;top:0;z-index:9;display:flex;align-items:center;justify-content:space-between;gap:8px 24px;padding:max(8px,env(safe-area-inset-top,0px)) var(--pad) 8px;background:rgba(10,16,34,.88);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid #1A2442}
.brand{font:700 18px var(--head);letter-spacing:.14em;text-transform:uppercase;white-space:nowrap}
nav{display:flex;gap:clamp(14px,3vw,32px)}
header a{min-height:44px;display:flex;align-items:center}nav a{font-size:15px;color:var(--soft)}nav a:hover,nav a[aria-current]{color:var(--accent)}
section{padding:clamp(40px,7vw,80px) var(--pad);border-bottom:1px solid #1A2442}
.in{max-width:1280px;margin:0 auto}
section h2{font-size:clamp(32px,5vw,44px);line-height:1.05;letter-spacing:-.02em;margin-bottom:clamp(20px,3vw,32px)}
.hero{background:radial-gradient(60% 70% at 85% 15%,rgba(64,140,255,.24),transparent 70%),radial-gradient(50% 60% at 5% 100%,rgba(122,107,255,.17),transparent 70%)}
.hero .in{display:grid;gap:36px;align-items:center}
.hero h1{font-weight:700;font-size:clamp(64px,13vw,168px);line-height:.88;letter-spacing:-.04em}
.hero p{font-size:clamp(18px,2vw,22px);line-height:1.5;color:var(--soft);max-width:28em;margin:28px 0 0}
.btn{display:inline-flex;align-items:center;min-height:48px;margin-top:28px;padding:0 24px;border-radius:999px;background:var(--accent);color:#071021;font-weight:500}.btn:hover{background:#8FC0FF}
.tile{display:block;min-width:0}
.pic{position:relative;display:block;overflow:hidden;border-radius:8px;background:var(--panel);aspect-ratio:4/5;margin-bottom:12px;container-type:inline-size}
.pic img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .7s cubic-bezier(.2,.7,.2,1)}.tile:hover img{transform:scale(1.05)}
.gap{background:linear-gradient(rgba(10,16,34,.42),rgba(10,16,34,.6)),linear-gradient(175deg,var(--g))}
.gap::after{content:"";position:absolute;inset:10px;border:2px dashed rgba(234,240,255,.5);border-radius:5px;transition:border-color .3s}.tile:hover .gap::after{border-color:#fff}
.wing{position:absolute;left:50%;top:17%;width:46%;transform:translateX(-50%);fill:none;stroke:#EAF0FF;stroke-width:1.2;opacity:.75}.wing path:first-child,.wing circle{fill:#EAF0FF}
.ask{position:absolute;inset:52% 14px auto;text-align:center;font:700 clamp(17px,10cqw,34px)/1.12 var(--head);letter-spacing:-.01em;text-wrap:balance}
.play{position:absolute;left:20px;bottom:20px;width:40px;z-index:1}.play circle{fill:rgba(10,16,34,.75);stroke:#EAF0FF;stroke-width:1.5}.play path{fill:#EAF0FF}.tile:hover .play circle{fill:var(--accent)}
.views{position:absolute;right:20px;bottom:27px;z-index:1;font-size:14px;font-weight:500;text-shadow:0 1px 8px rgba(0,0,0,.7)}
.tile h2,.tile h3{font-weight:500;font-size:19px;line-height:1.25;letter-spacing:0;margin:0}
.meta,.credit{display:block;font-size:14px;line-height:1.45;color:var(--soft);margin-top:4px}.credit{color:var(--accent)}
.hero .tile{width:100%;max-width:440px}.hero .tile h2{font-size:24px}
.reels,.stills,.others{display:grid;gap:28px 16px;grid-template-columns:repeat(2,minmax(0,1fr))}
.reels .tile:first-child{grid-column:span 2}.stills .pic{aspect-ratio:4/3}.stills .wing{top:12%;width:36%}.stills .ask{top:55%}
.others{grid-template-columns:minmax(0,1fr)}.others .pic{aspect-ratio:16/10}.others .wing{top:12%;width:30%}.others .ask{top:50%}
@media(max-width:380px){header{gap:0 12px}.brand{font-size:15px;letter-spacing:.08em}nav{gap:12px}}
@media(max-width:700px){.play{left:16px;bottom:16px;width:32px}.views{right:18px;bottom:20px;font-size:13px}.stills .pic{aspect-ratio:1}.reels .tile:first-child .pic{aspect-ratio:16/11}.reels .tile:first-child .wing{top:12%;width:30%}.reels .tile:first-child .ask{top:50%}}
@media(min-width:701px){.others{grid-template-columns:repeat(2,minmax(0,1fr))}.reels{grid-template-columns:repeat(5,minmax(0,1fr))}.reels .tile:first-child{grid-column:auto}.reels .pic{aspect-ratio:9/15}.stills{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(min-width:701px) and (max-width:1000px){.reels{grid-template-columns:repeat(6,minmax(0,1fr))}.reels .tile{grid-column:span 2}.reels .tile:nth-child(-n+2){grid-column:span 3}.reels .pic{aspect-ratio:4/5}.stills{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:861px){.hero .in{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)}.hero .tile{justify-self:end;max-width:min(440px,56vh)}}
.end{position:relative;border:0;min-height:min(70vh,560px);display:flex;align-items:flex-end;background:linear-gradient(rgba(10,16,34,1),rgba(10,16,34,.05) 35%,rgba(10,16,34,.88)),url(../assets/sunset-jack-clark.jpg) 50% 40%/cover}
.end .in{width:100%}.end h2{margin-bottom:16px;text-shadow:0 2px 24px rgba(0,0,0,.6)}
.links{display:flex;flex-wrap:wrap;gap:10px}.links a{display:flex;align-items:center;min-height:44px;padding:0 18px;border:1px solid rgba(234,240,255,.5);border-radius:999px;background:rgba(10,16,34,.72)}.links a:hover{border-color:var(--accent);color:var(--accent)}
footer{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 32px;padding:24px var(--pad) max(28px,env(safe-area-inset-bottom,0px));font-size:14px;color:var(--soft)}footer a{text-decoration:underline;text-underline-offset:3px}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
"""
REV_CSS = """
.top{padding-bottom:0;border:0;background:radial-gradient(60% 90% at 85% 0,rgba(64,140,255,.22),transparent 70%)}
.top h1{font-size:clamp(48px,9vw,112px);line-height:.95;letter-spacing:-.03em}.top p{color:var(--soft);font-size:18px;margin:16px 0 0}
.revs{columns:3;column-gap:16px}@media(max-width:1000px){.revs{columns:2}}@media(max-width:640px){.revs{columns:1}}
.revs figure{break-inside:avoid;margin:0 0 16px;padding:24px;background:var(--panel);border:1px solid var(--line);border-radius:8px}
.revs .st{color:#ffd84a;letter-spacing:.14em;font-size:18px}.revs blockquote{margin:8px 0 14px;font:500 21px/1.35 var(--head)}.revs figcaption{color:var(--soft);font-size:15px}
.formbox{max-width:460px}.formbox>p{color:var(--soft);margin:-12px 0 24px}
.rf{display:grid;gap:18px}.rf fieldset{border:0;margin:0;padding:0}.rf legend,.rf label>span{font-size:15px;color:var(--soft);padding:0}
.rf .stars{display:flex;flex-direction:row-reverse;justify-content:flex-end}.rf .stars input{position:absolute;opacity:0;width:1px;height:1px}
.rf .stars label{font-size:42px;line-height:1.1;padding:0 6px 0 0;cursor:pointer;color:#3c4d80}.rf .stars label:hover,.rf .stars label:hover~label,.rf .stars input:checked~label{color:#ffd84a}.rf .stars input:focus-visible+label{outline:2px solid var(--accent)}
.rf .rt{display:block;min-height:1.6em;font-size:15px}.rf>label{display:grid;gap:6px}
.rf textarea,.rf input[type=text]{width:100%;font:inherit;color:var(--ink);background:var(--panel);border:1px solid #4a5f9a;border-radius:8px;padding:12px 14px}.rf textarea{min-height:110px;resize:vertical}.rf textarea:focus,.rf input[type=text]:focus{outline:2px solid var(--accent)}.rf ::placeholder{color:#8493bd}
.rf button{font:500 17px Inter,system-ui,sans-serif;min-height:48px;border:0;border-radius:999px;background:var(--accent);color:#071021;cursor:pointer}.rf button:disabled{opacity:.6}.rf .form-status{margin:0;min-height:1.6em}
.rf .hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
"""

def page(path, title, desc, body, css="", script=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<script>/* Not open yet? Send visitors home. #preview skips this. */
(function(){{var ok=location.hash==="#preview";try{{if(ok)sessionStorage.setItem("preview","1");ok=ok||sessionStorage.getItem("preview")}}catch(e){{}}
if(!ok&&Date.now()<Date.parse("{OPENS}")&&/(^|\\.)blaisebrogan\\.com$/.test(location.hostname))location.replace("/")}})()</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0A1022">
<link rel="icon" type="image/png" href="../favicon.png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/share-gallery.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}{css}</style>
</head>
<body>
{body}
{script}</body>
</html>
"""

def header(cur):
    g = "" if cur == "gallery" else "../gallery/"
    c = ' aria-current="page"' if cur == "reviews" else ""
    return (f'<header><a class="brand" href="{g or "#top"}">Blaise Brogan</a><nav aria-label="Main"><a href="{g}#video">Video</a>'
            f'<a href="{g}#stills">Stills</a><a href="../reviews/"{c}>Reviews</a></nav></header>')
FOOT = f'<footer><span>© 2027 Blaise Brogan</span><a href="{IG}blaise_in_sky/" target="_blank" rel="noopener">@blaise_in_sky</a></footer>'

gallery = f"""{header("gallery")}
<main id="top">
<section class="hero"><div class="in">
<div><h1>Blaise<br>Brogan</h1><p>Aerial film and photography, shot from a paraglider or paramotor.</p>
<a class="btn" href="{IG}blaise_in_sky/" target="_blank" rel="noopener">Follow @blaise_in_sky</a></div>
{tile(FEATURED, True, "h2")}
</div></section>
<section id="video"><div class="in"><h2>Video</h2><div class="reels">
{chr(10).join(tile(t, True) for t in REELS)}
</div></div></section>
<section id="stills"><div class="in"><h2>Stills</h2><div class="stills">
{chr(10).join(tile(t, False) for t in STILLS)}
</div></div></section>
<section id="others"><div class="in"><h2>Blaise, filmed by others</h2><div class="others">
{chr(10).join(tile(t, True, ask="Clip coming soon") for t in OTHERS)}
</div></div></section>
<section class="end"><div class="in"><h2>Find Blaise</h2><nav class="links" aria-label="Blaise on the web">
<a href="{IG}blaise_in_sky/" target="_blank" rel="noopener">Instagram</a>
<a href="https://www.riseparagliding.com/" target="_blank" rel="noopener">Rise Paragliding</a>
<a href="https://www.paramotorstuff.com" target="_blank" rel="noopener">Flying Stuff Ltd</a>
<a href="https://paramotor.flybgd.com/en/paramotor/blaise-brogan--pilot-142-2060-0.html" target="_blank" rel="noopener">BGD pilot profile</a>
</nav></div></section>
</main>
{FOOT.replace("</footer>", "<span>Sunset photo: Jack Clark</span></footer>")}"""

home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
revs = re.findall(r'<span class="st" aria-label="([^"]+)">([^<]+)</span>\s*<p class="rq">(.*?)</p>\s*<p class="who">(.*?)</p>', home, re.S)
form = re.search(r'<form class="rf".*?</form>', home, re.S).group(0)
fjs = re.search(r"<script>\s*\(function\(\)\{\s*// Review form.*?</script>", home, re.S).group(0)
assert len(revs) >= 12, len(revs)
cards = "\n".join(f'<figure><span class="st" role="img" aria-label="{a}">{s}</span><blockquote>{q}</blockquote><figcaption>{w}</figcaption></figure>' for a, s, q, w in revs)
reviews = f"""{header("reviews")}
<main id="top">
<section class="top"><div class="in"><h1>Who is Blaise?</h1><p>Verified reviews. Probably.</p></div></section>
<section><div class="in"><div class="revs">
{cards}
</div></div></section>
<section><div class="in formbox"><h2>Add yours</h2><p>Every review is verified by AI. Probably.</p>
{form}
</div></section>
</main>
{FOOT}"""

for name, text in (
    ("gallery", page("gallery/", "Blaise Brogan — aerial film and photography", "Aerial film and photography by Blaise Brogan, shot from a paraglider or paramotor.", gallery)),
    ("reviews", page("reviews/", "Who is Blaise? Reviews of Blaise Brogan", "What friends and family say about Blaise Brogan.", reviews, REV_CSS, fjs + "\n")),
):
    os.makedirs(os.path.join(ROOT, name), exist_ok=True)
    open(os.path.join(ROOT, name, "index.html"), "w", encoding="utf-8").write(text)
    print(name, len(text))
