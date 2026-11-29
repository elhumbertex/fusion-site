#!/usr/bin/env python3
"""Genera el sitio "Fusión en 5 minutos" (español e inglés).

Uso:  python3 scripts/build.py

Para publicar un artículo nuevo:
  1. Guarda el cuerpo en content/es/<slug-es>.html y content/en/<slug-en>.html
     (desde <header class="hero"> hasta el aviso; usa {{IMG}} para las imágenes).
  2. Agrega sus datos AL INICIO de articles.json.
  3. Ejecuta este script y sube los cambios.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800'
         '&family=Fraunces:opsz,wght@9..144,700;9..144,800&display=swap" rel="stylesheet">')

MONTHS = {
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
           "septiembre", "octubre", "noviembre", "diciembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"],
}

L = {
    "es": {
        "brand": "Fusión en 5 minutos",
        "home": "Inicio", "about": "Sobre",
        "other": "English", "other_lang": "en",
        "home_file": "index.html", "about_file": "sobre-mi.html", "art_dir": "articulos",
        "home_title": "Fusión en 5 minutos · Energía de fusión explicada en español",
        "home_desc": "Cada semana, un artículo en español para entender la energía de fusión: su historia, la política detrás, la industria que la construye y cuánto cuesta.",
        "hero_h1": "La humanidad podría usar en la Tierra la misma energía que hace brillar a las estrellas en la década de 2030.",
        "hero_p1": "Se llama <strong>fusión</strong>: dos núcleos de átomos ligeros se unen y liberan una cantidad enorme de energía, casi sin emisiones y con un combustible que se obtiene del agua. Durante décadas fue un experimento de laboratorio. Hoy es una carrera entre empresas y países por construir la primera central que lleve esa electricidad a nuestras casas.",
        "hero_p2": "Cada semana, un artículo para entender esta revolución: su historia, la política detrás, la industria que la construye y cuánto cuesta.",
        "by": "Por Humberto Torreblanca, PhD", "role": "Científico, Educador y Autor",
        "stats_label": "Datos sobre la fusión",
        "stats": [
            ("~ 10 hogares", "La energía de 1 gramo de combustible de fusión equivale al consumo eléctrico de unos 10 hogares durante un año"),
            ("150 M °C", "Temperatura en un reactor de fusión nuclear: 10 veces más caliente que el centro del Sol"),
            ("1 kg vs. 10 mil toneladas", "Combustible diario de una central de fusión frente a una de carbón del mismo tamaño"),
            ("$14.2 mil M", "Inversión acumulada en empresas de fusión (2026)"),
        ],
        "articles_h": "Artículos publicados",
        "articles_lead": "Del más reciente al más antiguo. Cada artículo se lee en unos minutos e incluye cifras, analogías y esquemas.",
        "filter_label": "Filtrar por eje",
        "all": "Todos",
        "axes": ["Tecnología", "Historia", "Política", "Industria", "Economía", "Educación"],
        "empty": "Todavía no hay artículos de {x}. Llegan pronto.",
        "reading": "Lectura: {n} min",
        "read": "Leer artículo",
        "back": "Volver al inicio",
        "nav_label": "Principal",
        "hash": "#EnergíaDeFusión #Ciencia #Divulgación",
        "about_title": "Sobre mí · Fusión en 5 minutos",
        "about_desc": "Por qué existe Fusión en 5 minutos y quién la escribe: Humberto Torreblanca, PhD.",
        "about_pill": "Sobre mí",
        "about_h1": "Sobre la serie y su autor",
        "about_lead": "Por qué existe “Fusión en 5 minutos” y quién la escribe.",
        "about_img_alt": "Ilustración: un balancín inclinado hacia el inglés, que tiene el 49.5% del contenido web, mientras una persona empuja una esfera con el conocimiento sobre fusión hacia el español, que tiene el 6% del contenido web y más de 640 millones de hablantes.",
        "about_h_init": "La iniciativa",
        "about_init": [
            "Casi todo lo que se publica sobre energía de fusión está en inglés: los artículos científicos, los reportes de la industria y las noticias de cada nuevo récord. Y todo esto ocurre en el momento más emocionante de la fusión, con récords de laboratorio, miles de millones de dólares de inversión privada y una carrera entre países por construir la primera central. Mientras tanto, más de 640 millones de hispanohablantes siguen esta historia desde afuera.",
            "Cada semana, <strong>Fusión en 5 minutos</strong> publica un artículo en español que explica un tema de fusión con lenguaje claro, cifras verificadas, analogías de la vida diaria y esquemas que ayudan a visualizar los conceptos. Cada artículo también se publica en inglés, para que la conversación fluya en ambas direcciones.",
            "El objetivo es simple: que el conocimiento sobre la energía de las estrellas no tenga barreras de idioma.",
        ],
        "why_h": "¿Por qué importa?",
        "why_cards": [
            ("Para periodistas", "La misión del periodismo es informar a la sociedad sobre lo que está pasando hoy, y los periodistas son el puente entre los descubrimientos y la gente. La fusión es una de las grandes noticias de esta década: avanza cada mes con nuevos récords, inversiones y acuerdos entre países. Sin embargo, son pocos los periodistas que conocen a fondo esta tecnología, y en español casi nadie la está contando. La sociedad, y en especial la hispanohablante, necesita enterarse a tiempo para subirse a esta revolución energética y no quedarse relegada."),
            ("Para empresarios", "La fusión ya es una industria, con inversión privada, cadenas de suministro y contratos de compra de energía. Detrás vienen oportunidades en manufactura avanzada, materiales, imanes superconductores, software y servicios de ingeniería. Entender la tecnología y sus plazos reales ayuda a detectar a tiempo dónde puede participar su empresa o su país."),
            ("Para responsables de políticas públicas", "Los países que hoy definen sus marcos regulatorios, sus programas de formación y su participación en proyectos internacionales serán los que aprovechen la fusión cuando llegue a la red. Estos artículos ofrecen una base clara sobre historia, geopolítica, economía y seguridad para tomar decisiones informadas sobre una tecnología que podría transformar la soberanía energética."),
            ("Para estudiantes", "La industria de la fusión ya emplea a más de 16,000 personas y necesitará muchas más: físicos, ingenieros, programadores, técnicos y especialistas en materiales. Muchos estudiantes de Perú y del resto del mundo hispanohablante podrían ser parte de ella, pero no saben por dónde empezar en su idioma. Cada artículo es una puerta de entrada para descubrir el campo y para imaginar una carrera en él."),
        ],
        "analogy": "Analogía",
        "about_analogy": "Si la conversación sobre la fusión fuera una gran conferencia, hoy casi la mitad de las charlas serían en inglés y solo 6 de cada 100 en español. Fusión en 5 minutos quiere ser el intérprete en la cabina para más de 640 millones de personas.",
        "about_h_author": "El autor",
        "about_author": {
            "intro": "Humberto es doctor por la Universidad de California, Los Ángeles (UCLA), donde fue el último estudiante de doctorado de <strong>Francis F. Chen</strong>, autor de <em>Introduction to Plasma Physics and Controlled Fusion</em>. Desde entonces ha dedicado más de 15 años al plasma, en la industria de semiconductores, en startups, en laboratorios nacionales y en universidades.",
            "h_career": "Del chip a la fusión",
            "career": "Pocas carreras recorren tantas caras del plasma. Humberto empezó usándolo para fabricar microprocesadores en <strong>Intel Corporation</strong> y después se sumó a la fusión, donde ha trabajado con casi todos sus enfoques: tokamaks en la <strong>DIII-D National Fusion Facility</strong>, en Estados Unidos, y en el <strong>Swiss Plasma Center de la EPFL</strong>, en Suiza, con contribuciones para ITER; stellarators en <strong>Type One Energy</strong>; y hoy una configuración de fusión lineal en <strong>Helion</strong>. En cada etapa ha unido laboratorios públicos, empresas privadas y equipos internacionales, y esa mirada amplia es la que lleva a cada artículo.",
            "h_edu": "Un compromiso constante con la educación",
            "edu_intro": "A la par de su carrera técnica, Humberto ha dedicado buena parte de su tiempo a acercar la ciencia a las personas:",
            "edu": [
                ("Divulgación en los laboratorios", "Durante seis años lideró las actividades de divulgación de DIII-D. Dio recorridos y demostraciones para todo tipo de público, creó una experiencia interactiva con pantalla táctil para las visitas y participó en ferias de ciencia en barrios de bajos recursos. En Suiza impulsó recorridos virtuales por los laboratorios del Swiss Plasma Center y aplicaciones de simulación para enseñar física e ingeniería."),
                ("Oportunidades para estudiantes peruanos", "En 2017 impulsó la primera pasantía de estudiantes peruanos en DIII-D. Fue mentor y presidente del comité de admisión de Física del programa REPU, que lleva a universitarios peruanos a investigar en instituciones de primer nivel, y coordinador de Clubes de Ciencia Perú."),
                ("Mentoría", "Ha asesorado a estudiantes de pregrado y posgrado sobre cómo postular a programas de doctorado y planear su carrera. Para ayudarlos creó <em>The GradSchool App</em> y la agenda <em>Exploratoria Journal</em>, pensada para inspirar a los adolescentes a descubrir la ciencia y la ingeniería."),
                ("Charlas y eventos", "Da charlas sobre fusión y estudios de posgrado en universidades del Perú, llevó a Lima el documental sobre fusión <em>Let There Be Light</em> y ha sido orador principal en eventos internacionales de simulación aplicada a la fusión."),
            ],
            "close": "<strong>Fusión en 5 minutos</strong> une esos dos caminos: la experiencia de quien ha trabajado dentro de los reactores y la vocación de quien quiere que más personas, en su propio idioma, entiendan la energía de las estrellas.",
        },
        "about_notice": "<strong>Aviso:</strong> El propósito de este contenido es educativo y de divulgación, por lo que busca ofrecer información objetiva. Cualquier opinión personal es mía y no representa la posición de la empresa en la que trabajo ni de ninguna otra organización. En la investigación, el desarrollo y el diseño de esta página web se utilizaron herramientas de inteligencia artificial.",
    },
    "en": {
        "brand": "Fusión en 5 minutos",
        "home": "Home", "about": "About",
        "other": "Español", "other_lang": "es",
        "home_file": "index.html", "about_file": "about.html", "art_dir": "articles",
        "home_title": "Fusión en 5 minutos · Fusion energy, clearly explained",
        "home_desc": "Every week, an article to understand fusion energy: its history, the politics behind it, the industry building it and what it costs.",
        "hero_h1": "Humanity could use on Earth the same energy that makes the stars shine in the 2030s.",
        "hero_p1": "It's called <strong>fusion</strong>: two light atomic nuclei join together and release an enormous amount of energy, with almost no emissions and with a fuel that comes from water. For decades it was a laboratory experiment. Today it is a race among companies and countries to build the first power plant that brings that electricity to our homes.",
        "hero_p2": "Every week, an article to understand this revolution: its history, the politics behind it, the industry building it and what it costs.",
        "by": "By Humberto Torreblanca, PhD", "role": "Scientist, Educator and Author",
        "stats_label": "Fusion facts",
        "stats": [
            ("~ 10 homes", "The energy in 1 gram of fusion fuel equals the electricity used by about 10 homes in a year"),
            ("150 M °C", "Temperature inside a fusion reactor: 10 times hotter than the center of the Sun"),
            ("1 kg vs. 10,000 tons", "Daily fuel for a fusion plant compared with a coal plant of the same size"),
            ("$14.2 B", "Cumulative investment in fusion companies (2026)"),
        ],
        "articles_h": "Published articles",
        "articles_lead": "Newest first. Each article takes a few minutes to read and includes figures, analogies and diagrams.",
        "filter_label": "Filter by topic",
        "all": "All",
        "axes": ["Technology", "History", "Politics", "Industry", "Economics", "Education"],
        "empty": "No {x} articles yet. Coming soon.",
        "reading": "Reading time: {n} min",
        "read": "Read article",
        "back": "Back to home",
        "nav_label": "Main",
        "hash": "#FusionEnergy #Science #ScienceOutreach",
        "about_title": "About · Fusión en 5 minutos",
        "about_desc": "Why Fusión en 5 minutos exists and who writes it: Humberto Torreblanca, PhD.",
        "about_pill": "About",
        "about_h1": "About the series and its author",
        "about_lead": "Why “Fusión en 5 minutos” exists and who writes it.",
        "about_img_alt": "Illustration: a seesaw tilted toward English, which has 49.5% of web content, while a person pushes a sphere of fusion knowledge toward Spanish, which has 6% of web content and more than 640 million speakers.",
        "about_h_init": "The initiative",
        "about_init": [
            "Almost everything published about fusion energy is in English: scientific papers, industry reports and the news of every new record. And all this is happening at fusion's most exciting moment, with laboratory records, billions of dollars of private investment and a race among countries to build the first power plant. Meanwhile, more than 640 million Spanish speakers are following this story from the outside.",
            "Every week, <strong>Fusión en 5 minutos</strong> (“Fusion in 5 Minutes”) publishes an article in Spanish that explains a fusion topic with clear language, verified figures, everyday analogies and diagrams that help visualize the concepts. Each article is also published in English, so the conversation flows both ways.",
            "The goal is simple: knowledge about the energy of the stars should have no language barriers.",
        ],
        "why_h": "Why it matters",
        "why_cards": [
            ("For journalists", "The mission of journalism is to keep society informed about what is happening today, and journalists are the bridge between discoveries and the public. Fusion is one of the big stories of this decade: it advances every month with new records, investments and agreements between countries. Yet few journalists know this technology in depth, and in Spanish almost no one is telling the story. Society, and especially the Spanish-speaking world, needs to learn about it in time to join this energy revolution rather than be left behind."),
            ("For business leaders", "Fusion is already an industry, with private investment, supply chains and power purchase agreements. Behind it come opportunities in advanced manufacturing, materials, superconducting magnets, software and engineering services. Understanding the technology and its real timelines helps spot early where a company or a country can take part."),
            ("For policymakers", "The countries that define their regulatory frameworks, training programs and participation in international projects today will be the ones that benefit from fusion when it reaches the grid. These articles offer a clear foundation in history, geopolitics, economics and safety for making informed decisions about a technology that could transform energy sovereignty."),
            ("For students", "The fusion industry already employs more than 16,000 people and will need many more: physicists, engineers, programmers, technicians and materials specialists. Many students in Peru and across the Spanish-speaking world could be part of it but don't know where to start in their own language. Each article is a gateway to discover the field and to imagine a career in it."),
        ],
        "analogy": "Analogy",
        "about_analogy": "If the conversation about fusion were a big conference, today almost half the talks would be in English and only 6 in 100 in Spanish. Fusión en 5 minutos wants to be the interpreter in the booth for more than 640 million people.",
        "about_h_author": "The author",
        "about_author": {
            "intro": "Humberto holds a PhD from the University of California, Los Angeles (UCLA), where he was the last doctoral student of <strong>Francis F. Chen</strong>, author of <em>Introduction to Plasma Physics and Controlled Fusion</em>. Since then he has devoted more than 15 years to plasma, in the semiconductor industry, startups, national laboratories and universities.",
            "h_career": "From the chip to fusion",
            "career": "Few careers cover so many sides of plasma. Humberto started out using it to manufacture microprocessors at <strong>Intel Corporation</strong> and then moved into fusion, where he has worked with almost all of its approaches: tokamaks at the <strong>DIII-D National Fusion Facility</strong> in the United States and at the <strong>Swiss Plasma Center at EPFL</strong> in Switzerland, with contributions to ITER; stellarators at <strong>Type One Energy</strong>; and today a linear fusion configuration at <strong>Helion</strong>. At every stage he has brought together public laboratories, private companies and international teams, and he brings that broad view to every article.",
            "h_edu": "A lasting commitment to education",
            "edu_intro": "Alongside his technical career, Humberto has devoted much of his time to bringing science closer to people:",
            "edu": [
                ("Outreach in the laboratories", "For six years he led outreach at DIII-D. He gave tours and demonstrations for all kinds of audiences, created an interactive touch-screen experience for visitors and took part in science fairs in underserved neighborhoods. In Switzerland he drove virtual tours of the Swiss Plasma Center laboratories and simulation apps for teaching physics and engineering."),
                ("Opportunities for Peruvian students", "In 2017 he championed the first internship for Peruvian students at DIII-D. He was a mentor and head of the Physics admissions committee of the REPU program, which places Peruvian undergraduates in research internships at leading institutions, and a coordinator of Clubes de Ciencia Perú."),
                ("Mentoring", "He has advised undergraduate and graduate students on how to apply to doctoral programs and plan their careers. To help them, he created <em>The GradSchool App</em> and <em>Exploratoria Journal</em>, a planner designed to inspire teenagers to discover science and engineering."),
                ("Talks and events", "He gives talks on fusion and graduate studies at universities in Peru, brought the fusion documentary <em>Let There Be Light</em> to Lima and has been a keynote speaker at international events on simulation for fusion."),
            ],
            "close": "<strong>Fusión en 5 minutos</strong> brings these two paths together: the experience of someone who has worked inside the reactors and the drive to help more people understand the energy of the stars in their own language.",
        },
        "about_notice": "<strong>Disclaimer:</strong> This content is intended for educational and outreach purposes, so it aims to provide objective information. Any personal opinions are my own and do not represent the position of my employer or any other organization. Artificial intelligence tools were used in the research, development and design of this website.",
    },
}

THUMBS = {
    "sol": '<svg viewBox="0 0 400 150" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><circle cx="330" cy="70" r="46" fill="#F59E0B"/><circle cx="330" cy="70" r="66" fill="none" stroke="#FCD34D" stroke-width="2" stroke-dasharray="3 9" opacity=".8"/><circle cx="330" cy="70" r="86" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="2 10" opacity=".4"/></svg>',
    "fusion": '<svg viewBox="0 0 400 150" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><g stroke="#2B2F35" stroke-width="2"><circle cx="272" cy="72" r="14" fill="#E11D74"/><circle cx="294" cy="72" r="14" fill="#CBD5E1"/><circle cx="352" cy="58" r="14" fill="#E11D74"/><circle cx="374" cy="58" r="14" fill="#CBD5E1"/><circle cx="363" cy="80" r="14" fill="#CBD5E1"/></g><path d="M308 72 h28" stroke="#fff" stroke-width="3" stroke-dasharray="4 4"/></svg>',
}

FILTER_JS = """<script>
{
  const grid = document.getElementById("grid"), filters = document.getElementById("filters"), empty = document.getElementById("empty");
  filters.addEventListener("click", ev => {
    const b = ev.target.closest(".f"); if (!b) return;
    const x = b.dataset.e;
    filters.querySelectorAll(".f").forEach(f => f.setAttribute("aria-pressed", f === b));
    let n = 0;
    grid.querySelectorAll(".card").forEach(c => {
      const show = !x || c.dataset.axes.split("|").includes(x);
      c.hidden = !show; if (show) n++;
    });
    empty.hidden = n > 0;
    empty.textContent = empty.dataset.t.replace("{x}", b.textContent);
  });
}
</script>"""


def fmt_date(iso, lang):
    y, m, d = (int(p) for p in iso.split("-"))
    if lang == "es":
        return f"{d} de {MONTHS['es'][m - 1]} de {y}"
    return f"{MONTHS['en'][m - 1]} {d}, {y}"


def head(lang, title, desc, root, css, alt_href):
    other = L[lang]["other_lang"]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<link rel="alternate" hreflang="{other}" href="{alt_href}">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{root}assets/css/{css}.css">
</head>
<body>
"""


