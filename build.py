"""Build the static pages of yuxialiu-rs.github.io.

Edit the content below, then run:  python3 build.py
Shared look lives in assets/style.css; the research diagram in partials_concept.svg.html.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
import hashlib as _h
CSS_V = _h.sha256((ROOT / "assets/style.css").read_bytes()).hexdigest()[:8]
SITE = "https://yuxialiu-rs.github.io"
EMAIL = "yl4369@cornell.edu"
SCHOLAR = "https://scholar.google.com/citations?user=F8yXSr0AAAAJ"
LINKEDIN = "https://www.linkedin.com/in/yuxia-liu-20598b195/"
GITHUB = "https://github.com/yuxialiu-rs"
OPEN_TO = "Open to research positions in academia, government, NGOs and industry."
CV_PDF = "assets/YuxiaLiu_CV.pdf"  # public copy: phone and home address removed
CV_PDF += "?v=" + __import__("hashlib").sha256((Path(__file__).parent / "assets/YuxiaLiu_CV.pdf").read_bytes()).hexdigest()[:8]
CV_UPDATED = "December 2026"
ME = "Liu, Y."

NAV = [
    ("index.html", "Overview"),
    ("research.html", "Research"),
    ("publications.html", "Publications"),
    ("data.html", "Data & Tools"),
    ("cv.html", "CV"),
]


def ext(href):
    return ' target="_blank" rel="noopener"' if href.startswith("http") else ""


def nav(current):
    items = "".join(
        f'<a href="{h}"{" class=\"active\" aria-current=\"page\"" if h == current else ""}>{label}</a>'
        for h, label in NAV
    )
    return f"""<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html">Yuxia Liu</a>
    <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu">
    <label for="navtoggle" class="burger" aria-hidden="true"><span></span><span></span><span></span></label>
    <nav aria-label="Main">{items}</nav>
  </div>
</header>"""


CREDIT = ('<div class="bgcredit">Background: <i>Panoramic Landscape near the River Moselle</i>, '
          'National Gallery of Art, Washington.</div>')

FOOTER = f"""<footer class="site">
  <div class="wrap">
    <div>
      <div class="name">Yuxia Liu</div>
      <div class="role">Postdoctoral Associate · Cornell University</div>
      <div>School of Integrative Plant Science · Cornell University · Ithaca, NY</div>
      <div><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div class="opento">{OPEN_TO}</div>
    </div>
    <div class="social">
      <a href="mailto:{EMAIL}">Email</a>
      <a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a>
      <a href="{LINKEDIN}"{ext(LINKEDIN)}>LinkedIn</a>
      <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
      <a href="{CV_PDF}">CV (PDF)</a>
    </div>
    <div class="fine">© 2026 Yuxia Liu · Background painting: <i>Panoramic Landscape near the River Moselle</i>, National Gallery of Art, Washington.</div>
  </div>
</footer>"""

SCRIPT = """<script>
// reveal on scroll
(function(){var els=document.querySelectorAll('.reveal');if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});
els.forEach(function(e){io.observe(e)});})();
// filter chips: <div class="chips" data-target="#id">, items carry data-tags
document.querySelectorAll('.chips').forEach(function(bar){
  var items=document.querySelectorAll(bar.dataset.target+' [data-tags]');
  bar.addEventListener('click',function(ev){var b=ev.target.closest('.chip');if(!b)return;
    bar.querySelectorAll('.chip').forEach(function(c){c.setAttribute('aria-pressed',c===b)});
    var f=b.dataset.f;items.forEach(function(it){it.classList.toggle('hidden',f!=='all'&&it.dataset.tags.split(' ').indexOf(f)<0)});
    document.querySelectorAll(bar.dataset.target+' [data-group]').forEach(function(g){
      g.classList.toggle('hidden',!g.parentElement.querySelector('[data-group-items=\"'+g.dataset.group+'\"] [data-tags]:not(.hidden)'))});
  });
});
</script>"""

PERSON_LD = json.dumps({
    "@context": "https://schema.org", "@type": "Person", "name": "Yuxia Liu",
    "url": SITE + "/", "image": SITE + "/assets/portrait.jpg", "email": "mailto:" + EMAIL,
    "jobTitle": "Postdoctoral Associate",
    "affiliation": {"@type": "CollegeOrUniversity", "name": "Cornell University"},
    "alumniOf": ["University of Technology Sydney", "Chinese Academy of Sciences"],
    "knowsAbout": ["Remote sensing", "Land surface phenology", "Pollen forecasting", "Ecosystem services", "One Health"],
    "sameAs": [u for u in [SCHOLAR, LINKEDIN, GITHUB] if u.startswith("http")],
})


def page(filename, title, body, description):
    url = SITE + "/" + ("" if filename == "index.html" else filename)
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#c0502f">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={CSS_V}">
<script type="application/ld+json">{PERSON_LD}</script>
</head>
<body>
{nav(filename)}
<main>
{body}
</main>
{FOOTER}
{SCRIPT}
</body>
</html>
"""
    (ROOT / filename).write_text(html_doc, encoding="utf-8")
    print("wrote", filename)


