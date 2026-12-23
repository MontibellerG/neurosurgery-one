# Gera o site estático em ../site a partir dos arquivos de conteúdo.  Uso: python3 build.py
# Português fica na raiz do site; inglês, espanhol e alemão em /en, /es e /de.
# Artigo só vai ao ar com o comentário do Dr. aprovado e nas 4 línguas (regra de 22/12/2026).
# Artigos com data futura não são publicados até o dia (a data de hoje pode ser forçada com HOJE=AAAA-MM-DD).
import os, sys, re, json, html, importlib, datetime
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from base import GA_TAG, AUTOR, AUTOR_URL, CRM, ALERT_SVG, ARROW, DOENCAS
import cirurgia_5ala as ALA
from i18n import LANGS, HTML_LANG, OG_LOCALE, LANG_NAME, T, DOENCAS_T, DOENCA_FRASE_PT, data_fmt

OUT = os.path.join(AQUI, "..", "site")
SITE = "https://www.neurosurgery.one/"
HOJE = os.environ.get("HOJE") or datetime.date.today().isoformat()
REFS = json.load(open(os.path.join(AQUI, "dados", "referencias.json"), encoding="utf-8"))
ARQ = {"schwannoma-vestibular": "schwannoma", "meningiomas": "meningiomas", "neuralgia-do-trigemeo": "neuralgia",
       "espasmo-hemifacial": "espasmo", "hidrocefalia": "hidrocefalia"}
FALTANDO = []
PAGINAS = []  # para o sitemap: (url, lastmod ou None)
# Datas para o Google: datePublished = data; dateModified = modificado="AAAA-MM-DD" (revisão posterior) ou a própria data.
def publicado(a): return a["data"]
def modificado(a): return a.get("modificado") or a["data"]

def modulo(nome, lang):
    """Importa o conteúdo do idioma; se a tradução ainda não existir, usa o português e avisa."""
    if lang == "pt": return importlib.import_module(nome)
    try:
        return importlib.import_module(f"{nome}_{lang}")
    except ModuleNotFoundError:
        FALTANDO.append(f"{nome}_{lang}"); return importlib.import_module(nome)

def artigos(lang, slug):
    pt = importlib.import_module(f"artigos.pt_{ARQ[slug]}").A
    datas = {a["id"]: a for a in pt}
    if lang == "pt":
        lst = pt
    else:
        try:
            tr = {a["id"]: a for a in importlib.import_module(f"artigos.{lang}_{ARQ[slug]}").A}
        except ModuleNotFoundError:
            FALTANDO.append(f"artigos.{lang}_{ARQ[slug]}"); tr = {}
        lst = [dict(tr[a["id"]], **{k: a[k] for k in ("data", "modificado", "doi") if k in a}) for a in pt if a["id"] in tr]
    lst = [a for a in lst if a["data"] <= HOJE and liberado(a["id"])]
    return sorted(lst, key=publicado, reverse=True)

# ---------------- comentário assinado do Dr. (ver PADRAO_COMENTARIOS.md) ----------------
# gerador/comentarios/pt.py guarda os comentários: status "proposto" (rascunho, não vai ao ar) ou "aprovado"
# (revisado pelo Dr.). en/es/de.py têm só as traduções, com o mesmo id; saem no ar quando o português está aprovado.
GENERICAS = {"O que isso significa para você?", "What does this mean for you?", "¿Qué significa para usted?",
             "¿Qué significa esto para usted?", "Was bedeutet das für Sie?"}
def comentarios(lang):
    try:
        return importlib.import_module(f"comentarios.{lang}").C
    except ModuleNotFoundError:
        return {}
def comentario(lang, aid):
    pt = comentarios("pt").get(aid)
    if not pt or pt.get("status") != "aprovado": return None
    return pt if lang == "pt" else comentarios(lang).get(aid)
def liberado(aid):
    """Artigo sem comentário aprovado do Dr. fica fora do site em todas as línguas (Dr. Montibeller, 22/12/2026)."""
    return (comentarios("pt").get(aid) or {}).get("status") == "aprovado"

def ultima(arts):
    """Data da novidade mais recente, para o <lastmod> do sitemap."""
    return max((modificado(a) for a in arts), default=None)

def esc(s): return html.escape(s, quote=True)

# Larguras em que as fotos grandes aparecem na página (o navegador escolhe o arquivo por aqui)
SZ_HERO = "(max-width:860px) 90vw, min(45vw, 570px)"
SZ_PORTA = "(max-width:820px) max(90vw, 450px), 650px"  # a foto cobre o cartão, que é mais alto que ela

def foto(a, nome, largura, altura, sizes, attrs=""):
    """Foto em WebP (inteira e com 800 px), com o .jpg como reserva. Sem os .webp na pasta, usa só o .jpg."""
    img = f'<img src="{a}img/{nome}" width="{largura}" height="{altura}" alt=""{attrs}>'
    base = nome.rsplit(".", 1)[0]
    if not all(os.path.exists(os.path.join(OUT, "img", base + s)) for s in (".webp", "-800.webp")): return img
    return f'<picture><source type="image/webp" srcset="{a}img/{base}-800.webp 800w, {a}img/{base}.webp 1200w" sizes="{sizes}">{img}</picture>'

def titulo_ref(r):
    """Título do estudo sem o ponto final que o PubMed já traz (evita "..")."""
    return r["titulo"].strip().rstrip(".").rstrip()

def ref_txt(doi):
    r = REFS.get(doi)
    if not r: return f'<a href="https://doi.org/{doi}" rel="noopener">doi:{doi}</a>'
    t = titulo_ref(r)
    fim = "" if t.endswith(("?", "!")) else "."
    return f'{r["autor"]} {t}{fim} <i>{r["revista"]}</i>, {r["ano"]}. <a href="https://doi.org/{doi}" rel="noopener">doi:{doi}</a>'

