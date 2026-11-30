# Peças comuns do site neurosurgery.one (cabeçalho, rodapé, molde de página)
AUTOR = "Dr. Guilherme Ramina Montibeller"
AUTOR_URL = "https://gmontibeller.com/"
CRM = "CRM-PR 22876 · RQE 22317 (Neurocirurgia) · Curitiba, PR"

# Google Analytics 4 (propriedade "neurosurgery.one"). Vai no <head> de todas as páginas.
GA_ID = "G-20D0R98BES"
GA_TAG = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
          "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
          f"gtag('js',new Date());gtag('config','{GA_ID}');</script>\n")

def head(title, desc, pre, canon):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
{GA_TAG}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0c0e12">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.neurosurgery.one/{canon}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.neurosurgery.one/img/logo-3d.jpg">
<link rel="icon" href="{pre}favicon.png">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,500;0,8..60,600;1,8..60,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}estilo.css">
</head>
<body>
'''

def header(pre, cur):
    tabs = [("index.html","Início","home"),("pacientes.html","Pacientes e familiares","pac"),("profissionais.html","Profissionais","pro"),("videos.html","Vídeos","vid")]
    t = "".join(f'<a href="{pre}{h}"{" aria-current=\"page\"" if k==cur else ""}>{n}</a>' for h,n,k in tabs)
    return f'''<header><div class="bar">
 <a class="brand" href="{pre}index.html"><img src="{pre}img/brain-mark.png" width="128" height="137" alt=""><b>Neurosurgery<span>.one</span></b></a>
 <a class="bsub" href="{AUTOR_URL}" rel="author">por {AUTOR}</a>
 <nav class="tabs" aria-label="Seções">{t}</nav>
</div></header>
'''

def footer(pre, extra=""):
    return f'''<footer><div class="wrap">
 <div><div class="fb"><img src="{pre}img/brain-mark.png" width="128" height="137" alt=""><b>Neurosurgery.one</b></div>
 <p>Conteúdo informativo sobre doenças neurocirúrgicas, para pacientes, familiares e profissionais de saúde. Não substitui a consulta e a avaliação médica individual.</p>
 <p class="credit">Conteúdo médico sob responsabilidade de <a href="{AUTOR_URL}" rel="author">{AUTOR}</a>, neurocirurgião · {CRM}.</p></div>
 <div><p><a href="{pre}pacientes.html">Pacientes e familiares</a></p><p><a href="{pre}profissionais.html">Profissionais e estudantes</a></p><p><a href="{pre}videos.html">Vídeos</a></p><p><a href="https://meningiomas.com.br/">meningiomas.com.br</a></p></div>
</div></footer>
{extra}</body>
</html>
'''

ALERT_SVG = '<svg viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="#d9572b"/><path d="M14 7v9" stroke="#fff" stroke-width="3" stroke-linecap="round"/><circle cx="14" cy="21" r="1.8" fill="#fff"/></svg>'
ARROW = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# Lista das doenças (ordem do site)
DOENCAS = [
 dict(slug="schwannoma-vestibular", nome="Schwannoma vestibular", alt="Neurinoma do acústico", img="schwannoma.jpg",
      resumo="Tumor benigno do nervo do equilíbrio, que pode causar perda de audição, zumbido e tontura.", area="Base do crânio"),
 dict(slug="meningiomas", nome="Meningiomas", alt="Tumores das meninges", img="men-01-camadas.jpg",
      resumo="O tumor mais comum dentro do crânio; na maioria das vezes benigno e de crescimento lento.", area="Tumores"),
 dict(slug="neuralgia-do-trigemeo", nome="Neuralgia do trigêmeo", alt="Dor em choque na face", img="neuralgia.jpg",
      resumo="Crises de dor intensa, em choque, em um lado do rosto, muitas vezes por um vaso que encosta no nervo.", area="Nervos cranianos"),
 dict(slug="espasmo-hemifacial", nome="Espasmo hemifacial", alt="Contrações de um lado do rosto", img="espasmo.jpg",
      resumo="Contrações involuntárias de um lado do rosto, que começam no olho e podem se espalhar.", area="Nervos cranianos"),
 dict(slug="hidrocefalia", nome="Hidrocefalia", alt="Terceiroventriculostomia endoscópica", img="hidrocefalia.jpg",
      resumo="Acúmulo de líquor dentro do cérebro. Em muitos casos pode ser tratada por endoscopia, sem válvula.", area="Líquor"),
]