def banner(heading, sub=""):
    sub_html = f'<p class="sub">{sub}</p>' if sub else ""
    return f"""<div class="hero hero-slim">
  <div class="wrap"><div>
    <div class="eyebrow">Yuxia Liu</div>
    <h1>{heading}</h1>
    {sub_html}
  </div></div>
</div>"""


def section(inner, first=True):
    style = ' style="border-top:0"' if first else ""
    return f'<div class="panel"><section{style}><div class="wrap">\n{inner}\n</div></section></div>'


def bold_me(authors):
    return authors.replace(ME, f"<b>{ME}</b>")


# ======================================================================= Overview
concept = (ROOT / "partials_concept.svg.html").read_text(encoding="utf-8")
import hashlib, re as _re
def _v(rel):  # cache-busting: append a short content hash so browsers fetch new images
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:8]
concept = _re.sub(r'href="(assets/[^"?]+\.webp)"', lambda m: f'href="{m.group(1)}?v={_v(m.group(1))}"', concept)
page("index.html", "Yuxia Liu · Remote Sensing, Ecosystem Services & One Health", f"""
<div class="hero">
  <div class="wrap">
    <div>
      <div class="eyebrow">Remote Sensing · Ecosystem Services · One Health</div>
      <h1>Yuxia Liu</h1>
      <p class="lead">I am a Postdoctoral Associate at Cornell University, where I use satellite-based and near-surface remote sensing to track when plants green up, flower, and release pollen, from individual species in dryland rangelands to allergenic pollen seasons in cities. My goal is to turn multi-scale Earth observations into phenology products, pollen forecasts and insights that support ecosystem management and public health.</p>
      <div class="links">
        <a class="btn" href="research.html">Research</a>
        <a class="btn" href="publications.html">Publications</a>
        <a class="btn" href="cv.html">CV</a>
        <a class="btn" href="{LINKEDIN}"{ext(LINKEDIN)}>LinkedIn</a>
        <a class="btn" href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a>
        <a class="btn" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
      </div>
      {CREDIT}
    </div>
    <img class="portrait" src="assets/portrait.jpg" alt="Portrait of Yuxia Liu" width="300" height="300">
  </div>
</div>
{section('<h2 class="reveal">My research at a glance</h2><div class="reveal">' + concept + '</div>')}
""", "Yuxia Liu is a remote sensing scientist at Cornell University studying plant phenology, pollen forecasting, ecosystem services and One Health.")

# ======================================================================= Research
# Each project: thumb, title, plain-language subtitle, tags, status line, authors, links
TAG_LABEL = {"featured": "Featured", "first": "First-author", "pollen": "Pollen & health",
             "phen": "Phenology", "dry": "Drylands", "ongoing": "Ongoing"}
TAG_CLASS = {"pollen": "t-pollen", "phen": "t-phen", "dry": "t-dry", "ongoing": "t-ongoing"}