def citacao(doi):
    """Estudo citado, para o JSON-LD do artigo (identificado pelo DOI)."""
    c = {"@type": "ScholarlyArticle", "url": "https://doi.org/" + doi, "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": doi}}
    r = REFS.get(doi)
    if r:
        c.update(name=titulo_ref(r), author=r["autor"], isPartOf={"@type": "Periodical", "name": r["revista"]}, datePublished=str(r["ano"]))
        if r.get("pmid"): c["sameAs"] = f'https://pubmed.ncbi.nlm.nih.gov/{r["pmid"]}/'
    return c

# ---------------- moldura comum ----------------
class Pg:
    def __init__(s, lang, path, lastmod=None):
        s.lang, s.path, s.lastmod = lang, path, lastmod
        s.r = "../" * path.count("/")                        # raiz do idioma
        s.a = s.r + ("" if lang == "pt" else "../")          # raiz do site (imagens, css)
        s.t = T[lang]
    def url(s, lang=None):
        lang = lang or s.lang; path = "" if s.path == "index.html" else s.path.removesuffix(".html")
        return SITE + ("" if lang == "pt" else lang + "/") + path
    def head(s, title, desc, extra="", og_type="website", og_image="img/logo-3d.jpg"):
        alt = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{s.url(l)}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{s.url("pt")}">'
        PAGINAS.append((s.url(), s.lastmod))
        return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[s.lang]}">
<head>
{GA_TAG}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0c0e12">
<meta name="format-detection" content="telephone=no">
<meta name="apple-mobile-web-app-title" content="Neurosurgery.one">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{s.url()}">
{alt}
<meta property="og:type" content="{og_type}"><meta property="og:locale" content="{OG_LOCALE[s.lang]}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}{og_image}">
<link rel="icon" href="{s.a}favicon.png">
<link rel="apple-touch-icon" href="{s.a}apple-touch-icon.png">
<link rel="manifest" href="{s.a}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,500;0,8..60,600;1,8..60,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{s.a}estilo.css">
{extra}</head>
<body>
'''
    def header(s, cur):
        t = s.t
        tabs = [("index.html", t["tab_home"], "home"), ("pacientes.html", t["tab_pac"], "pac"), ("profissionais.html", t["tab_pro"], "pro"), ("videos.html", t["tab_vid"], "vid")]
        nav = "".join(f'<a href="{s.r}{h}"{" aria-current=\"page\"" if k == cur else ""}>{n}</a>' for h, n, k in tabs)
        langs = "".join(f'<a href="{s.a}{"" if l == "pt" else l + "/"}{s.path}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" title="{LANG_NAME[l]}"{" aria-current=\"true\"" if l == s.lang else ""}>{l.upper()}</a>' for l in LANGS)
        return f'''<header><div class="bar">
 <a class="brand" href="{s.r}index.html"><img src="{s.a}img/brain-mark.png" width="128" height="137" alt=""><b>Neurosurgery<span>.one</span></b></a>
 <a class="bsub" href="{AUTOR_URL}" rel="author">{t["por"]} {AUTOR}</a>
 <nav class="tabs" aria-label="Menu">{nav}</nav>
 <nav class="langs" aria-label="{t["idioma"]}">{langs}</nav>
</div></header>
'''
    def footer(s, extra=""):
        t = s.t
        return f'''<footer><div class="wrap">
 <div><div class="fb"><img src="{s.a}img/brain-mark.png" width="128" height="137" alt=""><b>Neurosurgery.one</b></div>
 <p>{t["foot_txt"]}</p>
 <p class="credit">{t["foot_credit"]} <a href="{AUTOR_URL}" rel="author">{AUTOR}</a>, {t["neurocirurgiao"]} · {CRM}.</p></div>
 <div><p><a href="{s.r}pacientes.html">{t["tab_pac"]}</a></p><p><a href="{s.r}profissionais.html">{t["foot_pro"]}</a></p><p><a href="{s.r}videos.html">{t["tab_vid"]}</a></p><p><a href="https://meningiomas.com.br/">meningiomas.com.br</a></p></div>
