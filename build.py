#!/usr/bin/env python3
"""Build jaidenwin.com as a static site in docs/ (served by GitHub Pages from main /docs).

    python3 build.py                                  # for https://jaidenwin.com
    python3 build.py --base /jaidenwin.com --host javajaiden.github.io   # preview at a GitHub project-page path

Content lives in content.py, the interactive sections in code/*.tsx (React). Images and files
referenced by a framerusercontent.com URL are read from framer-assets/ (copies of everything the
Framer site served; a missing one is downloaded there once) and copied into docs/assets/. Paths
that start with media/ point at files in this repo's media/ folder. The React sections are rendered to HTML at build time and
made interactive in the browser by docs/assets/site.js.
Needs Python 3 with Pillow, Node 18+, and `npm install` (react, react-dom, esbuild).
"""
import argparse, html, importlib.util, json, os, re, shutil, subprocess, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--out", default=os.path.join(ROOT, "docs"))
ap.add_argument("--domain", default="jaidenwin.com")
ap.add_argument("--base", default="", help="path prefix, e.g. /jaidenwin.com for a project-page preview")
ap.add_argument("--host", default="", help="host for absolute URLs when there is no domain, e.g. javajaiden.github.io")
args = ap.parse_args()
BP = args.base.rstrip("/")
DOMAIN = "" if BP else args.domain
HOST = DOMAIN or args.host
ORIGIN = ("https://" + HOST) if HOST else ""
NODE_MODULES = os.environ.get("NODE_MODULES", os.path.join(ROOT, "node_modules"))
out = os.path.abspath(args.out)
work = os.path.join(ROOT, ".work")
cache = os.path.join(ROOT, "framer-assets")