PROJECTS = [
    dict(slug="pollencast", tags="first pollen ongoing",
         title="Mapping the pollen behind cedar fever",
         sub="Every winter, Ashe juniper releases clouds of pollen across central Texas. For the NASA-funded PollenCAST project, we count juniper pollen cones from drones and calibrate WorldView, PlanetScope and Sentinel-2 imagery to them. The result is a landscape-scale estimate of pollen production that can feed an operational pollen alert system.",
         status="Ongoing \u00b7 NASA PollenCAST (PI: Katz, D.S.W.) \u00b7 Oral talk at AGU26, Dec 2026",
         authors="Liu, Y., Katz, D.S.W., Zonnevylle, H., Foroutan, H., Crimmins, T., Zhu, K., Jarvis, A.",
         links=[]),
    dict(slug="forecast_accuracy", tags="featured first pollen",
         title="How good is your pollen app?",
         sub="We compared four widely used commercial pollen forecasts (Pollen.com, AccuWeather, Google and WeatherTrends360) with measurements from 25 National Allergy Bureau stations from 2022 to 2025. Agreement was modest (Spearman \u03c1 = 0.32\u20130.52) and depended strongly on platform, pollen type and region. Clinical implication: current commercial forecasts should be used only as a rough guide for clinical decision-making, which motivates open and improved pollen forecasting systems.",
         status="Preprint, Zenodo, 2026 \u00b7 Poster at AGU26, Dec 2026",
         authors="Liu, Y., Zonnevylle, H., Huang, S., Zhu, K., Foroutan, H., Zhang, X., Crimmins, T., Bielory, L., Levetin, E., Rorie, A.C., Voelker, D., Robinson, G.S., Gabrish, P., Katz, D.S.W.",
         links=[("Preprint", "https://zenodo.org/records/23371939")]),
    dict(slug="dryland_lsp", tags="featured first phen dry",
         title="A 30 m phenology map for western U.S. drylands",
         sub="By fusing Harmonized Landsat\u2013Sentinel-2 with a reference library of PhenoCam time series from 154 sites, we produced the first gap-free 30 m land surface phenology product (2019\u20132023) across the full western U.S. drylands, agreeing with independent PhenoCam observations within 12 days (R\u00b2 = 0.9). The product opens landscape-scale studies of how dryland vegetation responds to climate variability, supports rangeland management, and lays the groundwork for continental and global phenology products.",
         status="Remote Sensing of Environment, 2026",
         authors="Liu, Y., Zhang, X., Shen, Y., Ye, Y., An, S.",
         links=[("Paper", "https://doi.org/10.1016/j.rse.2026.115588"), ("Data & code", "https://doi.org/10.62812/ceex1495")]),
    dict(slug="multiscale_lsp", tags="first phen dry",
         title="Scaling effects in multi-scale dryland phenology",
         sub="How do phenology retrievals from 3 m PlanetScope, 30 m HLS and 450 m VIIRS relate in heterogeneous rangelands? Across greenup, maturity, senescence and dormancy, sub-pixel heterogeneity is larger in coarser pixels, in the senescence phase and in drought years. A coarse pixel registers an event only after a varying share of its fine pixels has, so the three scales differ by 9\u201331 days on average.",
         status="Agricultural and Forest Meteorology, 2025",
         authors="Liu, Y., Zhang, X., Tran, K.H., Ye, Y., Shen, Y., An, S.",
         links=[("Paper", "https://doi.org/10.1016/j.agrformet.2025.110497")]),
    dict(slug="planetscope_species", tags="first phen dry",
         title="Can PlanetScope see species-specific phenology?",
         sub="Using infrared-enabled PhenoCams at 15 semi-arid sites as ground truth, we tested whether 3 m PlanetScope can detect plant-specific phenology, and proposed a two-step filtering approach that reconstructs high-quality time series from noisy PlanetScope observations. PlanetScope captured greenup and maturity well (R\u00b2 = 0.81\u20130.84) but detected senescence and dormancy later, and EVI2 was the most consistent index across sensors.",
         status="ISPRS Journal of Photogrammetry and Remote Sensing, 2024",
         authors="Liu, Y., Zhang, X., Shen, Y., Ye, Y., Gao, S., Tran, H.K.",
         links=[("Paper", "https://doi.org/10.1016/j.isprsjprs.2024.03.017")]),
    dict(slug="urban_pollen", tags="first pollen",
         title="Where does city pollen come from?",
         sub="Mapping urban grass pollen sources and when they green up, using 10 m Sentinel-2 data in Sydney, Australia.",
         status="Preprint, Research Square, 2024",
         authors="Liu, Y., Huete, A., Xie, Q., Davies, M.J., Beggs, J.P., Abdollahi, A., Pradhan, B., Zhang, X.",
         links=[("Preprint", "https://doi.org/10.21203/rs.3.rs-3894828/v1")]),
    dict(slug="heat", tags="phen dry ongoing",
         title="Drylands under compound drought and heat",
         sub="Droughts and heatwaves increasingly arrive together. I am building 30 m phenology records from harmonized Landsat–Sentinel-2 and PhenoCams to ask when dryland plants green up, brown down and recover after these compound extremes, and which dryland ecosystems are most sensitive.",
         status="Ongoing · new direction",
         authors="Liu, Y.",
         links=[]),
    dict(slug="invasive", tags="phen dry ongoing",
         title="Phenology as a fingerprint for invaders",
         sub="Invasive annual grasses and encroaching woody plants such as juniper grow on their own calendar. I use that timing signal in dense satellite time series to map where they spread, and how invasion links to fire risk and pollen exposure.",
         status="Ongoing · new direction",
         authors="Liu, Y.",
         links=[]),
]


def tag_html(tags):
    out = []
    for t in tags.split():
        if t in ("featured", "first"):
            continue
        out.append(f'<span class="tag {TAG_CLASS.get(t, "")}">{TAG_LABEL[t]}</span>')
    return '<div class="tags">' + "".join(out) + "</div>"


def proj_links(p):
    return "".join(f'<a class="mini" href="{u}" target="_blank" rel="noopener">{l} ↗</a>' for l, u in p["links"])


def thumb_html(p):
    img = (f'<img src="assets/research/{p['slug']}.jpg?v={_v('assets/research/' + p['slug'] + '.jpg')}" '
           f'alt="" loading="lazy" width="800" height="500">')
    full = f"assets/research/{p['slug']}_full.jpg"
    if (ROOT / full).exists():  # click to open the full-size figure
        img = f'<a href="{full}?v={_v(full)}" target="_blank" rel="noopener" title="Open full-size figure">{img}</a>'
    return f'<div class="thumb">{img}</div>'