</div></footer>
{extra}</body>
</html>
'''

# Links internos sem ".html" (endereço final, igual ao canonical e ao sitemap). LINKS_HTML=1 mantém o ".html" para abrir os arquivos localmente.
LINK_INTERNO = re.compile(r'href="(?!https?:|//|mailto:|tel:)([^"#?]*)\.html([#?][^"]*)?"')
def sem_html(s):
    def troca(m):
        c = m.group(1)
        if c == "index" or c.endswith("/index"): c = c[:-5] or "./"
        return f'href="{c}{m.group(2) or ""}"'
    return LINK_INTERNO.sub(troca, s)

def w(lang, path, s):
    if not os.environ.get("LINKS_HTML"): s = sem_html(s)
    full = os.path.join(OUT, "" if lang == "pt" else lang, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(s)

def doencas(lang):
    if lang == "pt":
        return [dict(d, frase=DOENCA_FRASE_PT[i]) for i, d in enumerate(DOENCAS)]
    return [dict(d, nome=n, alt=a, resumo=r, area=ar, frase=fr) for d, (n, a, r, ar, fr) in zip(DOENCAS, DOENCAS_T[lang])]

def subnav(pg, d, cur):
    t = pg.t; base = f'{pg.r}pacientes/'
    it = [(f'{base}{d["slug"]}.html', t["sub_guia"], "guia"), (f'{base}{d["slug"]}/perguntas.html', t["sub_faq"], "faq"), (f'{base}{d["slug"]}/novidades.html', t["sub_news"], "news")]
    return f'<nav class="subnav" aria-label="{esc(d["nome"])}"><div class="wrap"><b>{d["nome"]}</b>' + "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{n}</a>' for h, n, k in it) + '</div></nav>\n'

def card_artigo(pg, d, a, mostrar_doenca=False):
    dn = f'<span class="tag">{d["nome"]}</span> ' if mostrar_doenca else ""
    return (f'<a class="post" href="{pg.r}pacientes/{d["slug"]}/{a["id"]}.html" data-tag="{esc(a["tag"])}">'
            f'<p class="meta">{dn}<span class="tag">{a["tag"]}</span> <time datetime="{publicado(a)}">{data_fmt(pg.lang, a["data"])}</time></p>'
            f'<h3>{a["titulo"]}</h3><p>{a["resumo"]}</p><span class="more">{pg.t["ler"]} {ARROW}</span></a>')

# ---------------- páginas ----------------
def pagina_doenca(lang, d, c, arts, faqs):
    pg = Pg(lang, f'pacientes/{d["slug"]}.html', ultima(arts)); t = pg.t; a = pg.a
    stats = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in c["stats"])
    sint = "".join(f"<li>{s}</li>" for s in c["sintomas"])
    def card(x):
        nome, txt, quando, img = x
        im = f'<img class="stepimg" src="{a}img/{img}" width="1000" height="750" loading="lazy" alt="">' if img else ""
        return f'<div class="step">{im}<h3>{nome}</h3><p>{txt}</p><small>{quando}</small></div>'
    if d["slug"] == "meningiomas":  # cartão da cirurgia leva à página do 5-ALA
        frase = " " + ALA.C[lang]["guia_frase"].format(u=f'{d["slug"]}/{ALA.SLUG}.html')
        c = dict(c, trat=[(n, x + (frase if img == "men-05-cirurgia.jpg" else ""), q, img) for n, x, q, img in c["trat"]])
    trat = "".join(card(x) for x in c["trat"])
    tl = "".join(f"<li><b>{x}</b><span>{y}</span></li>" for x, y in c["depois"])
    qs = "".join(f"<li>{q}</li>" for q in c["consulta"])
    faq = "".join(f'<details><summary>{q}</summary><div class="a"><p>{r}</p></div></details>' for q, r in c["faq"])
    also = f'<p class="also">{c["also"]}</p>' if c.get("also") else ""
    oque = "".join(f"<p>{p}</p>" for p in c["oque"])
    diag = "".join(f"<p>{p}</p>" for p in c["diag"])
    outras = "".join(f'<a class="entry" href="{o["slug"]}.html"><img src="{a}img/{o["img"]}" width="1000" height="750" loading="lazy" alt=""><div><h3>{o["nome"]}</h3><p>{o["alt"]}</p></div></a>' for o in doencas(lang) if o["slug"] != d["slug"])
    ult = "".join(card_artigo(pg, d, x) for x in arts[:3])
    ld = json.dumps({"@context": "https://schema.org", "@type": "MedicalWebPage", "name": c["titulo"], "inLanguage": HTML_LANG[lang], "about": {"@type": "MedicalCondition", "name": d["nome"]}, "reviewedBy": {"@type": "Physician", "name": AUTOR, "url": AUTOR_URL, "medicalSpecialty": "Neurosurgery"}}, ensure_ascii=False)
    return pg.head(c["titulo"], c["desc"], f'<script type="application/ld+json">{ld}</script>\n') + pg.header("pac") + subnav(pg, d, "guia") + f'''
<section class="hero">
 <div class="wrap">
  <div>
   <p class="crumbs"><a href="{pg.r}pacientes.html">{t["tab_pac"]}</a> / {d["nome"]}</p>
   <p class="kicker">{c["kicker"]}</p>
   <h1>{c["h1"]}</h1>
   <p class="lead">{c["lead"]}</p>
   <div class="cta"><a class="btn b" href="#o-que-e">{t["btn_basico"]}</a><a class="btn g" href="#tratamento">{t["btn_trat"]}</a><a class="btn g" href="{d["slug"]}/perguntas.html">{t["sub_faq"]}</a><a class="btn g" href="{d["slug"]}/novidades.html">{t["sub_news"]}</a></div>
   {also}
  </div>
  <figure class="photo"><img src="{a}img/{c["heroimg"]}" width="1000" height="1000" alt="" fetchpriority="high"><figcaption>{c["herocap"]}</figcaption></figure>
 </div>
</section>

<section class="band" id="o-que-e"><div class="wrap two top">
 <div class="read"><p class="kicker">{t["k_oque"]}</p><h2>{c["oque_h"]}</h2>{oque}</div>
 <div><div class="stats">{stats}</div><p class="src">{c["statsrc"]}</p></div>
</div></section>

<section class="band paper" id="sintomas"><div class="wrap">
 <div class="read"><p class="kicker">{t["k_sint"]}</p><h2>{t["h_sint"]}</h2></div>
 <ul class="ticks">{sint}</ul>
 <p class="read" style="margin-top:20px">{c["sintomas_txt"]}</p>
 <div class="alert" role="note">{ALERT_SVG}<p>{c["alerta"]}</p></div>
</div></section>

<section class="band" id="diagnostico"><div class="wrap two">
 <div class="read"><p class="kicker">{t["k_diag"]}</p><h2>{c["diag_h"]}</h2>{diag}</div>
 <figure class="photo">{foto(a, c["diagimg"], 1000, 1000, SZ_HERO, ' loading="lazy"')}<figcaption>{c["diagcap"]}</figcaption></figure>
</div></section>

