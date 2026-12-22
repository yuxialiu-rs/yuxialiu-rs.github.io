"""Build the static pages of yuxialiu-rs.github.io.

Edit the content below, then run:  python3 build.py
Shared look lives in assets/style.css; the research diagram in partials_concept.svg.html.
"""
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "yl4369@cornell.edu"
LINKEDIN = "#"  # TODO: paste LinkedIn profile URL
SCHOLAR = "#"   # TODO: paste Google Scholar URL
CV_PDF = ""     # TODO: e.g. "assets/YuxiaLiu_CV.pdf" (public version: no phone / home address)

NAV = [
    ("index.html", "Overview"),
    ("research.html", "Research"),
    ("publications.html", "Publications"),
    ("news.html", "News"),
    ("cv.html", "CV"),
]


def nav(current):
    items = "".join(
        f'<a href="{href}"{" class=\"active\"" if href == current else ""}>{label}</a>'
        for href, label in NAV
    )
    items += f'<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a>'
    return f"""<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html">Yuxia Liu</a>
    <nav>{items}</nav>
  </div>
</header>"""


CREDIT = ('<div class="bgcredit">Background: <i>Panoramic Landscape near the River Moselle</i>, '
          'National Gallery of Art, Washington.</div>')

FOOTER = f"""<footer class="panel">
  <div class="wrap">
    <a href="mailto:{EMAIL}">{EMAIL}</a> · Cornell University · Ithaca, NY<br>
    © 2026 Yuxia Liu
  </div>
</footer>"""


def page(filename, title, body, description="Yuxia Liu: remote sensing, ecosystem services and One Health."):
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="assets/portrait.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
{nav(filename)}
<main>
{body}
</main>
{FOOTER}
</body>
</html>
"""
    (ROOT / filename).write_text(html, encoding="utf-8")
    print("wrote", filename)


def banner(heading):
    """Slim painting banner used at the top of every sub-page."""
    return f"""<div class="hero hero-slim">
  <div class="wrap"><div>
    <div class="eyebrow">Yuxia Liu</div>
    <h1>{heading}</h1>
  </div></div>
</div>"""


def section(inner):
    return f'<div class="panel"><section style="border-top:0"><div class="wrap">\n{inner}\n</div></section></div>'


# ---------------------------------------------------------------- Overview
concept = (ROOT / "partials_concept.svg.html").read_text(encoding="utf-8")
cv_button = f'<a class="btn" href="{CV_PDF or "cv.html"}">CV</a>'
page("index.html", "Yuxia Liu · Remote Sensing, Ecosystem Services & One Health", f"""
<div class="hero">
  <div class="wrap">
    <div>
      <div class="eyebrow">Remote Sensing · Ecosystem Services · One Health</div>
      <h1>Yuxia Liu</h1>
      <p class="lead">I use satellites, near-surface cameras, and machine learning to track when plants green up, flower, and release pollen, from individual species in dryland rangelands to allergenic pollen seasons in cities. My goal is to turn multi-scale Earth observations into forecasts that help people and ecosystems.</p>
      <div class="links">
        <a class="btn primary" href="research.html">Research</a>
        <a class="btn" href="publications.html">Publications</a>
        <a class="btn" href="news.html">News</a>
        {cv_button}
        <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      </div>
      {CREDIT}
    </div>
    <img class="portrait" src="assets/portrait.jpg" alt="Portrait of Yuxia Liu">
  </div>