def proj_card(p):
    return f"""<article class="proj reveal" data-tags="{p['tags']}">
  {thumb_html(p)}
  <div class="body">
    {tag_html(p['tags'])}
    <h3>{p['title']}</h3>
    <p class="subt">{p['sub']}</p>
    <div class="status">{p['status']}</div>
    <div class="authors">{bold_me(p['authors'])}</div>
    <div class="plinks">{proj_links(p)}</div>
  </div>
</article>"""


GRID = PROJECTS
chip_keys = ["all", "pollen", "phen", "dry", "ongoing"]
chips = "".join(
    f'<button class="chip" data-f="{k}" aria-pressed="{str(k == "all").lower()}">'
    f'{"All" if k == "all" else TAG_LABEL[k]}<span class="n">'
    f'{len(GRID) if k == "all" else sum(k in p["tags"].split() for p in GRID)}</span></button>'
    for k in chip_keys)

page("research.html", "Research · Yuxia Liu", banner(
    "Research",
    "When plants green up, flower and release pollen, and what climate change is doing to that timing.") + section(f"""
<p class="lede reveal">My research focuses on detecting plant phenology: the timing of green-up, flowering, senescence and pollen release. I combine PhenoCams, drones and satellites, from 0.5 m WorldView and 3 m PlanetScope to 30 m HLS and 500 m VIIRS, and develop methods that make phenology retrievals more accurate and comparable across scales, especially in sparse, heterogeneous drylands and for allergenic pollen sources. Building on these phenology products, my next step is to ask what plant timing tells us about ecosystems and people: how drylands respond to compound drought and heat, how invasive plants spread, and when pollen seasons begin and how intense they will be.</p>


<h2 class="reveal" style="margin-bottom:16px">Projects</h2>
<div class="chips" data-target="#projects" role="group" aria-label="Filter projects">{chips}</div>
<div id="projects" class="proj-grid">
{chr(10).join(proj_card(p) for p in GRID)}
</div>

<h2 class="reveal" style="margin-top:64px">Funded projects</h2>
<h3 class="reveal grp">Co-Investigator</h3>
<div class="grants reveal">
  <div class="grant"><b>Detection of species-specific plant phenology from PlanetScope time series for rangeland management of the western United States</b>
    <div class="who">NASA · PI: Dr. Xiaoyang Zhang · South Dakota State University · 2023 – 2025</div>
    <div class="role">Role: Co-Investigator. Compared and upscaled phenology from PlanetScope, HLS and VIIRS, and fused HLS with PhenoCam time series to improve 30 m dryland phenology.</div></div>
</div>
<h3 class="reveal grp">Participating projects</h3>
<div class="grants reveal">
  <div class="grant"><b>Pollen: Cupressaceae Alert System for Texas (PollenCAST)</b>
    <div class="who">NASA · PI: Dr. Daniel Katz · Cornell University · 2026 – present</div>
    <div class="role">Role: Project postdoc. Leading the remote sensing of Ashe juniper pollen production: mapping pollen cone density from drones and scaling it to WorldView, PlanetScope and Sentinel-2 imagery, and evaluating pollen forecasts.</div></div>
  <div class="grant"><b>Investigation of PlanetScope time series observations for detecting land surface phenology in the semiarid western United States</b>
    <div class="who">NASA · PI: Dr. Xiaoyang Zhang · South Dakota State University · 2022 – 2024</div>
    <div class="role">Role: Postdoctoral researcher. Led the detection and PhenoCam-based evaluation of plant-specific phenology from 3 m PlanetScope time series in semi-arid rangelands.</div></div>
  <div class="grant"><b>AusPollen Partnership: standardised pollen monitoring and forecasting for Australia</b>
    <div class="who">NHMRC Partnership Project · Lead CI: Prof. Janet Davies (QUT) · CI: Prof. Alfredo Huete (UTS) · 2016 – 2020</div>
    <div class="role">Role: Ph.D. researcher. Monitored grass phenology with PhenoCams at pollen monitoring sites and mapped urban grass pollen sources with Sentinel-2.</div></div>
</div>
"""), "Research by Yuxia Liu: pollen forecasting, dryland land surface phenology, and multi-scale remote sensing with PhenoCams, drones and satellites.")