<section class="band paper" id="tratamento"><div class="wrap">
 <div class="read"><p class="kicker">{t["k_trat"]}</p><h2>{t["h_trat"]}</h2><p class="lead">{c["trat_lead"]}</p></div>
 <div class="path">{trat}</div>
</div></section>

<section class="band" id="depois"><div class="wrap">
 <div class="read"><p class="kicker">{t["k_depois"]}</p><h2>{t["h_depois"]}</h2><p class="lead">{c["depois_txt"]}</p></div>
 <ol class="timeline">{tl}</ol>
 <p class="src">{t["prazos"]}</p>
</div></section>

<section class="band paper" id="consulta"><div class="wrap">
 <div class="read"><p class="kicker">{t["k_consulta"]}</p><h2>{t["h_consulta"]}</h2><p class="lead">{t["l_consulta"]}</p></div>
 <ul class="qs">{qs}</ul>
</div></section>

<section class="band" id="duvidas"><div class="wrap read" style="max-width:820px">
 <p class="kicker">{t["k_duvidas"]}</p><h2>{t["h_duvidas"]}</h2>{faq}
 <p style="margin-top:22px"><a class="btn o" href="{d["slug"]}/perguntas.html">{t["todas_perguntas"]} ({len(faqs)})</a></p>
</div></section>

<section class="band paper" id="novidades"><div class="wrap">
 <p class="kicker">{t["k_ultimas"]}</p><h2>{t["h_ultimas"]}</h2>
 <div class="feed three">{ult}</div>
 <p style="margin-top:22px"><a class="btn o" href="{d["slug"]}/novidades.html">{t["ver_todas"]}</a></p>
</div></section>

<section class="band"><div class="wrap">
 <p class="kicker">{t["k_outras"]}</p><h2>{t["h_outras"]}</h2>
 <div class="atlas">{outras}</div>
</div></section>
''' + pg.footer()

FAQ_JS = '''<script>
{const norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
const q=document.getElementById('q'),items=[...document.querySelectorAll('#faq details')],groups=[...document.querySelectorAll('#faq .faqgroup')],chips=[...document.querySelectorAll('#cats .chip')],empty=document.getElementById('vazio');
let cat='*';
function f(){const t=norm(q.value.trim());let n=0;
 items.forEach(d=>{const ok=(cat==='*'||d.dataset.c===cat)&&(!t||norm(d.textContent).includes(t));d.hidden=!ok;if(ok){n++;if(t)d.open=true}});
 groups.forEach(g=>g.hidden=![...g.querySelectorAll('details')].some(d=>!d.hidden));empty.hidden=n>0;}
chips.forEach(c=>c.addEventListener('click',()=>{cat=c.dataset.c;chips.forEach(x=>x.setAttribute('aria-pressed',x===c));f()}));
q.addEventListener('input',f);}
</script>
'''

def pagina_faq(lang, d, faqs):
    pg = Pg(lang, f'pacientes/{d["slug"]}/perguntas.html'); t = pg.t
    temas = list(dict.fromkeys(f[0] for f in faqs))
    chips = f'<button class="chip" type="button" aria-pressed="true" data-c="*">{t["faq_todos"]}</button>' + "".join(f'<button class="chip" type="button" aria-pressed="false" data-c="{esc(c)}">{c}</button>' for c in temas)
    grupos = "".join(f'<div class="faqgroup"><h3>{g}</h3>' + "".join(f'<details data-c="{esc(g)}"><summary>{f[1]}</summary><div class="a">{"".join(f"<p>{p}</p>" for p in f[2])}</div></details>' for f in faqs if f[0] == g) + '</div>' for g in temas)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HTML_LANG[lang], "mainEntity": [{"@type": "Question", "name": f[1], "acceptedAnswer": {"@type": "Answer", "text": " ".join(f[2])}} for f in faqs]}
    return pg.head(t["faq_title"].format(d=d["frase"]), t["faq_desc"].format(d=d["frase"]), f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n') + pg.header("pac") + subnav(pg, d, "faq") + f'''
<section class="hero one"><div class="wrap"><div class="read">
 <p class="crumbs"><a href="{pg.r}pacientes.html">{t["tab_pac"]}</a> / <a href="../{d["slug"]}.html">{d["nome"]}</a></p>
 <p class="kicker">{t["faq_k"]}</p><h1>{t["faq_h1"].format(d=d["nome"])}</h1><p class="lead">{t["faq_lead"]}</p>
</div></div></section>
<section class="band"><div class="wrap read" style="max-width:820px">
 <div class="search"><label for="q" class="sr">{t["faq_busca"]}</label><input id="q" type="search" placeholder="{t["faq_busca"]}" autocomplete="off"></div>
 <div class="cats" id="cats" role="group">{chips}</div>
 <div id="faq">{grupos}</div><p class="empty" id="vazio" hidden>{t["faq_vazio"]}</p>
 <div class="alert" role="note" style="margin-top:30px">{ALERT_SVG}<p>{t["aviso"]}</p></div>
</div></section>
''' + pg.footer(FAQ_JS)

NEWS_JS = '''<script>
{const chips=[...document.querySelectorAll('#tags .chip')],posts=[...document.querySelectorAll('#feed .post')];
chips.forEach(c=>c.addEventListener('click',()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));posts.forEach(p=>p.hidden=!(c.dataset.c==='*'||p.dataset.tag===c.dataset.c))}));}
</script>
'''

def pagina_news(lang, d, arts):
    pg = Pg(lang, f'pacientes/{d["slug"]}/novidades.html', ultima(arts)); t = pg.t
    tags = list(dict.fromkeys(x["tag"] for x in arts))
    chips = f'<button class="chip" type="button" aria-pressed="true" data-c="*">{t["news_todas"]}</button>' + "".join(f'<button class="chip" type="button" aria-pressed="false" data-c="{esc(c)}">{c}</button>' for c in tags)
    feed = "".join(card_artigo(pg, d, x) for x in arts)
    return pg.head(t["news_title"].format(d=d["frase"]), t["news_desc"].format(d=d["frase"])) + pg.header("pac") + subnav(pg, d, "news") + f'''