spec = importlib.util.spec_from_file_location("content", os.path.join(ROOT, "content.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
esc = lambda s: html.escape(str(s), quote=True)

if os.path.exists(out):
    shutil.rmtree(out)
for d in (os.path.join(out, "assets", "img"), os.path.join(out, "assets", "files"), work, cache):
    os.makedirs(d, exist_ok=True)

# ------------------------------------------------------------------ assets
COMPONENTS = {"ES": "EngineeringShowcase.tsx", "TC": "TechnicalCase.tsx", "PA": "PortfolioArt.tsx", "PG": "ProjectGallery.tsx"}
code_src = {f: open(os.path.join(ROOT, "code", f)).read() for f in COMPONENTS.values()}
URL_RE = re.compile(r"https://framerusercontent\.com/(?:images|assets)/[A-Za-z0-9_\-]+\.(?:webp|jpe?g|png|gif|svg|pdf|mp4|dxf)")
FILE_NAMES = {C.RESUME: "Jaiden-Nguyen-Resume.pdf"} if getattr(C, "RESUME", None) else {}

def walk_values(v):
    if isinstance(v, dict):
        for x in v.values():
            yield from walk_values(x)
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from walk_values(x)
    elif isinstance(v, str):
        yield v

urls = set()
for name in dir(C):
    if name.isupper():
        for s in walk_values(getattr(C, name)):
            urls.update(URL_RE.findall(s))
            if s.startswith("media/"):
                urls.add(s)
for t in code_src.values():
    urls.update(URL_RE.findall(t))

local = {}
def save_image(src_path, base):
    dst = os.path.join(out, "assets", "img", base)
    ext = base.rsplit(".", 1)[1].lower()
    try:
        im = Image.open(src_path)
        if im.width > 2200:
            im = im.resize((2200, round(im.height * 2200 / im.width)), Image.LANCZOS)
            im.save(dst, quality=88) if ext != "png" else im.save(dst)
        else:
            shutil.copy(src_path, dst)
        stem = base.rsplit(".", 1)[0]
        # thumbnails keep at least 640 px on the short side, enough for tiles and cards on 2x screens
        th = Image.open(dst); s = 640 / min(th.size)
        if s < 1:
            th = th.resize((round(th.width * s), round(th.height * s)), Image.LANCZOS)
        thp = os.path.join(out, "assets", "img", stem + "-thumb." + ext)
        th.save(thp, quality=84) if ext != "png" else th.save(thp)
    except Exception:
        shutil.copy(src_path, dst)

SWAPS = getattr(C, "IMAGE_SWAPS", {})
for u in sorted(urls):
    if u in SWAPS:  # a repo image stands in for this Framer image everywhere
        base = os.path.basename(SWAPS[u])
        save_image(os.path.join(ROOT, SWAPS[u]), base)
        local[u] = BP + "/assets/img/" + base
        continue
    if u.startswith("media/"):
        base = os.path.basename(u)
        if base.rsplit(".", 1)[-1].lower() in ("pdf", "mp4", "dxf"):
            shutil.copy(os.path.join(ROOT, u), os.path.join(out, "assets", "files", base))
            local[u] = BP + "/assets/files/" + base
        else:
            save_image(os.path.join(ROOT, u), base)
            local[u] = BP + "/assets/img/" + base
        continue
    base = u.rsplit("/", 1)[1]
    cached = os.path.join(cache, base)
    if not os.path.exists(cached):
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(cached + ".part", "wb") as f:
            f.write(r.read())
        os.replace(cached + ".part", cached)
    ext = base.rsplit(".", 1)[1].lower()
    if ext in ("pdf", "mp4", "dxf"):
        name = FILE_NAMES.get(u, base)
        shutil.copy(cached, os.path.join(out, "assets", "files", name))
        local[u] = BP + "/assets/files/" + name
    else:
        save_image(cached, base)
        local[u] = BP + "/assets/img/" + base

def L(u):
    return local.get(u, u)

# ------------------------------------------------------------------ components
THUMB = '(/\\/assets\\/img\\/[^/]+\\.(webp|jpe?g|png)$/.test(url)&&size<=640?url.replace(/\\.(webp|jpe?g|png)$/,"-thumb.$1"):url)'
def localise_code(t):
    for u, p in local.items():
        t = t.replace(u, p)
    # Framer's image resizing does not exist here: use the -thumb copy for small sizes, the full image otherwise
    t = t.replace('const scale = (url:string,size:number) => url+"?scale-down-to="+size', "const scale = (url:string,size:number) => " + THUMB)
    t = t.replace('return url + "?scale-down-to=" + size', "return " + THUMB)
    t = re.sub(r'\+"\?scale-down-to=(512|640)"', '.replace(/\\.(webp|jpe?g|png)$/,"-thumb.$1")', t)
    t = re.sub(r'\+"\?scale-down-to=\d+"', "", t)
    t = re.sub(r'\+\(\w+(?:\.\w+)?\.includes\("\?"\)\?"&":"\?"\)\+"scale-down-to=\d+"', "", t)
    # page routes end in a slash here (GitHub Pages serves folders)
    t = re.sub(r'(["\'`])/(my-works|exploration|experience|contact)(?=["\'`#])', r"\1/\2/", t)
    t = t.replace('"/experience/#', '"/experience/#')
    if BP:
        for pre in ('"/project/', '"/my-works/', '"/exploration/', '"/experience/', '"/contact/', '`/project/', "'/project/"):
            t = t.replace(pre, pre[0] + BP + pre[1:])
    # React's server renderer escapes <style> text, which breaks the CSS and hydration
    t = re.sub(r"<style>\{([^{}]+)\}</style>", lambda m: "<style dangerouslySetInnerHTML={{__html:" + m.group(1) + "}}/>", t)
    t = re.sub(r"<style>\{(`[^`]*`)\}</style>", lambda m: "<style dangerouslySetInnerHTML={{__html:" + m.group(1) + "}}/>", t)
    if "<style>{" in t:
        raise SystemExit("a <style>{...}</style> block was not converted; React would escape its CSS")
    return t

for f, t in code_src.items():
    open(os.path.join(work, f), "w").write(localise_code(t))
open(os.path.join(work, "stub-framer.js"), "w").write(
    "export const ControlType = new Proxy({}, { get: (_, k) => String(k) })\nexport function addPropertyControls() {}\n")
imports = "\n".join(f'import {k} from "./{f}"' for k, f in COMPONENTS.items())
open(os.path.join(work, "ssr.jsx"), "w").write(f"""import * as React from "react"
import {{ renderToString }} from "react-dom/server"
import fs from "fs"
{imports}
const C = {{ {", ".join(COMPONENTS)} }}
const jobs = JSON.parse(fs.readFileSync(process.argv[2], "utf8"))
const out = {{}}
for (const j of jobs) out[j.id] = renderToString(React.createElement(C[j.c], j.p))
fs.writeFileSync(process.argv[3], JSON.stringify(out))
""")
open(os.path.join(work, "client.jsx"), "w").write(f"""import * as React from "react"
import {{ hydrateRoot }} from "react-dom/client"
{imports}
const C = {{ {", ".join(COMPONENTS)} }}
document.querySelectorAll("[data-c]").forEach(el => {{
  try {{ hydrateRoot(el, React.createElement(C[el.dataset.c], JSON.parse(el.dataset.p))) }} catch (e) {{ console.error(e) }}
}})
""")
def esbuild(entry, outfile, node):
    a = [os.path.join(NODE_MODULES, ".bin", "esbuild") if os.path.exists(os.path.join(NODE_MODULES, ".bin", "esbuild")) else "esbuild",
         entry, "--bundle", "--outfile=" + outfile, "--alias:framer=./stub-framer.js",
         "--alias:react=" + os.path.join(NODE_MODULES, "react"), "--alias:react-dom=" + os.path.join(NODE_MODULES, "react-dom"),
         "--jsx-factory=siteElement", "--inject:../code/words.js",
         "--loader:.tsx=tsx", "--jsx=transform", '--define:process.env.NODE_ENV="production"', "--log-level=warning"]
    a += ["--platform=node", "--format=cjs"] if node else ["--minify", "--format=iife", "--target=es2019"]
    subprocess.run(a, cwd=work, check=True, env={**os.environ, "NODE_PATH": NODE_MODULES})
esbuild("ssr.jsx", os.path.join(work, "ssr.cjs"), True)
esbuild("client.jsx", os.path.join(out, "assets", "site.js"), False)
shutil.copy(os.path.join(ROOT, "static", "site.css"), os.path.join(out, "assets", "site.css"))

# ------------------------------------------------------------------ page parts
ICONS = {
    "github": '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "mail": '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
    "Award": '<circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/>',
    "Star": '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    "Mic": '<path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/><line x1="8" y1="23" x2="16" y2="23"/>',
}
def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(name, ICONS["Award"])}</svg>'

def route(href):
    if not href:
        return "#"
    if href in local:
        return local[href]
    if href.startswith(("http://", "https://", "mailto:", "#")):
        m = re.match(r"https?://(?:www\.)?jaidenwin\.com(/.*)?$", href)
        if not m:
            return href
        href = m.group(1) or "/"
    path, _, frag = href.partition("#")
    if path != "/" and not path.endswith("/") and "." not in path.rsplit("/", 1)[-1]:
        path += "/"
    return path + ("#" + frag if frag else "")
def is_external(href):
    return bool(href) and (href.startswith("http") and not re.match(r"https?://(?:www\.)?jaidenwin\.com", href)) or (href or "") in local
def a_attrs(href, cls=""):
    h = route(href)
    c = f' class="{cls}"' if cls else ""
    return f'href="{esc(h)}"{c}' + (' target="_blank" rel="noreferrer"' if is_external(href) else "")
def runs_html(runs):
    parts = []
    for text, st in runs:
        t = esc(text)
        if st.get("link"):
            parts.append(f"<a {a_attrs(st['link'])}>{t}</a>")
        elif st.get("bold"):
            parts.append(f"<b>{t}</b>")
        else:
            parts.append(t)
    return "".join(parts)
def img_tag(im, cls, lazy=True, extra=""):
    if not im:
        return ""
    return f'<img class="{cls}" src="{esc(L(im["url"]))}" alt="{esc(im.get("alt", ""))}"' + (' loading="lazy"' if lazy else "") + f"{extra}>"
def callout(runs=None):
    return f'<div class="callout"><p>{runs_html(runs or C.CALLOUT)}</p></div>'
def head_block(tag, title, side=None):
    s = f"<a {a_attrs(side[1])}>{esc(side[0])}</a>" if side else ""
    return f'<div class="block-head"><{tag}>{esc(title)}</{tag}>{s}</div>'

jobs = []
def comp(c, props, cls="", wrap_id=None):
    jid = f"c{len(jobs)}"
    jobs.append({"id": jid, "c": c, "p": props})
    idattr = f' id="{wrap_id}"' if wrap_id else ""
    return f'<div data-c="{c}" data-p="{esc(json.dumps(props, ensure_ascii=False))}" class="{cls}"{idattr}>@@{jid}@@</div>'

pages = []
def page(path, title, desc, body, current=None, og_image=None):
    nav = "".join(f'<a {a_attrs(h)}' + (' aria-current="page"' if current == label else "") + f">{esc(label)}</a>" for label, h in C.NAV)
    soc = "".join(f'<a {a_attrs(h)} aria-label="{esc(label)}">{icon(kind)}</a>' for label, h, kind in C.SOCIAL)
    og = ORIGIN + (og_image or L(C.SITE["social_image"]))  # L() already includes the base path
    title_el = (f'<h1 class="site-title"><a href="/">{esc(C.NAME)}</a></h1>' if path == "/" else f'<a class="site-title" href="/">{esc(C.NAME)}</a>')
    # previews point search engines at the real domain and ask not to be indexed
    canon = (f'<link rel="canonical" href="https://{args.domain}{path}">' if not path.endswith(".html") else "") + ('\n<meta name="robots" content="noindex">' if BP else "")
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{canon}
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{esc(og)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{L(C.SITE['favicon'])}">
<link rel="apple-touch-icon" href="{L(C.SITE['apple_icon'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@300;400;500;600;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
{title_el}
<nav class="primary-nav" aria-label="Primary">{nav}</nav>
<div class="social">{soc}</div>
</header>
<main class="main" id="main"><div class="content">
{body}
</div></main>
<footer class="site-footer"><p>{esc(C.FOOTER)}</p></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""
    pages.append((path, doc))
M = C.META

# ------------------------------------------------------------------ home
honors = []
for h in C.HONORS:
    thumb = (f'<span class="honor-thumb">{img_tag(h["image"], "")}</span>' if h.get("image")
             else f'<span class="honor-thumb icon">{icon(h.get("icon") or "Award")}</span>')
    year = f'<span class="honor-year">{esc(h["year"])}</span>' if h.get("year") else ""
    honors.append(f'<div class="honor">{thumb}<div class="honor-text"><h3>{esc(h["title"])}</h3><span>{esc(h["sub"])}</span>{year}</div></div>')
news = "".join(f'<a {a_attrs(n["href"], "card")}>{img_tag(n["image"], "thumb")}<div class="info"><h3>{esc(n["title"])}</h3><p class="meta">{esc(n["date"])}</p>'
               f'<p class="meta">{esc(n["text"])} <span class="read">Read more</span></p></div></a>' for n in C.NEWS)
exps = "".join(f'<a {a_attrs(e["href"], "card")}>{img_tag(e["image"], "thumb")}<div class="info"><h3>{esc(e["title"])}</h3><p class="meta">{esc(e["text"])}</p>'
               f'<p class="tech">{esc(e["tech"])}</p><p class="meta">{esc(e["years"])}</p></div></a>' for e in C.EXPERIENCE)
feat = "".join(f'<a {a_attrs(f["href"], "pcard")}>{img_tag(f["image"], "pimg")}<div class="pinfo"><h3>{esc(f["title"])}</h3><p class="meta">{esc(f["text"])}</p>'
               f'<p class="tech">{esc(f["tech"])}</p></div></a>' for f in C.FEATURED)
bio = "".join(f"<p>{runs_html(p)}</p>" for p in C.INTRO)
home = f"""<section class="intro"><div class="intro-text"><div class="bio">{bio}</div>{callout(C.CALLOUT_HOME)}<a {a_attrs(C.MORE_ABOUT[1], "meta-link")}>{esc(C.MORE_ABOUT[0])}</a></div>{img_tag(C.HEADSHOT, "headshot", lazy=False)}</section>
<section class="block" id="honors">{head_block("h2", "Select Honors", ("View all", "/experience"))}<div class="honors">{''.join(honors)}</div></section>
<section class="block" id="news">{head_block("h2", "Recent News", ("More on LinkedIn", C.LINKEDIN))}<div class="cards">{news}</div></section>
<section class="block" id="experience">{head_block("h2", "Experience", ("Every role in detail", "/experience"))}<div class="cards">{exps}</div></section>
<section class="block" id="projects">{head_block("h2", "Featured Projects", ("All projects", "/my-works"))}<div class="grid3">{feat}</div></section>"""
page("/", M["/"]["title"], M["/"]["description"], home, current="About")

# ------------------------------------------------------------------ experience
E = C.EXPERIENCE_PAGE
page("/experience/", M["/experience"]["title"], M["/experience"]["description"],
     f"""<div class="block">{head_block("h1", "Experience", E["side"])}<p class="lead">{esc(E["lead"])}</p></div>
{comp("ES", {"view": "internships", "hero": False})}
{callout()}""", current="Experience")

# ------------------------------------------------------------------ projects (/my-works keeps its Framer address)
P = C.PROJECTS_PAGE
cats, tech = C.CATEGORIES, C.TECH
cards = []
for p in C.PROJECTS:
    tags = "".join(f'<span class="tag">{esc(tech[t])}</span>' for t in p["tech"] if t in tech)
    foot = f'<div class="hfoot"><span class="tlabel">Tech Stack</span>{tags}</div>' if tags else ""
    text = " ".join([p["title"], p["summary"], cats.get(p["category"], ""), " ".join(tech.get(t, "") for t in p["tech"])]).lower()
    url = f"/project/{p['slug']}"
    arrow = "↗" if is_external(p.get("preview")) else "→"
    prev = f'<a {a_attrs(p["preview"], "btn secondary")}>Project preview <span aria-hidden="true">{arrow}</span></a>' if p.get("preview") else ""
    cards.append(f"""<article class="hcard" data-cat="{esc(p['category'] or '')}" data-tech="{esc(' '.join(p['tech']))}" data-text="{esc(text)}">
<div class="hhead"><span>{esc(cats.get(p['category'], ''))}</span><span>{esc(p['duration'])}</span></div>
<div class="hbody"><a class="himg" {a_attrs(url)}>{img_tag(p['thumb'], '')}</a>
<div class="hinfo"><a {a_attrs(url)}><h3>{esc(p['title'])}</h3><p>{esc(p['summary'])}</p></a><div class="actions"><a {a_attrs(url, "btn")}>Open case study <span aria-hidden="true">→</span></a>{prev}</div></div></div>
{foot}</article>""")
copts = "".join(f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in cats.items() if any(p["category"] == k for p in C.PROJECTS))
topts = "".join(f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in sorted(tech.items(), key=lambda kv: kv[1].lower()) if any(k in p["tech"] for p in C.PROJECTS))
filters = f"""<div class="filters" role="search"><label>Project Category<select id="f-cat"><option value="">All</option>{copts}</select></label>
<label>Tech Stack<select id="f-tech"><option value="">All</option>{topts}</select></label>
<label class="search">Find a case study<input id="f-q" type="search" placeholder="Search titles, tools, or topics"></label></div>
<p class="finder-link"><a {a_attrs("/exploration")}>Browse the FPGA projects →</a></p>"""
script = """<script>
(()=>{const c=document.getElementById('f-cat'),t=document.getElementById('f-tech'),q=document.getElementById('f-q');if(!c)return;
const cards=[...document.querySelectorAll('.hcard')],empty=document.querySelector('.empty');
function run(){const cv=c.value,tv=t.value,qv=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);let n=0;
cards.forEach(el=>{const ok=(!cv||el.dataset.cat===cv)&&(!tv||el.dataset.tech.split(' ').includes(tv))&&qv.every(w=>el.dataset.text.includes(w));el.hidden=!ok;if(ok)n++});empty.style.display=n?'none':'block'}
[c,t].forEach(e=>e.addEventListener('change',run));q.addEventListener('input',run)})();
</script>"""
page("/my-works/", M["/my-works"]["title"], M["/my-works"]["description"],
     f"""<div class="block">{head_block("h1", "Projects", P["side"])}<p class="lead">{esc(P["lead"])}</p></div>
{filters}<div class="hlist">{''.join(cards)}<p class="empty">No projects match the current selection.</p></div>
{callout()}{script}""", current="Projects")

# ------------------------------------------------------------------ FPGA page (/exploration keeps its Framer address)
F = C.FPGA_PAGE
page("/exploration/", M["/exploration"].get("title", "FPGA projects | " + C.NAME), M["/exploration"].get("description", F["lead"]),
     f"""<div class="block">{head_block("h1", F["title"], F["side"])}<p class="lead">{esc(F["lead"])}</p></div>
{comp("PA", {"mode": "Explore", "project": "feedguard"})}
{callout()}""", current="FPGA")

# ------------------------------------------------------------------ project pages, in the Framer template's order
for p in C.PROJECTS:
    s = p["slug"]
    pa = {"mode": "Project", "project": s, "name": p["title"], "preview": "", "period": p["duration"]}
    if p.get("cover"):
        pa["cover"] = {"src": L(p["cover"]["url"]), "alt": p["cover"].get("alt", "")}
    body = [f'<a {a_attrs("/my-works", "back")}>← All projects</a>',
            f'<section class="pdetail" id="project-detail"><h1>{esc(p["title"])}</h1><div class="summary">{p["summary_html"] or "<p>" + esc(p["summary"]) + "</p>"}</div>{comp("PA", pa)}</section>',
            comp("ES", {"view": s, "hero": True}, "section-frame"),
            comp("TC", {"project": s, "part": "overview", "body": p["overview"]}, "section-frame", "project-overview")]
    if p.get("has_mockup"):
        body.append(comp("ES", {"view": s, "hero": False}, "section-frame", "project-mockup"))
    body.append(comp("PG", {"project": p["title"]}, "section-frame"))
    for part, field, anchor in (("approach", "approach", "approach"), ("problem", "solution", "solution"), ("trade", "lesson", "lesson-learned")):
        if p.get(field):
            body.append(comp("TC", {"project": s, "part": part, "body": p[field]}, "section-frame", anchor))
    page(f"/project/{s}/", M["project_title"].replace("{{Title}}", p["title"]), p["summary"], "\n".join(body), current="Projects",
         og_image=L(p["thumb"]["url"]) if p.get("thumb") else None)

# ------------------------------------------------------------------ contact and 404
page("/contact/", M["/contact"]["title"], M["/contact"]["description"],
     f'<div class="block">{head_block("h1", "Contact")}<div class="body"><p>{runs_html(C.CONTACT_PAGE["text"])}</p></div>'
     + ('<div class="contact-links">' + "".join(f'<a {a_attrs(h, "contact-card")}>{icon(k)}<span><b>{esc(ti)}</b><small>{esc(sub)}</small></span>'
                                                f'<span class="go" aria-hidden="true">↗</span></a>' for ti, sub, h, k in C.CONTACT_PAGE.get("links", [])) + "</div>")
     + "</div>", current="Contact")
page("/404.html", "Page not found | " + C.NAME, "Page not found.",
     '<div class="notfound"><h1>Page not found</h1><p class="lead">That page doesn’t exist. <a href="/">Go to the home page</a>.</p></div>')

# ------------------------------------------------------------------ keep words whole
def keep_words_whole(doc):
    """Wrap hyphenated words (and en-dash pairs like Maryland–UCLA) in page text in <span class="nw">, so a line never
    ends partway through one. Runs before the React sections are filled in, so their markup stays exactly as rendered."""
    start = doc.index(">", doc.index("<body")) + 1
    parts = re.split(r"(<[^>]+>)", doc[start:])
    skip = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            tag = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            if tag and tag.group(1).lower() in ("script", "style", "textarea", "svg", "title", "pre", "code"):
                skip += -1 if part.startswith("</") else (0 if part.endswith("/>") else 1)
        elif not skip and ("-" in part or "\u2013" in part):
            parts[i] = re.sub(r"(?<![\w&#-])(\w+(?:[-\u2013]\w+)+[,.;:)]?)(?![\w-])", r'<span class="nw">\1</span>', part)
    return doc[:start] + "".join(parts)


pages = [(path, keep_words_whole(doc)) for path, doc in pages]

# ------------------------------------------------------------------ render the React sections, then write
jf, rf = os.path.join(work, "jobs.json"), os.path.join(work, "rendered.json")
json.dump(jobs, open(jf, "w"), ensure_ascii=False)
subprocess.run(["node", os.path.join(work, "ssr.cjs"), jf, rf], check=True, cwd=work)
rendered = json.load(open(rf))
for path, doc in pages:
    doc = re.sub(r"@@(c\d+)@@", lambda m: rendered[m.group(1)], doc)
    if BP:
        doc = re.sub(r'(href|src)="/(?!/)(?!' + re.escape(BP.strip("/")) + r'/)', lambda m: m.group(1) + '="' + BP + "/", doc)
    dest = os.path.join(out, "index.html") if path == "/" else (os.path.join(out, path.strip("/")) if path.endswith(".html") else os.path.join(out, path.strip("/"), "index.html"))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w").write(doc)
open(os.path.join(out, ".nojekyll"), "w").write("")
if DOMAIN:
    open(os.path.join(out, "CNAME"), "w").write(DOMAIN + "\n")
    locs = [p for p, _ in pages if not p.endswith(".html")]
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                                      + "".join(f"  <url><loc>{ORIGIN}{u}</loc></url>\n" for u in locs) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")
total = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(out) for f in fs)
print(f"built {len(pages)} pages, {len(local)} assets, {total / 1e6:.1f} MB -> {out}")