# ======================================================================= Publications
# (year, title, authors, venue, details, doi or url, kind)  kind: article | preprint | report
PUBS = [
    (2027, "Accuracy of commercial pollen forecasts in the United States",
     "Liu, Y., Zonnevylle, H., Huang, S., Zhu, K., Foroutan, H., Zhang, X., Crimmins, T., Bielory, L., Levetin, E., Rorie, A.C., Voelker, D., Robinson, G.S., Gabrish, P., Katz, D.S.W.", "Preprint, Zenodo", "",
     "https://zenodo.org/records/23371939", "preprint"),
    (2027, "Phenological variations in canopy greenness across Amazon evergreen forests observed from GOES-16 ABI",
     "Gao, S., Zhang, X., Ye, Y., Liu, Y., An, S., Shen, Y.", "Agricultural and Forest Meteorology", "393, 111645",
     "https://doi.org/10.1016/j.agrformet.2026.111645", "article"),
    (2026, "Enhanced land surface phenology detections in the western U.S. drylands by fusing harmonized Landsat and Sentinel-2 observations with near-surface PhenoCam time series",
     "Liu, Y., Zhang, X., Shen, Y., Ye, Y., An, S.", "Remote Sensing of Environment", "345, 115588",
     "https://doi.org/10.1016/j.rse.2026.115588", "article"),
    (2026, "Irrigation drives dryland productivity gains in Asian endorheic basins",
     "Zhu, X., Cao, C., Ma, X., Huete, A., Gao, S., Liu, Y., Gao, S., Migliavacca, M., Luo, Y., Li, Y., Liang, Y., Luo, K., Yan, K., Yang, W.",
     "Communications Earth & Environment", "7", "https://doi.org/10.1038/s43247-026-03989-9", "article"),
    (2026, "Reversal of temperature sensitivity in vegetation greenness rates along aridity gradients across global ecoregions",
     "An, S., Zhang, X., Henebry, G.M., Chen, A., Ye, Y., Liu, Y., Tran, K., Shen, Y., Li, F.", "Earth's Future", "14(9), e2026EF008814",
     "https://doi.org/10.1029/2026EF008814", "article"),
    (2026, "Towards operational tracking of weekly crop progress using VIIRS land surface phenology product across the continental United States",
     "Malik, N.A., Zhang, X., Shen, Y., Yang, Z., Ye, Y., Liu, Y.", "ISPRS Journal of Photogrammetry and Remote Sensing", "234, 337–354",
     "https://doi.org/10.1016/j.isprsjprs.2026.02.032", "article"),
    (2026, "Improvement of the consistency among long-term global land surface phenology products derived from AVHRR, MODIS, and VIIRS observations",
     "Ye, Y., Zhang, X., Shen, Y., Tran, K.H., Gao, S., Liu, Y., An, S.", "ISPRS Journal of Photogrammetry and Remote Sensing", "232, 369–388",
     "https://doi.org/10.1016/j.isprsjprs.2025.12.010", "article"),
    (2026, "Long-term trends in global natural vegetation greenness rate and its climatic drivers in a warming world",
     "An, S., Zhang, X., Ye, Y., Tran, K., Liu, Y.", "Journal of Geophysical Research: Biogeosciences", "",
     "https://doi.org/10.1029/2025JG009089", "article"),
    (2025, "Development of an enhanced hybrid piecewise logistic model for retrieving land surface phenology in drylands",
     "Ye, Y., Zhang, X., Wang, J., Tran, K., Liu, Y., Shen, Y., Gao, S., An, S.", "Remote Sensing of Environment", "330, 114982",
     "https://doi.org/10.1016/j.rse.2025.114982", "article"),
    (2025, "An insight into long-term continuity in global land surface phenology: A comparative analysis of MODIS and VIIRS products",
     "Tran, K.H., Zhang, X., Ye, Y., Henebry, G.M., Friedl, M.A., Shen, Y., Liu, Y., An, S., Gao, S.", "Remote Sensing of Environment", "331, 115024",
     "https://doi.org/10.1016/j.rse.2025.115024", "article"),
    (2025, "Heterogeneous land surface phenology challenges the comparison among PlanetScope, HLS, and VIIRS detections in semi-arid rangelands",
     "Liu, Y., Zhang, X., Tran, K.H., Ye, Y., Shen, Y., An, S.", "Agricultural and Forest Meteorology", "366, 110497",
     "https://doi.org/10.1016/j.agrformet.2025.110497", "article"),
    (2025, "A transformer-based model for detecting land surface phenology from the irregular harmonized Landsat and Sentinel-2 time series across the United States",
     "Tran, H.K., Zhang, X., Shen, Y., Ye, Y., Liu, Y., An, S.", "Remote Sensing of Environment", "320, 114656",
     "https://doi.org/10.1016/j.rse.2025.114656", "article"),
    (2025, "Near real-time corn and soybean mapping at field-scale by blending crop phenometrics with growth magnitude from multiple temporal and spatial satellite observations",
     "Shen, Y., Zhang, X., Tran, H.K., Ye, Y., Gao, S., Liu, Y., An, S.", "Remote Sensing of Environment", "318, 114605",
     "https://doi.org/10.1016/j.rse.2025.114605", "article"),
    (2024, "Evaluation of PlanetScope-detected plant-specific phenology using infrared-enabled PhenoCam observations in semi-arid ecosystems",
     "Liu, Y., Zhang, X., Shen, Y., Ye, Y., Gao, S., Tran, H.K.", "ISPRS Journal of Photogrammetry and Remote Sensing", "210, 242–259",
     "https://doi.org/10.1016/j.isprsjprs.2024.03.017", "article"),
    (2024, "Informing spatial distributions and temporal variations of grass pollen sources in urban landscapes using 10 m Sentinel-2 data",
     "Liu, Y., Huete, A., Xie, Q., Davies, M.J., Beggs, J.P., Abdollahi, A., Pradhan, B., Zhang, X.", "Research Square (preprint)", "",
     "https://doi.org/10.21203/rs.3.rs-3894828/v1", "preprint"),
    (2024, "Floating in the air: forecasting allergenic pollen concentration for managing urban public health",
     "Zhu, X., Ma, X., Zhang, Z., Liu, Y., Luo, Y., Yan, K., Pei, T., Huete, A.", "International Journal of Digital Earth", "17(1)",
     "https://doi.org/10.1080/17538947.2024.2306894", "article"),
    (2024, "A holistic big data approach to understand and manage increasing pollen-induced respiratory allergies under global change",
     "Ma, X., Huete, A., Liu, Y., Nguyen, H., Miura, T., Chen, M., Li, X., Asrar, G.", "Global Change Biology", "30(8), e17451",
     "https://doi.org/10.1111/gcb.17451", "article"),
    (2024, "Analyzing GOES-R ABI BRDF-adjusted EVI2 time series by comparing with VIIRS observations over the CONUS",
     "Shen, Y., Zhang, X., Gao, S., Zhang, H., Schaaf, C., Wang, W., Ye, Y., Liu, Y., Tran, H.K.", "Remote Sensing of Environment", "302, 113972",
     "https://doi.org/10.1016/j.rse.2023.113972", "article"),
    (2023, "HP-LSP: A reference of land surface phenology from fused Harmonized Landsat and Sentinel-2 with PhenoCam data",
     "Tran, H.K., Zhang, X., Ye, Y., Shen, Y., Gao, S., Liu, Y., Richardson, A.D.", "Scientific Data", "10, 691",
     "https://doi.org/10.1038/s41597-023-02605-1", "article"),
    (2023, "Developing an operational algorithm for near-real-time monitoring of crop progress at field scales by fusing harmonized Landsat and Sentinel-2 time series with geostationary satellite observations",
     "Shen, Y., Zhang, X., Yang, Z., Ye, Y., Wang, J., Gao, S., Liu, Y., Wang, W., Tran, H.K., Ju, J.", "Remote Sensing of Environment", "296, 113729",
     "https://doi.org/10.1016/j.rse.2023.113729", "article"),
    (2022, "Monitoring nature's calendar from space: Emerging topics in land surface phenology and associated opportunities for science applications",
     "Ma, X., Zhu, X., Xie, Q., Jin, J., Zhou, Y., Luo, Y., Liu, Y., Tian, J., Zhao, Y.", "Global Change Biology", "28, 7186–7204",
     "https://doi.org/10.1111/gcb.16436", "article"),
    (2022, "Short-time-series grassland mapping using Sentinel-2 imagery and deep learning-based architecture",
     "Abdollahi, A., Liu, Y., Pradhan, B., Huete, A., Dikshit, A., Tran, N.N.", "The Egyptian Journal of Remote Sensing and Space Science", "25, 673–685",
     "https://doi.org/10.1016/j.ejrs.2022.06.002", "article"),
    (2022, "Fairwater Living Laboratory Milestone 4: UTS research report outcomes for energy, network demand, residents and community, resilience, urban heat effects and commerciality",
     "Thomas, L., Wilkinson, S.J., Wyndham, J., Huete, A., Biloria, N., Woods, A., Kalali, P., Powles, R., Srivastava, A., Liu, Y., Bulut, M., Dritsa, D., Runck, M., Dwyer, S.",
     "University of Technology Sydney, technical report", "", "", "report"),
    (2016, "Improved modelling of land surface phenology using MODIS land surface reflectance and temperature at evergreen needleleaf forests of central North America",
     "Liu, Y., Wu, C., Peng, D., Xu, S., Gonsamo, A., Jassal, R.S., Arain, M.A., Lu, L., Fang, B., Chen, J.M.", "Remote Sensing of Environment", "176, 152–162",
     "https://doi.org/10.1016/j.rse.2016.01.021", "article"),
]
DATA = [
    (2026, "HLS–PhenoCam land surface phenology: code and data release",
     "Liu, Y., Zhang, X., Shen, Y., Ye, Y., An, S.", "South Dakota State University", "https://doi.org/10.62812/ceex1495"),
]