<section class="hero one"><div class="wrap"><div class="read">
 <p class="crumbs"><a href="{pg.r}pacientes.html">{t["tab_pac"]}</a> / <a href="../{d["slug"]}.html">{d["nome"]}</a></p>
 <p class="kicker">{t["news_k"]}</p><h1>{t["news_h1"].format(d=d["nome"])}</h1><p class="lead">{t["news_lead"]}</p>
</div></div></section>
<section class="band"><div class="wrap" style="max-width:900px">
 <div class="cats" id="tags" role="group">{chips}</div>
 <div class="feed" id="feed">{feed}</div>
</div></section>
''' + pg.footer(NEWS_JS)

def pagina_artigo(lang, d, x):
    pub, mod = publicado(x), modificado(x)
    pg = Pg(lang, f'pacientes/{d["slug"]}/{x["id"]}.html', mod); t = pg.t
    pts = "".join(f"<li>{p}</li>" for p in x["pontos"])
    nums = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in x["numeros"])
    cm = comentario(lang, x["id"])
    so = f'<div class="pearl so" style="margin-top:22px"><h4>{t["so_h"]}</h4><p>{t["so_p"]}</p><p style="margin-top:12px"><a class="btn b" href="{t["so_url"]}">{t["so_btn"]}</a></p></div>' if "so_url" in t else ""
    secoes = [(h, txt) for h, txt in x["secoes"] if not (cm and h in GENERICAS)]
    sec = "".join(f'<h2>{h}</h2>' + "".join(f"<p>{p}</p>" for p in txt.split("\n\n")) for h, txt in secoes)
    if x["id"] == "meningioma-5-ala-fluorescencia":
        sec += f'<p><a href="{ALA.SLUG}.html">{ALA.C[lang]["saiba"]}</a></p>'
    if cm:
        qs = "".join(f"<li>{q}</li>" for q in cm.get("perguntas", []))
        sec += (f'<aside class="pearl coment"><h4>{t["coment_h"].format(a=AUTOR)}</h4>'
                + "".join(f"<p>{p}</p>" for p in cm["texto"].split("\n\n"))
                + (f'<p class="coment-q">{t["coment_q"]}</p><ul>{qs}</ul>' if qs else "") + "</aside>")
    ld = {"@context": "https://schema.org", "@type": "MedicalScholarlyArticle", "headline": x["titulo"], "description": x["resumo"],
          "datePublished": pub, "dateModified": mod, "inLanguage": HTML_LANG[lang], "mainEntityOfPage": pg.url(),
          "image": [SITE + "img/" + d["img"]],
          "author": {"@type": "Person", "name": AUTOR, "url": AUTOR_URL, "jobTitle": t["neurocirurgiao"]},
          "publisher": {"@type": "Organization", "name": "Neurosurgery.one", "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "img/logo-3d.jpg"}},
          "about": {"@type": "MedicalCondition", "name": d["nome"]}, "citation": citacao(x["doi"])}
    og = f'<meta property="article:published_time" content="{pub}"><meta property="article:modified_time" content="{mod}">\n'
    def dh(iso): return f'<time datetime="{iso}">{data_fmt(lang, iso)}</time>'
    quando = f'{t["publicado"]} {dh(pub)}'
    if mod != pub: quando += f' · {t["atualizado"]} {dh(mod)}'
    return pg.head(f'{x["titulo"]} · Neurosurgery.one', x["resumo"], og + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n', "article", "img/" + d["img"]) + pg.header("pac") + subnav(pg, d, "news") + f'''
<section class="band"><article class="article">
 <p class="crumbs"><a href="novidades.html">{t["voltar_news"]}</a> / {d["nome"]}</p>
 <p class="meta"><span class="tag">{x["tag"]}</span> <span>{quando}</span></p>
 <h1>{x["titulo"]}</h1>
 <p class="lead">{x["resumo"]}</p>
 <div class="pearl key"><h4>{t["principais"]}</h4><ul>{pts}</ul></div>
 <p class="kicker" style="margin-top:28px">{t["em_numeros"]}</p><div class="stats three">{nums}</div>
 {sec}
 <div class="alert" role="note">{ALERT_SVG}<p>{t["news_aviso"]}</p></div>{so}
 <p class="ref"><b>{t["referencia"]}:</b> {ref_txt(x["doi"])}</p>
 <p class="cta"><a class="btn o" href="novidades.html">{t["voltar_news"]}</a><a class="btn o" href="../{d["slug"]}.html">{t["sub_guia"]}: {d["nome"]}</a></p>