def nav(lang, root, current, alt_href):
    t = L[lang]
    base = root + ("" if lang == "es" else "en/")
    cur = lambda k: ' aria-current="page"' if current == k else ""
    return f"""<nav class="bar" aria-label="{t['nav_label']}">
  <div class="inner">
    <a class="brand" href="{base}{t['home_file']}">{t['brand']}</a>
    <div class="tabs">
      <a class="tab" href="{base}{t['home_file']}"{cur('home')}>{t['home']}</a>
      <a class="tab" href="{base}{t['about_file']}"{cur('about')}>{t['about']}</a>
      <a class="tab lang" href="{alt_href}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other']}</a>
    </div>
  </div>
</nav>
"""


def footer(lang):
    t = L[lang]
    return f"""<footer>
  <div class="inner">
    <span>{t['brand']} · Humberto Torreblanca, PhD</span>
    <span class="hash">{t['hash']}</span>
  </div>
</footer>
"""


def page_paths(lang):
    """Return (dir prefix, root) for home/about pages."""
    return ("", "") if lang == "es" else ("en/", "../")


def build_home(lang, arts):
    t = L[lang]
    prefix, root = page_paths(lang)
    other = t["other_lang"]
    alt = root + ("en/" if other == "en" else "") + "index.html"
    out = head(lang, t["home_title"], t["home_desc"], root, "home", alt)
    out += nav(lang, root, "home", alt)
    stats = "\n".join(
        f'      <div class="stat" style="--c:var(--{c})"><div class="n">{n}</div><div class="l">{l}</div></div>'
        for (n, l), c in zip(t["stats"], ["violet", "magenta", "orange", "violet"]))
    filters = f'<button class="f" type="button" data-e="" aria-pressed="true">{t["all"]}</button>' + "".join(
        f'<button class="f" type="button" data-e="{a}" aria-pressed="false">{a}</button>' for a in t["axes"])
    cards = []
    for a in arts:
        x = a[lang]
        tags = "".join(f'<span class="tag">{html.escape(e)}</span>' for e in x["axes"])
        cards.append(f"""      <article class="card" data-axes="{'|'.join(x['axes'])}">
        <div class="thumb" style="--g:{a['gradient']}">{THUMBS.get(a['thumb'], '')}<span class="week">{fmt_date(a['date'], lang)}</span></div>
        <div class="body">
          <h3>{html.escape(x['title'])}</h3>
          <p>{html.escape(x['summary'])}</p>
          <div class="meta">{tags}<span>· {t['reading'].format(n=a['minutes'])}</span></div>
          <a class="btn" href="{t['art_dir']}/{x['slug']}.html">{t['read']} <span aria-hidden="true">→</span></a>
        </div>
      </article>""")
    out += f"""
<header class="hero short">
  <div class="inner">
    <div class="txt">
      <h1>{t['hero_h1']}</h1>
      <p>{t['hero_p1']}</p>
      <p>{t['hero_p2']}</p>
    </div>
    <div class="autor"><b>{t['by']}</b><span>{t['role']}</span></div>
  </div>
</header>

<main class="inner">
  <section class="stats" aria-label="{t['stats_label']}">
{stats}
  </section>

  <section class="sec" aria-labelledby="h-art">
    <div class="sec-h"><span class="num" style="--c:var(--violet)">1</span><h2 id="h-art">{t['articles_h']}</h2></div>
    <p class="lead">{t['articles_lead']}</p>
    <div class="filters" id="filters" role="group" aria-label="{t['filter_label']}">{filters}</div>
    <div class="grid" id="grid">
{chr(10).join(cards)}
    </div>
    <p class="empty" id="empty" data-t="{t['empty']}" hidden></p>
  </section>
</main>
"""
    out += footer(lang) + FILTER_JS + "\n</body>\n</html>\n"
    (ROOT / prefix / "index.html").write_text(out, encoding="utf-8")