</div>
{section('<h2>My research at a glance</h2>' + concept)}
""")

# ---------------------------------------------------------------- Research
page("research.html", "Research · Yuxia Liu", banner("Research") + section("""
<div class="cards">
  <div class="card">
    <span class="tag gold">Pollen</span>
    <h3>Pollen forecasting: PollenCAST</h3>
    <p>A NASA-funded alert system for Cupressaceae (mountain cedar) pollen in Texas. We combine UAV and satellite imagery (Sentinel-2, PlanetScope, WorldView) to detect juniper pollen cone density, the foundation for landscape-scale pollen production estimates and forecasts.</p>
  </div>
  <div class="card">
    <span class="tag gold">One Health</span>
    <h3>How good are commercial pollen forecasts?</h3>
    <p>Millions of people check pollen apps every day. We compared four commercial platforms against observations from 25 National Allergy Bureau stations across the U.S. and found only modest accuracy, which makes the case for open, process-based forecasts.</p>
  </div>
  <div class="card">
    <span class="tag">Phenology</span>
    <h3>Species-specific phenology from space</h3>
    <p>Using daily 3 m PlanetScope imagery and infrared-enabled PhenoCams to detect phenology at the level of individual plant species in semi-arid rangelands of the western U.S.</p>
  </div>
  <div class="card">
    <span class="tag">Drylands</span>
    <h3>30 m land surface phenology in drylands</h3>
    <p>Fusing Harmonized Landsat and Sentinel-2 (HLS) with PhenoCam time series for U.S. drylands, where sparse vegetation and subtle growth signals make phenology hard to detect. Comparing PlanetScope, HLS, and VIIRS to understand how heterogeneity and scale shape what we observe.</p>
  </div>
  <div class="card">
    <span class="tag">Climate extremes</span>
    <h3>Drought, heat, and dryland ecosystems</h3>
    <p>Exploring how compound drought and heat events affect dryland phenology, and how phenological signals can help track invasive species.</p>
  </div>
  <div class="card">
    <span class="tag gold">Urban health</span>
    <h3>Pollen sources in cities</h3>
    <p>Mapping where and when grass pollen sources green up in urban landscapes with 10 m Sentinel-2 data. This work started during my Ph.D. in Sydney, Australia.</p>
  </div>