</article></section>
''' + pg.footer()

def pagina_5ala(lang, d):
    """Página fixa da cirurgia com 5-ALA (texto em cirurgia_5ala.py)."""
    c = ALA.C[lang]; pg = Pg(lang, f'pacientes/{d["slug"]}/{ALA.SLUG}.html', ALA.MODIFICADO); t = pg.t; a = pg.a
    lista = lambda l: "".join(f"<li>{x}</li>" for x in l)
    nums = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in c["numeros"])
    sec = [f'<h2>{h}</h2>' + "".join(f"<p>{p}</p>" for p in txt.split("\n\n")) for h, txt in c["secoes"]]
    fig = f'<figure class="photo" style="margin-top:26px"><video src="{a}video/5ala-meningioma.mp4" poster="{a}img/5ala-poster.jpg" muted loop playsinline controls preload="none"></video><figcaption>{c["fig"]}</figcaption></figure>'
    est = lista(f'{ref_txt(doi)} · <a href="{u[lang]}">{c["resumo_link"]}</a>.' for doi, u in ALA.ESTUDOS)
    so = f'<div class="pearl so" style="margin-top:22px"><h4>{t["so_h"]}</h4><p>{t["so_p"]}</p><p style="margin-top:12px"><a class="btn b" href="{t["so_url"]}">{t["so_btn"]}</a></p></div>' if "so_url" in t else ""
    ld = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": c["titulo"], "description": c["desc"], "url": pg.url(), "inLanguage": HTML_LANG[lang],
          "datePublished": ALA.DATA, "dateModified": ALA.MODIFICADO, "about": {"@type": "MedicalCondition", "name": d["nome"]},
          "author": {"@type": "Person", "name": AUTOR, "url": AUTOR_URL, "jobTitle": t["neurocirurgiao"]}, "citation": [citacao(doi) for doi, _ in ALA.ESTUDOS]}
    return pg.head(f'{c["titulo"]} · Neurosurgery.one', c["desc"], f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n', "article", "img/" + d["img"]) + pg.header("pac") + subnav(pg, d, "") + f'''
<section class="band"><article class="article">
 <p class="crumbs"><a href="{pg.r}pacientes.html">{t["tab_pac"]}</a> / <a href="../{d["slug"]}.html">{d["nome"]}</a></p>
 <p class="meta"><span class="tag">{c["tag"]}</span></p>
 <h1>{c["titulo"]}</h1>
 <p class="lead">{c["lead"]}</p>
 <div class="pearl key"><h4>{t["principais"]}</h4><ul>{lista(c["pontos"])}</ul></div>
 {fig}
 <p class="kicker" style="margin-top:28px">{t["em_numeros"]}</p><div class="stats three">{nums}</div>
 {"".join(sec)}
 <h2>{c["perg_h"]}</h2><ul>{lista(c["perguntas"])}</ul>
 <h2>{c["est_h"]}</h2><p>{c["est_p"].format(a=AUTOR)}</p>
 <ol class="refs">{est}</ol>
 <p><a href="meningioma-5-ala-fluorescencia.html">{c["rev_link"]}</a> · <a href="{pg.r}profissionais.html#meningiomas">{c["pro_link"]}</a> · <a href="{ALA.MENINGIOMAS[lang]}">{c["men_link"]}</a></p>
 <div class="alert" role="note">{ALERT_SVG}<p>{t["aviso"]}</p></div>{so}
 <p class="cta"><a class="btn o" href="../{d["slug"]}.html">{t["sub_guia"]}: {d["nome"]}</a></p>
</article></section>
''' + pg.footer()

def pagina_pacientes(lang, todos):
    pg = Pg(lang, "pacientes.html", max((ultima(v) for v in todos.values() if v), default=None)); t = pg.t; a = pg.a
    cards = "".join(f'<div class="entry"><a href="pacientes/{d["slug"]}.html" tabindex="-1"><img src="{a}img/{d["img"]}" width="1000" height="750" loading="lazy" alt=""></a><div><h3><a href="pacientes/{d["slug"]}.html">{d["nome"]}</a></h3><p>{d["resumo"]}</p><p class="links"><a href="pacientes/{d["slug"]}.html">{t["sub_guia"]}</a><a href="pacientes/{d["slug"]}/perguntas.html">{t["sub_faq"]}</a><a href="pacientes/{d["slug"]}/novidades.html">{t["sub_news"]}</a></p></div></div>' for d in doencas(lang))
    ult = sorted(((d, x) for d in doencas(lang) for x in todos[d["slug"]][:2]), key=lambda p: publicado(p[1]), reverse=True)[:6]
    feed = "".join(card_artigo(pg, d, x, True) for d, x in ult)
    return pg.head(t["pac_title"], t["pac_desc"]) + pg.header("pac") + f'''
<section class="hero"><div class="wrap">
 <div><p class="kicker">{t["pac_k"]}</p><h1>{t["pac_h1"]}</h1>
 <p class="lead">{t["pac_lead"]}</p>
 <div class="cta"><a class="btn b" href="#guias">{t["pac_btn1"]}</a><a class="btn g" href="#novidades">{t["sub_news"]}</a></div></div>
 <figure class="photo">{foto(a, "porta-pacientes.jpg", 1200, 800, SZ_HERO, ' fetchpriority="high"')}</figure>
</div></section>
<section class="band" id="guias"><div class="wrap">
 <p class="kicker">{t["pac_k2"]}</p><h2>{t["pac_h2"]}</h2>
 <div class="atlas">{cards}</div>
</div></section>
<section class="band paper" id="novidades"><div class="wrap">
 <p class="kicker">{t["k_ultimas"]}</p><h2>{t["h_ultimas"]}</h2>
 <div class="feed three">{feed}</div>
 <div class="alert" role="note" style="margin-top:30px">{ALERT_SVG}<p>{t["aviso"]}</p></div>