def is_first(a):
    return a.startswith(ME)


n_articles = sum(p[6] == "article" for p in PUBS)
n_first = sum(is_first(p[2]) for p in PUBS)
journals = {p[3] for p in PUBS if p[6] == "article"}
n_rse = sum(p[3] == "Remote Sensing of Environment" for p in PUBS)


def pub_li(y, title, authors, venue, details, link, kind):
    tags = ["first"] if is_first(authors) else []
    tags.append(kind)
    t = f'<a href="{link}" target="_blank" rel="noopener">{title}</a>' if link else title
    badge = '<span class="badge">First author</span>' if is_first(authors) else ""
    det = f", {details}" if details else ""
    acts = f'<a class="mini" href="{link}" target="_blank" rel="noopener">{"DOI" if "doi.org" in link else "Link"} ↗</a>' if link else ""
    return (f'<li data-tags="all {" ".join(tags)}"><div><div class="title">{t}{badge}</div>'
            f'<div class="meta">{bold_me(authors)} · <i>{venue}</i>{det} · {y}</div></div>'
            f'<div class="acts">{acts}</div></li>')


years = sorted({p[0] for p in PUBS}, reverse=True)
groups = []
for y in years:
    items = "\n".join(pub_li(*p) for p in PUBS if p[0] == y)
    groups.append(f'<div><div class="year" data-group="{y}">{y}</div><ul class="pubs" data-group-items="{y}">{items}</ul></div>')