</div>
"""))

# ---------------------------------------------------------------- Publications
PUBS = [
    ("Enhancing dryland land surface phenology by fusing Harmonized Landsat and Sentinel-2 with PhenoCam time series",
     "<b class=\"me\">Liu, Y.</b>, Zhang, X., Ye, Y., Shen, Y., An, S.", "Remote Sensing of Environment", "2026, 345, 115588"),
    ("Towards operational tracking of weekly crop progress using VIIRS land surface phenology product across the continental United States",
     "Malik, N. A., Zhang, X., Shen, Y., Yang, Z., Ye, Y., <b class=\"me\">Liu, Y.</b>", "ISPRS Journal of Photogrammetry and Remote Sensing", "2026, 234, 337–354"),
    ("Long-term trends in global natural vegetation greenness rate and its climatic drivers in a warming world",
     "An, S., Zhang, X., Ye, Y., Tran, K., <b class=\"me\">Liu, Y.</b>", "Journal of Geophysical Research: Biogeosciences", "2026"),
    ("Heterogeneous land surface phenology challenges the comparison among PlanetScope, HLS, and VIIRS detections in semi-arid rangelands",
     "<b class=\"me\">Liu, Y.</b>, Zhang, X., Tran, K.H., Ye, Y., Shen, Y., An, S.", "Agricultural and Forest Meteorology", "2025, 366, 110497"),
    ("An insight into long-term continuity in global land surface phenology: A comparative analysis of MODIS and VIIRS products",
     "Tran, K.H., Zhang, X., Ye, Y., Henebry, G.M., Friedl, M.A., Shen, Y., <b class=\"me\">Liu, Y.</b>, An, S., Gao, S.", "Remote Sensing of Environment", "2025, 331, 115024"),
    ("A transformer-based model for detecting land surface phenology from the irregular harmonized Landsat and Sentinel-2 time series across the United States",
     "Tran, H.K., Zhang, X., Shen, Y., Ye, Y., <b class=\"me\">Liu, Y.</b>, An, S.", "Remote Sensing of Environment", "2025, 320, 114656"),
    ("Near real-time corn and soybean mapping at field-scale by blending crop phenometrics with growth magnitude from multiple temporal and spatial satellite observation",
     "Shen, Y., Zhang, X., Tran, H.K., Ye, Y., Gao, S., <b class=\"me\">Liu, Y.</b>, An, S.", "Remote Sensing of Environment", "2025, 318, 114605"),
    ("Evaluation of PlanetScope-detected plant-specific phenology using infrared-enabled PhenoCam observations in semi-arid ecosystems",
     "<b class=\"me\">Liu, Y.</b>, Zhang, X., Shen, Y., Ye, Y., Gao, S., Tran, H.K.", "ISPRS Journal of Photogrammetry and Remote Sensing", "2024, 210, 242–259"),
    ("Informing spatial distributions and temporal variations of grass pollen sources in urban landscapes using 10 m Sentinel-2 data",
     "<b class=\"me\">Liu, Y.</b>, Huete, A., Xie, Q., Davies, M.J., Beggs, J.P., Abdollahi, A., Pradhan, B., Zhang, X.", "Research Square (preprint)", "2024"),
    ("Floating in the air: forecasting allergenic pollen concentration for managing urban public health",
     "Zhu, X., Ma, X., Zhang, Z., <b class=\"me\">Liu, Y.</b>, Luo, Y., Yan, K., Pei, T., Huete, A.", "International Journal of Digital Earth", "2024, 17(1)"),
    ("A holistic big data approach to understand and manage increasing pollen-induced respiratory allergies under global change",
     "Ma, X., Huete, A., <b class=\"me\">Liu, Y.</b>, Nguyen, H., Miura, T., Chen, M., Li, X., Asrar, G.", "Global Change Biology", "2024, 30(8), e17451"),
    ("Analyzing GOES-R ABI BRDF-adjusted EVI2 time series by comparing with VIIRS observations over the CONUS",
     "Shen, Y., Zhang, X., Gao, S., Zhang, H., Schaaf, C., Wang, W., Ye, Y., <b class=\"me\">Liu, Y.</b>, Tran, H.K.", "Remote Sensing of Environment", "2024, 302, 113972"),
    ("HP-LSP: A reference of land surface phenology from fused Harmonized Landsat and Sentinel-2 with PhenoCam data",
     "Tran, H.K., Zhang, X., Ye, Y., Shen, Y., Gao, S., <b class=\"me\">Liu, Y.</b>, Richardson, A.D.", "Scientific Data", "2023, 10, 691"),
    ("Developing an operational algorithm for near-real-time monitoring of crop progress at field scales by fusing harmonized Landsat and Sentinel-2 time series with geostationary satellite observations",
     "Shen, Y., Zhang, X., Yang, Z., Ye, Y., Wang, J., Gao, S., <b class=\"me\">Liu, Y.</b>, Wang, W., Tran, H.K., Ju, J.", "Remote Sensing of Environment", "2023, 296, 113729"),
    ("Monitoring nature's calendar from space: Emerging topics in land surface phenology and associated opportunities for science applications",
     "Ma, X., Zhu, X., Xie, Q., Jin, J., Zhou, Y., Luo, Y., <b class=\"me\">Liu, Y.</b>, Tian, J., Zhao, Y.", "Global Change Biology", "2022, 28, 7186–7204"),
    ("Short-time-series grassland mapping using Sentinel-2 imagery and deep learning-based architecture",
     "Abdollahi, A., <b class=\"me\">Liu, Y.</b>, Pradhan, B., Huete, A., Dikshit, A., Tran, N.N.", "The Egyptian Journal of Remote Sensing and Space Science", "2022, 25, 673–685"),
    ("Improved modelling of land surface phenology using MODIS land surface reflectance and temperature at evergreen needleleaf forests of central North America",
     "<b class=\"me\">Liu, Y.</b>, Wu, C., Peng, D., Xu, S., Gonsamo, A., Jassal, R.S., Arain, M.A., Lu, L., Fang, B., Chen, J.M.", "Remote Sensing of Environment", "2016, 176, 152–162"),
]
pub_items = "\n".join(
    f'<li><div class="title">{t}</div><div class="meta">{a} · <i>{j}</i>, {y}</div></li>' for t, a, j, y in PUBS
)
page("publications.html", "Publications · Yuxia Liu", banner("Publications") + section(f"""
<p class="note" style="margin-top:0">Journal articles and preprints, newest first. My name is in bold.</p>
<ul class="pubs">
{pub_items}
</ul>
"""))

# ---------------------------------------------------------------- News
NEWS = [
    ("Dec 2026", "Presented two studies at <b>AGU26</b> in San Francisco: an oral talk on detecting juniper pollen cone density with multi-scale remote sensing (PollenCAST), and a poster on the accuracy of commercial pollen forecasts across the U.S."),
    ("2026", "New paper in <i>Remote Sensing of Environment</i>: enhancing dryland land surface phenology by fusing HLS with PhenoCam time series."),
    ("Jan 2026", "Joined <b>Cornell University</b> as a Postdoctoral Associate with Dr. Daniel Katz, working on the NASA-funded PollenCAST project."),
    ("Dec 2025", "Convened AGU25 session B058, <i>Land Surface Phenology: Advances in Time Series Analysis and Phenological Detection, Modelling, and Prediction</i>, in New Orleans."),
    ("2025", "Guest editor of the <i>Remote Sensing</i> special issue “Advances in Detecting and Understanding Land Surface Phenology”."),
    ("2025", "New paper in <i>Agricultural and Forest Meteorology</i> on how heterogeneous land surface phenology challenges comparisons among PlanetScope, HLS, and VIIRS."),
]
news_items = "\n".join(
    f'<div class="tl"><div class="yr">{d}</div><div>{t}</div></div>' for d, t in NEWS
)
page("news.html", "News · Yuxia Liu", banner("News") + section(f'<div class="timeline">\n{news_items}\n</div>'))

# ---------------------------------------------------------------- CV
cv_dl = f'<p><a class="btn primary" href="{CV_PDF}">Download full CV (PDF)</a></p>' if CV_PDF else ""
page("cv.html", "CV · Yuxia Liu", banner("CV") + section(f"""
{cv_dl}
<h2>Experience &amp; education</h2>
<div class="timeline">
  <div class="tl"><div class="yr">2026 – now</div><div><div class="what">Postdoctoral Associate</div><div class="where">School of Integrative Plant Science, Cornell University, with Dr. Daniel Katz</div></div></div>
  <div class="tl"><div class="yr">2022 – 2026</div><div><div class="what">Postdoctoral Research Associate</div><div class="where">Geospatial Sciences Center of Excellence, South Dakota State University, with Dr. Xiaoyang Zhang</div></div></div>
  <div class="tl"><div class="yr">2017 – 2022</div><div><div class="what">Ph.D., Geographic Information Systems</div><div class="where">University of Technology Sydney, Australia, with Dr. Alfredo Huete</div></div></div>
  <div class="tl"><div class="yr">2014 – 2017</div><div><div class="what">M.S., Electronic and Communication Engineering</div><div class="where">Institute of Remote Sensing and Digital Earth, Chinese Academy of Sciences, with Dr. Chaoyang Wu</div></div></div>
  <div class="tl"><div class="yr">2010 – 2014</div><div><div class="what">B.S., Geographic Information Systems</div><div class="where">Xi’an University of Science and Technology, China</div></div></div>
</div>

<div class="two" style="margin-top:48px">
  <div>
    <h3 style="margin-bottom:14px">Selected presentations</h3>
    <ul class="plain">
      <li>AGU 2026, San Francisco (oral): Detecting juniper pollen cone density using multi-scale remote sensing</li>
      <li>AGU 2026, San Francisco (poster): Assessing the accuracy of commercial pollen forecasts across the contiguous U.S.</li>
      <li>AGU 2025, New Orleans: Species-specific plant phenology from PlanetScope in arid and semiarid rangelands</li>
      <li>AGU 2025, New Orleans: Fusing HLS with PhenoCam for dryland phenology</li>
      <li>AGU 2024, Washington D.C.: Multi-scale LSP from PlanetScope, HLS, and VIIRS</li>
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
      <li>National Scholarship for Graduate Students, Ministry of Education, China (2016)</li>
    </ul>
  </div>
</div>
"""))