def build_about(lang):
    t = L[lang]
    prefix, root = page_paths(lang)
    other = t["other_lang"]
    alt = root + ("en/" if other == "en" else "") + L[other]["about_file"]
    out = head(lang, t["about_title"], t["about_desc"], root, "home", alt)
    out += nav(lang, root, "about", alt)
    p = lambda items: "\n".join(f"      <p>{x}</p>" for x in items)
    A = t["about_author"]
    author = (f"      <p>{A['intro']}</p>\n      <h3 class=\"sub-h\">{A['h_career']}</h3>\n      <p>{A['career']}</p>\n"
              f"      <h3 class=\"sub-h\">{A['h_edu']}</h3>\n      <p>{A['edu_intro']}</p>\n      <ul class=\"lista\">\n"
              + "\n".join(f"        <li><strong>{h}.</strong> {x}</li>" for h, x in A["edu"])
              + f"\n      </ul>\n      <p>{A['close']}</p>")
    cards = "\n".join(
        f'      <div class="aud" style="--c:var(--{c})"><h3>{h}</h3><p>{x}</p></div>'
        for (h, x), c in zip(t["why_cards"], ["violet", "magenta", "orange", "violet"]))
    out += f"""
<header class="about-hero">
  <h1 class="sr-only">{t['about_h1']}</h1>
  <img src="{root}assets/img/iniciativa-balancin-{lang}.webp" width="1800" height="1012" alt="{t['about_img_alt']}">
</header>

<main class="inner">
  <section class="sec about">
    <div class="sec-h"><span class="num" style="--c:var(--violet)">1</span><h2>{t['about_h_init']}</h2></div>
{p(t['about_init'])}
    <div class="analogia"><b>{t['analogy']}</b><p>{t['about_analogy']}</p></div>

    <div class="sec-h" style="margin-top:40px"><span class="num" style="--c:var(--magenta)">2</span><h2>{t['why_h']}</h2></div>
    <div class="audiencias">
{cards}
    </div>

    <div class="sec-h" style="margin-top:48px"><span class="num" style="--c:var(--orange);color:#1C1917">3</span><h2>{t['about_h_author']}</h2></div>
    <div class="autor" style="border-left-color:var(--magenta);margin:0 0 16px"><b>Humberto Torreblanca, PhD</b><span>{t['role']}</span></div>
{author}

    <div style="margin-top:56px"><p class="aviso">{t['about_notice']}</p></div>
  </section>
</main>
"""
    out += footer(lang) + "</body>\n</html>\n"
    (ROOT / prefix / t["about_file"]).write_text(out, encoding="utf-8")