</div></section>
''' + pg.footer()

def pagina_pro(lang, PRO):
    pg = Pg(lang, "profissionais.html"); t = pg.t; a = pg.a
    def topico(x):
        tabs = ""
        for nome, cols, linhas in x["tabelas"]:
            th = "".join(f"<th>{c}</th>" for c in cols)
            tr = "".join("<tr>" + "".join(f"<td>{y}</td>" for y in l) + "</tr>" for l in linhas)
            tabs += f'<div><h3>{nome}</h3><div class="scroll"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></div>'
        men = x["id"] == "meningiomas"
        per = "".join(f'<div class="pearl"><h4>{h}</h4><ul>{"".join(f"<li>{y}</li>" for y in l)}</ul></div>' for h, l in x["perolas"])
        if men:  # quadro do 5-ALA ocupa a largura toda
            h, l = ALA.PRO[lang]; per += f'<div class="pearl" style="grid-column:1/-1"><h4>{h}</h4><ul>{"".join(f"<li>{y}</li>" for y in l)}</ul></div>'
        refs = "".join(f"<li>{r}</li>" for r in x["refs"] + ([ref_txt(doi) for doi, _ in ALA.ESTUDOS] if men else []))
        extra = ""
        if men:
            extra = f'<figure class="photo" style="margin-top:22px;max-width:760px"><video src="{a}video/5ala-meningioma.mp4" poster="{a}img/5ala-poster.jpg" muted loop playsinline controls preload="none"></video><figcaption>{t["pro_5ala"]} <a href="videos.html">{t["tab_vid"]}</a>. <a href="pacientes/meningiomas/{ALA.SLUG}.html">{ALA.C[lang]["saiba"]}</a>.</figcaption></figure>'
        return f'''<article class="topic" id="{x["id"]}">
 <span class="tag">{x["tag"]}</span>
 <h2 style="margin-top:12px">{x["nome"]}</h2>
 <p class="lead read">{x["intro"]}</p>
 <div class="two top" style="margin-top:20px">{tabs}</div>
 <div class="pearls">{per}</div>{extra}
 <ol class="refs">{refs}</ol>
 <p style="margin-top:14px"><a class="btn o" href="pacientes/{x["id"]}.html">{t["pro_guia"]}</a></p>
</article>'''
    toc = "".join(f'<a href="#{x["id"]}">{x["nome"]}</a>' for x in PRO)
    return pg.head(t["pro_title"], t["pro_desc"]) + pg.header("pro") + f'''
<section class="hero"><div class="wrap">
 <div><p class="kicker">{t["pro_k"]}</p><h1>{t["pro_h1"]}</h1>
 <p class="lead">{t["pro_lead"]}</p>
 <nav class="toc" aria-label="Menu">{toc}</nav></div>
 <figure class="photo">{foto(a, "porta-profissionais.jpg", 1200, 800, SZ_HERO, ' fetchpriority="high"')}</figure>
</div></section>
<section class="band"><div class="wrap">
 <p class="warn">{t["pro_warn"]}</p>
 {"".join(topico(x) for x in PRO)}
</div></section>
''' + pg.footer()

def pagina_inicio(lang):
    pg = Pg(lang, "index.html"); t = pg.t; a = pg.a
    return pg.head(t["gate_title"], t["gate_desc"]) + pg.header("home") + f'''
<section class="gate solo"><div class="wrap">
 <img class="mark" src="{a}img/brain-mark.png" width="128" height="137" alt="">
 <h1>Neurosurgery<span>.one</span></h1>
 <p class="byline">{t["por"]} <a href="{AUTOR_URL}" rel="author">{AUTOR}</a>, {t["neurocirurgiao"]}</p>
 <p class="lead">{t["gate_lead"]}</p>
 <div class="split">
  <a class="door" href="pacientes.html">{foto(a, "porta-pacientes.jpg", 1200, 800, SZ_PORTA, ' fetchpriority="high"')}
   <p class="who">{t["door1_who"]}</p><h2>{t["door1_h"]}</h2>
   <p>{t["door1_p"]}</p>
   <span class="go">{t["door1_go"]} {ARROW}</span></a>
  <a class="door pro" href="profissionais.html">{foto(a, "porta-profissionais.jpg", 1200, 800, SZ_PORTA)}
   <p class="who">{t["door2_who"]}</p><h2>{t["door2_h"]}</h2>
   <p>{t["door2_p"]}</p>
   <span class="go">{t["door2_go"]} {ARROW}</span></a>
 </div>
</div></section>
''' + pg.footer()

def pagina_videos(lang):
    # Só conteúdo pronto: nada de "em breve" ou vídeo reservado. Para incluir um vídeo novo, acrescente-o aqui quando o arquivo existir.
    pg = Pg(lang, "videos.html"); t = pg.t; a = pg.a
    return pg.head(t["vid_title"], t["vid_desc"]) + pg.header("vid") + f'''
<section class="hero one"><div class="wrap"><div class="read">
 <p class="kicker">{t["tab_vid"]}</p><h1>{t["vid_h1"]}</h1>
 <p class="lead">{t["vid_lead"]}</p>
</div></div></section>
<section class="band paper" id="cirurgicos"><div class="wrap">
 <p class="kicker">{t["vid_k2"]}</p><h2>{t["vid_h2"]}</h2>
 <p class="warn">{t["vid_warn"]}</p>
 <div class="vids">
  <div class="vid"><video src="{a}video/5ala-meningioma.mp4" poster="{a}img/5ala-poster.jpg" muted loop playsinline controls preload="none"></video><div class="t"><h3>{t["vid_d"]}</h3><p>{t["vid_dp"]} <a href="pacientes/meningiomas/{ALA.SLUG}.html">{ALA.C[lang]["saiba"]}</a>.</p></div></div>
 </div>