data_items = "\n".join(
    f'<li><div><div class="title"><a href="{u}" target="_blank" rel="noopener">{t}</a></div>'
    f'<div class="meta">{bold_me(a)} · {v} · {y}</div></div>'
    f'<div class="acts"><a class="mini" href="{u}" target="_blank" rel="noopener">DOI ↗</a></div></li>'
    for y, t, a, v, u in DATA)

pchips = (f'<button class="chip" data-f="all" aria-pressed="true">All<span class="n">{len(PUBS)}</span></button>'
          f'<button class="chip" data-f="first" aria-pressed="false">First-author<span class="n">{n_first}</span></button>'
          f'<button class="chip" data-f="article" aria-pressed="false">Journal articles<span class="n">{n_articles}</span></button>')

page("publications.html", "Publications · Yuxia Liu", banner(
    "Publications", "Peer-reviewed work on phenology, pollen and Earth observation. My name is in bold.") + section(f"""
<p style="margin:-10px 0 24px"><a class="btn" href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar profile ↗</a></p>
<div class="chips" data-target="#publist" role="group" aria-label="Filter publications">{pchips}</div>
<div id="publist">
{chr(10).join(groups)}
</div>
<h2 style="margin:48px 0 8px">Data &amp; code</h2>
<ul class="pubs">{data_items}</ul>
"""), "Publications by Yuxia Liu on land surface phenology, pollen forecasting and remote sensing, with DOI links.")

# ======================================================================= Data & Tools
PLATFORMS = [
    ("Satellites", "Harmonized Landsat–Sentinel-2 (HLS) · Sentinel-2 · PlanetScope · WorldView · VIIRS · MODIS"),
    ("Near-surface & airborne", "PhenoCam networks · UAV multispectral and RGB imagery"),
    ("Ground truth", "Airborne pollen counts · field phenology observations · forest inventory"),
    ("Methods", "Land surface phenology retrieval · PhenoCam–satellite data fusion · cross-sensor calibration and harmonization of commercial and public satellite time series · cross-scale validation"),
    ("Machine learning & AI", "Supervised classification of drone and satellite imagery (e.g., random forests) · individual-tree segmentation · ML-based gap filling and fusion of satellite time series"),
    ("Computing", "Strong Linux and high-performance computing (HPC) background · large-scale processing of multi-sensor satellite time series · Python · R"),
]
plat_html = "\n".join(f'<div class="plat reveal"><h3>{h}</h3><p>{t}</p></div>' for h, t in PLATFORMS)
page("data.html", "Data & Tools · Yuxia Liu", banner(
    "Data & Tools", "Open datasets, code and the Earth observation toolkit behind my research.") + section(f"""
<h2 class="reveal">Open data &amp; code</h2>
<ul class="pubs reveal">
{data_items}
</ul>
<div class="cvcta reveal" style="margin-top:28px">
  <div><h2>Code on GitHub</h2><div>Analysis code and tools are shared on my GitHub as projects are published.</div></div>
  <a class="btn" href="{GITHUB}" target="_blank" rel="noopener">github.com/yuxialiu-rs ↗</a>
</div>
<h2 class="reveal" style="margin-top:48px">What I work with</h2>
<div class="plats">
{plat_html}
</div>
"""), "Open datasets, code and Earth observation tools from Yuxia Liu: land surface phenology, PhenoCam, HLS, PlanetScope and pollen data.")