def build_article(lang, a):
    t = L[lang]
    other = t["other_lang"]
    x = a[lang]
    prefix = "" if lang == "es" else "en/"
    root = "../" if lang == "es" else "../../"
    home = "../index.html"
    alt = root + ("en/" if other == "en" else "") + f"{L[other]['art_dir']}/{a[other]['slug']}.html"
    body = (ROOT / "content" / lang / f"{x['slug']}.html").read_text(encoding="utf-8")
    body = body.replace("{{IMG}}", root + "assets/img/")
    out = head(lang, f"{x['title']} · {t['brand']}", x["summary"], root, "article", alt)
    out += f"""<nav class="volver-bar" aria-label="{t['nav_label']}"><div class="inner"><a class="marca" href="{home}">{t['brand']}</a><div class="acciones"><a class="volver lang" href="{alt}" hreflang="{other}" lang="{other}">{t['other']}</a><a class="volver" href="{home}"><span aria-hidden="true">←</span> {t['back']}</a></div></div></nav>

{body}
  <p style="margin:32px 0 0"><a class="volver" href="{home}"><span aria-hidden="true">←</span> {t['back']}</a></p>
</main>
</body>
</html>
"""
    d = ROOT / prefix / t["art_dir"]
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{x['slug']}.html").write_text(out, encoding="utf-8")


def main():
    arts = json.loads((ROOT / "articles.json").read_text(encoding="utf-8"))
    (ROOT / "en").mkdir(exist_ok=True)
    for lang in ("es", "en"):
        build_home(lang, arts)
        build_about(lang)
        for a in arts:
            build_article(lang, a)
    print(f"Built {len(arts)} article(s) in 2 languages.")


if __name__ == "__main__":
    main()