</div></section>
''' + pg.footer()

# Conteúdo "em breve" / reservado nunca vai ao ar: o build falha se aparecer em alguma página.
PROIBIDO = ["em breve", "coming soon", "próximamente", "demnächst", "entra aqui", "goes here", "aquí irá", "hier kommt",
            "em construção", "under construction", "en construcción", "in bearbeitung", 'class="ph"',
            "com sorteio", "por sorteio", "sem sorteio", "sortead", "con sorteo", "por sorteo", "sin sorteo", "per los ",  # use "randomizado" / "aleatorizado" / "randomisiert"
            "—"]  # travessão (traço longo): proibido em todas as línguas (PADRAO_COMENTARIOS.md, regra 11)
# Regras do PADRAO_COMENTARIOS.md que dá para conferir automaticamente (vale para rascunhos também).
COMENT_PROIBIDO = {"pt": ["incert", "não sabemos", "colad", "—"], "en": ["uncertain", "we don't know", "we do not know", "—"],
                   "es": ["incierto", "incertidumbre", "no sabemos", "pegad", "—"], "de": ["unsicher", "ungewiss", "wissen wir nicht", "—"]}
COMENT_INICIO = {"pt": "na consulta", "en": "at the appointment", "es": "en la consulta", "de": "in der sprechstunde"}
def checar_comentarios():
    erros, inicios = [], {}
    ids = {a["id"] for d in ARQ.values() for a in importlib.import_module(f"artigos.pt_{d}").A}
    for lang in LANGS:
        for aid, c in comentarios(lang).items():
            txt = c["texto"]; low = txt.lower(); n = len(txt.split())
            if aid not in ids: erros.append(f"{lang}/{aid}: id não existe nos artigos")
            if lang != "pt" and aid not in comentarios("pt"): erros.append(f"{lang}/{aid}: tradução sem comentário em português")
            if lang == "pt" and c.get("status") == "aprovado":
                erros += [f"{l}/{aid}: comentário aprovado sem tradução" for l in LANGS if aid not in comentarios(l)]
            if lang == "pt" and c.get("status") not in ("proposto", "aprovado"): erros.append(f"pt/{aid}: status inválido")
            if not 45 <= n <= 100: erros.append(f"{lang}/{aid}: {n} palavras (use 45 a 100)")
            if len(txt.split("\n\n")) > 2: erros.append(f"{lang}/{aid}: mais de 2 parágrafos")
            if len(c.get("perguntas", [])) > 3: erros.append(f"{lang}/{aid}: mais de 3 perguntas")
            for x in COMENT_PROIBIDO[lang]:
                for parte in [low] + [q.lower() for q in c.get("perguntas", [])]:
                    if x in parte: erros.append(f"{lang}/{aid}: contém '{x}'"); break
            if low.startswith(COMENT_INICIO[lang]): erros.append(f"{lang}/{aid}: começa com '{COMENT_INICIO[lang]}'")
            ini = " ".join(low.split()[:3])
            if ini in inicios.get(lang, {}): erros.append(f"{lang}/{aid}: mesmo começo de {inicios[lang][ini]} ('{ini}')")
            inicios.setdefault(lang, {})[ini] = aid
    if erros:
        sys.exit("ERRO: comentário fora do padrão (PADRAO_COMENTARIOS.md):\n  " + "\n  ".join(erros))

def checar_pronto():
    erros = []
    for raiz, _, arqs in os.walk(OUT):
        for n in arqs:
            if n.endswith(".html"):
                c = open(os.path.join(raiz, n), encoding="utf-8").read().lower()
                erros += [f"{os.path.relpath(os.path.join(raiz, n), OUT)}: {x}" for x in PROIBIDO if x in c]
    if erros:
        sys.exit("ERRO: conteúdo 'em breve'/reservado ou travessão no site:\n  " + "\n  ".join(erros))

# ---------------- execução ----------------
def construir(lang):
    P = modulo("conteudo_pacientes", lang).P
    PRO = modulo("conteudo_profissionais", lang).PRO
    Q = (importlib.import_module("perguntas_pt") if lang == "pt" else modulo_q(lang)).Q
    todos = {}
    for d in doencas(lang):
        arts = artigos(lang, d["slug"]); todos[d["slug"]] = arts
        w(lang, f'pacientes/{d["slug"]}.html', pagina_doenca(lang, d, P[d["slug"]], arts, Q[d["slug"]]))
        w(lang, f'pacientes/{d["slug"]}/perguntas.html', pagina_faq(lang, d, Q[d["slug"]]))
        w(lang, f'pacientes/{d["slug"]}/novidades.html', pagina_news(lang, d, arts))
        for x in arts:
            w(lang, f'pacientes/{d["slug"]}/{x["id"]}.html', pagina_artigo(lang, d, x))
        if d["slug"] == "meningiomas": w(lang, f'pacientes/{d["slug"]}/{ALA.SLUG}.html', pagina_5ala(lang, d))
    w(lang, "pacientes.html", pagina_pacientes(lang, todos))
    w(lang, "profissionais.html", pagina_pro(lang, PRO))
    w(lang, "index.html", pagina_inicio(lang))
    w(lang, "videos.html", pagina_videos(lang))
    return sum(len(v) for v in todos.values())

def modulo_q(lang):
    try:
        return importlib.import_module(f"perguntas_{lang}")
    except ModuleNotFoundError:
        FALTANDO.append(f"perguntas_{lang}"); return importlib.import_module("perguntas_pt")

if __name__ == "__main__":
    for lang in LANGS:
        print(f"{lang}: {construir(lang)} artigos publicados (até {HOJE})")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc>" + (f"<lastmod>{m}</lastmod>" if m else "") + "</url>\n" for u, m in PAGINAS) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    espera = [a["id"] for d in ARQ.values() for a in importlib.import_module(f"artigos.pt_{d}").A if not liberado(a["id"])]
    if espera: print("Fora do site, aguardando o comentário aprovado do Dr.:", ", ".join(espera))
    if FALTANDO: print("Ainda sem tradução (usando português):", ", ".join(sorted(set(FALTANDO))))
    checar_pronto()
    checar_comentarios()