# ======================================================================= CV
page("cv.html", "CV · Yuxia Liu", banner("CV") + section(f"""
<div class="cvcta reveal">
  <div><h2>Full CV</h2><div>Appointments, publications, talks, service and awards. Updated {CV_UPDATED}.</div><div class="opento">{OPEN_TO}</div></div>
  <a class="btn" href="{CV_PDF}" target="_blank" rel="noopener">Download CV (PDF)</a>
</div>

<h2 class="reveal">Experience &amp; education</h2>
<div class="timeline reveal">
  <div class="tl"><div class="yr">2026 – now</div><div><div class="what">Postdoctoral Associate</div><div class="where">School of Integrative Plant Science, Cornell University, with Dr. Daniel Katz</div></div></div>
  <div class="tl"><div class="yr">2022 – 2026</div><div><div class="what">Postdoctoral Research Associate</div><div class="where">Geospatial Sciences Center of Excellence, South Dakota State University, with Dr. Xiaoyang Zhang</div></div></div>
  <div class="tl"><div class="yr">2017 – 2022</div><div><div class="what">Ph.D., Geographic Information Systems</div><div class="where">University of Technology Sydney, Australia, with Dr. Alfredo Huete</div></div></div>
  <div class="tl"><div class="yr">2014 – 2017</div><div><div class="what">M.S., Electronic and Communication Engineering</div><div class="where">Institute of Remote Sensing and Digital Earth, Chinese Academy of Sciences, with Dr. Chaoyang Wu</div></div></div>
  <div class="tl"><div class="yr">2010 – 2014</div><div><div class="what">B.S., Geographic Information Systems</div><div class="where">Xi’an University of Science and Technology, China</div></div></div>
</div>


<h2 class="reveal" style="margin-top:52px">Teaching</h2>
<div class="grants reveal">
  <div class="grant"><b>Quantifying allergenic juniper pollen production with multi-scale remote sensing (NASA PollenCAST)</b>
    <div class="who">Guest lecture · PLSCI 4450/6450 Urban Plants and Public Health (Dr. Daniel Katz) · Cornell University · November 10, 2026</div>
    <div class="role">Walked students through a research project from question to data, methods and open challenges, using multi-scale remote sensing to estimate allergenic pollen production.</div></div>
  <div class="grant"><b>Detecting the seasons in drylands: multi-scale remote sensing of phenology</b>
    <div class="who">Guest lecture · PLSCI 4290/5290 Remote Sensing and Modeling for Ecosystems (Prof. Ying Sun) · Cornell University · September 2026</div>
    <div class="role">Graduate-level lecture on why land surface phenology is hard to retrieve in drylands, how sensor resolution changes the observed signal, scaling from 3 m to 500 m, and fusing PhenoCam with satellite data.</div></div>
</div>

<div class="two reveal" style="margin-top:52px">
  <div>
    <h3 style="margin-bottom:14px">Selected presentations</h3>
    <ul class="plain">
      <li>AGU 2026, San Francisco (oral): Detecting juniper pollen cone density using multi-scale remote sensing</li>
      <li>AGU 2026, San Francisco (poster): Assessing the accuracy of commercial pollen forecasts across the contiguous U.S.</li>
      <li>AGU 2025, New Orleans: Species-specific plant phenology from PlanetScope in arid and semiarid rangelands</li>
      <li>AGU 2025, New Orleans: Fusing HLS with PhenoCam for dryland phenology</li>
      <li>AGU 2024, Washington D.C. (poster): Multi-scale LSP from PlanetScope, HLS, and VIIRS</li>
      <li>EGU 2020, Vienna (oral): Multi-scale phenology from time-lapse cameras to Sentinel-2 and MODIS</li>
    </ul>
  </div>
  <div>
    <h3 style="margin-bottom:14px">Service</h3>
    <ul class="plain">
      <li>Primary convener, AGU25 Session B058 on land surface phenology</li>
      <li>Guest editor, <i>Remote Sensing</i> special issue “Advances in Detecting and Understanding Land Surface Phenology” (2025)</li>
      <li>Guest editor, <i>Sustainability</i> special issue “Remote Sensing Monitoring of Resources and Ecological Environment” (2023)</li>
      <li>Reviewer for remote sensing and ecology journals</li>
      <li>Mentor for undergraduate researchers</li>
    </ul>
    <h3 style="margin:28px 0 14px">Awards</h3>
    <ul class="plain">
      <li>Maxar Spatial Challenge, Second Prize (2020)</li>
      <li>International Research Scholarship &amp; President’s Scholarship, UTS (2017–2021)</li>
      <li>Outstanding Postgraduate Award, IRSDE, Chinese Academy of Sciences (2017)</li>
      <li>National Scholarship for Graduate Students, Ministry of Education, China (2016)</li>
    </ul>
  </div>
</div>
"""), "CV of Yuxia Liu: appointments at Cornell University and South Dakota State University, Ph.D. from the University of Technology Sydney.")

# ======================================================================= sitemap
pages = [h for h, _ in NAV]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{'' if p == 'index.html' else p}</loc></url>\n" for p in pages)
    + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
print("wrote sitemap.xml, robots.txt")
