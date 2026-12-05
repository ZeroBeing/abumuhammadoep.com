#!/usr/bin/env python3
"""Generates the static site into the parent folder.
Run:  python3 _build/build.py     (from the site root). Edit text below, re-run, commit.
Folders starting with _ are ignored by GitHub Pages' Jekyll, and a .nojekyll file is included anyway."""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
COUNTRIES = open(os.path.join(HERE, "countries.txt"), encoding="utf-8").read().split("\n")
PRIVACY = open(os.path.join(HERE, "privacy_body.html"), encoding="utf-8").read()

NAME = "Abu Muhammad Enterprises"
LONG = "Abu Muhammad Enterprise Co Overseas and Employment Promoters"
PHONE_DISPLAY = "+92 300 0775000"
PHONE_TEL = "+923000775000"
WA = "https://wa.me/923000775000"
EMAIL = "info@abumuhammadoep.com"
MAPS = "https://maps.app.goo.gl/q6mFRB6zNKGSXUHG6?g_st=ac"
VERIFY = "https://beoe.gov.pk/list-of-oeps?q=3855&by=licence_no"

NAV = [("home", "", "Home"), ("about", "about-us/", "About Us"), ("hire", "hire-talent/", "Hire Talent"),
       ("jobs", "find-a-job/", "Find a Job"), ("contact", "contact-us/", "Contact Us")]

MRZ = "P&lt;PAK&lt;ABU&lt;MUHAMMAD&lt;&lt;ENTERPRISES&lt;&lt;OVERSEAS&lt;EMPLOYMENT&lt;PROMOTER&lt;&lt;MTN&lt;3855&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;"

ICON_CHECK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ICON_WA = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/>'
           '<g transform="translate(6.2 6.2) scale(.5)" fill="none" stroke="#128c4a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></g></svg>')


def head(title, desc, root, noindex=False):
    t = html.escape(title)
    d = html.escape(desc)
    ld = ('{"@context":"https://schema.org","@type":"EmploymentAgency","name":"' + LONG + '",'
          '"description":"Licensed overseas employment promoter in Multan, Pakistan (BEOE licence MTN-3855).",'
          '"telephone":"' + PHONE_TEL + '","email":"' + EMAIL + '","foundingDate":"2016",'
          '"address":{"@type":"PostalAddress","streetAddress":"Al-Falah Market, Bismillah Plaza, 1st Floor, New Multan",'
          '"addressLocality":"Multan","addressRegion":"Punjab","addressCountry":"PK"}}')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta name="theme-color" content="#06241a">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{root}assets/img/team.webp">
<link rel="icon" href="{root}assets/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..800&family=Hanken+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/style.css">
<script type="application/ld+json">{ld}</script>
</head>
'''


def header(root, cur):
    links = "".join(
        f'<a href="{root}{p}"{" aria-current=\"page\"" if k == cur else ""}>{n}</a>' for k, p, n in NAV)
    apply_cur = ' aria-current="page"' if cur == "apply" else ""
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{root or './'}" aria-label="{NAME} — home"><img src="{root}assets/img/logo.png" alt="" width="93" height="72"><span>{NAME}</span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn btn-primary btn-sm" href="{root}job-application/"{apply_cur}>Apply now</a></nav>
  </div>
</header>
<main id="main">
'''


def footer(root):
    quick = "".join(f'<li><a href="{root}{p}">{n}</a></li>' for k, p, n in NAV)
    return f'''</main>
<footer class="site-footer">
  <div class="wrap cols">
    <div>
      <a class="foot-logo" href="{root or './'}"><img src="{root}assets/img/logo.png" alt="{NAME}" width="230" height="178" loading="lazy"></a>
      <p>A licensed overseas employment promoter. We connect Pakistani candidates with employment opportunities and help international employers find reliable talent.</p>
      <p>BEOE License No. MTN-3855</p>
    </div>
    <div>
      <h3>Pages</h3>
      <ul>{quick}<li><a href="{root}job-application/">Apply for a job</a></li><li><a href="{root}recruitment-request/">Request workers</a></li></ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="{WA}" rel="noopener">WhatsApp</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><address>Al-Falah Market, Bismillah Plaza,<br>1st Floor, New Multan, Multan,<br>Punjab, Pakistan<br><a href="{MAPS}" rel="noopener">View on map</a></address></li>
      </ul>
    </div>
  </div>
  <div class="wrap"><div class="legal"><span>© 2026 {NAME}. All rights reserved.</span><span><a href="{root}privacy-policy/">Privacy Policy</a></span></div></div>
</footer>
<a class="wa" href="{WA}" rel="noopener" aria-label="Chat on WhatsApp">{ICON_WA}</a>
<script src="{root}assets/js/config.js"></script>
<script src="{root}assets/js/main.js"></script>
</body>
</html>
'''


def cta_band(root, title="Ready to take the next step?", text="Whether you are looking for a job abroad or workers for your company, talk to our team.",
             a=("Find a job", "find-a-job/"), b=("Hire talent", "hire-talent/")):
    return f'''<section class="section"><div class="wrap"><div class="cta-band">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions"><a class="btn btn-primary" href="{root}{a[1]}">{a[0]}</a><a class="btn btn-ghost" href="{root}{b[1]}">{b[0]}</a></div>
</div></div></section>
'''


def page_hero(root, crumb, h1, lead, ctas=""):
    return f'''<section class="page-hero"><div class="wrap">
  <p class="crumb"><a href="{root or './'}">Home</a> / {crumb}</p>
  <h1>{h1}</h1>
  <p>{lead}</p>
  {ctas}
</div></section>
'''


def fix_links(c):
    """Point folder links at index.html so the site also works when opened straight from a folder."""
    c = re.sub(r'href="((?:\.\./)*)((?:[a-z0-9-]+/)*)(#[^"]*)?"', lambda m: f'href="{m.group(1)}{m.group(2)}index.html{m.group(3) or ""}"' if (m.group(1) or m.group(2)) else m.group(0), c)
    c = c.replace('href="./"', 'href="index.html"').replace('href=""', 'href="index.html"')
    return c


def write(path, content):
    if path != "404.html":
        content = fix_links(content)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)


def country_options(placeholder="Select a country"):
    return f'<option value="">{placeholder}</option>' + "".join(f'<option>{html.escape(c)}</option>' for c in COUNTRIES)


def field(label, name, kind="text", required=True, options=None, hint="", autocomplete="", rows=None, extra=""):
    req = " required" if required else ""
    opt = "" if required else ' <span class="opt">(optional)</span>'
    star = " *" if required else ""
    lab = f'<label for="{name}">{label}{opt}</label>'
    ac = f' autocomplete="{autocomplete}"' if autocomplete else ""
    if kind == "select":
        ctl = f'<select id="{name}" name="{name}"{req}>{options}</select>'
    elif kind == "textarea":
        ctl = f'<textarea id="{name}" name="{name}"{req}></textarea>'
    else:
        if kind == "tel":
            extra = ' inputmode="tel" maxlength="16" placeholder="+923001234567"'
        ctl = f'<input id="{name}" name="{name}" type="{kind}"{req}{ac}{extra}>'
    h = f'<p class="hint">{hint}</p>' if hint else ""
    msg = {"email": "Enter a valid email address.", "tel": "Enter a valid phone number using digits only, for example +923001234567."}.get(kind, "This field is required.")
    err = '<p class="err">' + msg + "</p>"
    return f'<div class="field">{lab}{ctl}{h}{err}</div>'


def simple_options(items, placeholder="Select an option"):
    return f'<option value="">{placeholder}</option>' + "".join(f"<option>{html.escape(i)}</option>" for i in items)


def form(title, heading, intro, body, button, key):
    return f'''<form class="form" data-form data-key="{key}" data-title="{html.escape(title)}" novalidate>
  <h2>{heading}</h2>
  <p style="color:var(--muted)">{intro}</p>
  {body}
  <div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn btn-green" type="submit" data-label="{button}">{button}</button>
  <p class="form-note">By sending this form you agree to our <a href="../privacy-policy/">Privacy Policy</a>.</p>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>
'''


# ---------------------------------------------------------------- HOME
def pak_map():
    """Schematic map of Pakistan (hand-simplified outline) with a pin on Multan and a route to the Gulf."""
    outline = [(68.15,23.75),(68.9,24.0),(69.6,24.2),(70.1,24.3),(70.6,24.4),(70.3,25.1),(70.1,25.8),(70.2,26.5),(70.3,27.3),(70.7,27.9),(71.3,28.3),(71.9,28.8),(72.5,29.0),(73.0,29.2),(73.5,29.8),(74.0,30.3),(74.4,30.6),(74.6,30.9),(74.5,31.3),(74.6,31.6),(74.8,31.9),(75.0,32.2),(74.7,32.5),(74.3,32.8),(74.1,33.4),(74.5,34.0),(74.2,34.6),(74.7,34.9),(75.4,35.2),(76.0,35.5),(76.9,35.7),(76.3,36.1),(75.6,36.8),(75.0,37.0),(74.0,36.9),(73.5,36.9),(72.7,36.8),(72.0,36.9),(71.5,36.9),(71.2,36.4),(71.4,35.9),(71.2,35.4),(71.1,34.9),(71.0,34.4),(70.8,34.1),(70.4,33.9),(70.0,33.6),(69.9,33.1),(69.6,32.6),(69.3,32.2),(69.2,31.9),(68.6,31.7),(68.2,31.7),(67.8,31.4),(67.3,31.2),(67.0,30.8),(66.6,30.3),(66.3,29.9),(65.5,29.6),(64.8,29.5),(64.1,29.4),(63.4,29.5),(62.7,29.4),(62.2,29.5),(61.7,29.8),(61.6,29.4),(61.7,28.6),(61.8,28.2),(62.4,27.6),(62.8,27.3),(63.2,27.2),(63.3,26.7),(62.8,26.3),(62.3,26.4),(61.8,26.0),(61.6,25.2),(62.3,25.2),(62.9,25.2),(63.5,25.3),(64.1,25.3),(64.7,25.2),(65.5,25.4),(66.2,25.4),(66.7,25.1),(66.9,24.8),(67.2,24.8),(67.4,24.4),(67.3,24.0),(67.7,23.9)]
    X = lambda lon: (lon-60.5)*20
    Y = lambda lat: (37.3-lat)*20
    pts = [(X(a), Y(b)) for a, b in outline]
    n = len(pts); k = 0.5 / 3   # gentle Catmull-Rom smoothing: soft curves, no sharp corners
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[(i-1) % n], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        c1 = (p1[0] + (p2[0]-p0[0])*k, p1[1] + (p2[1]-p0[1])*k)
        c2 = (p2[0] - (p3[0]-p1[0])*k, p2[1] - (p3[1]-p1[1])*k)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    d += "Z"
    X = lambda lon: round((lon-60.5)*20,1)
    Y = lambda lat: round((37.3-lat)*20,1)
    cities = [("Karachi",67.0,24.86),("Lahore",74.35,31.55),("Islamabad",73.05,33.7),("Quetta",66.99,30.2)]
    dots = "".join(f'<circle class="mc" cx="{X(a)}" cy="{Y(b)}" r="3.5"/><text class="mt" x="{X(a)+8}" y="{Y(b)+4}">{n}</text>' for n,a,b in cities)
    mx,my = X(71.5),Y(30.2)
    gx,gy = X(55.3),Y(25.2)
    return (f'<svg class="pakmap" viewBox="-150 0 520 310" role="img" aria-label="Map of Pakistan with a pin on Multan, our office, and a flight route to the Gulf">'
            f'<path class="land" d="{d}"/>{dots}'
            f'<path id="gulf" class="garc" d="M{mx},{my} Q{(mx+gx)/2},{my-95} {gx},{gy}"/>'
            f'<circle class="mc" cx="{gx}" cy="{gy}" r="4"/><text class="mt" x="{gx}" y="{gy+22}" text-anchor="middle">Gulf countries</text>'
            f'<g class="plane2"><path d="M12 0L-1 -3.2L-7 -9.5L-9.6 -8.6L-6 -2L-12 -1.2L-13.6 -4.4L-16 -4.2L-14.6 0L-16 4.2L-13.6 4.4L-12 1.2L-6 2L-9.6 8.6L-7 9.5L-1 3.2Z"/><animateMotion dur="6s" repeatCount="indefinite" rotate="auto"><mpath href="#gulf"/></animateMotion></g>'
            f'<circle class="pulse2" cx="{mx}" cy="{my}" r="9"/>'
            f'<g transform="translate({mx} {my})"><path d="M0 0C-9 -12 -13 -17 -13 -23a13 13 0 0 1 26 0C13 -17 9 -12 0 0Z" fill="#d9a93a"/><circle cy="-23" r="5" fill="#06241a"/></g>'
            f'<text class="mlabel" x="{mx+4}" y="{my+22}" text-anchor="middle">Multan</text><text class="mt" x="{mx+4}" y="{my+37}" text-anchor="middle">Our office</text></svg>')


def route_svg():
    # Real lon/lat mapped to a schematic: Gulf cities sit WEST of Multan.
    M = (517, 101)
    cities = [("Dubai", "DXB", (236, 271), (376, 70), 7.0, 0), ("Doha", "DOH", (170, 268), (343, 40), 8.0, 2.2), ("Riyadh", "RUH", (87, 288), (302, 18), 9.0, 4.4)]
    arcs = ""
    planes = ""
    dots = ""
    for i, (nm, code, (x, y), (cx, cy), dur, begin) in enumerate(cities):
        d = f"M{M[0]},{M[1]} Q{cx},{cy} {x},{y}"
        arcs += f'<path id="r{i}" class="arc" d="{d}"/>'
        planes += (f'<g class="plane"><path d="M12 0L-1 -3.2L-7 -9.5L-9.6 -8.6L-6 -2L-12 -1.2L-13.6 -4.4L-16 -4.2L-14.6 0L-16 4.2L-13.6 4.4L-12 1.2L-6 2L-9.6 8.6L-7 9.5L-1 3.2Z"/>'
                   f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" rotate="auto"><mpath href="#r{i}"/></animateMotion></g>')
        dots += (f'<circle class="city" cx="{x}" cy="{y}" r="7"/>'
                 f'<text x="{x}" y="{y+30}" text-anchor="middle">{nm}</text><text class="code" x="{x}" y="{y+46}" text-anchor="middle">{code}</text>')
    home = (f'<circle class="pulse" cx="{M[0]}" cy="{M[1]}" r="9"/><circle class="home" cx="{M[0]}" cy="{M[1]}" r="9"/>'
            f'<text x="{M[0]}" y="{M[1]-34}" text-anchor="middle" style="fill:#fff;font-size:20px;font-weight:700">Multan</text>'
            f'<text class="code" x="{M[0]}" y="{M[1]-18}" text-anchor="middle">OUR OFFICE · MUX</text>')
    return (f'<svg class="route" viewBox="0 0 600 340" role="img" aria-label="Flight routes from Multan, Pakistan to Dubai, Doha and Riyadh">'
            f'{arcs}{dots}{home}{planes}</svg>')


def build_home():
    r = ""
    s = head("Overseas Employment & Recruitment Services — " + NAME,
             "Licensed overseas employment promoter in Multan, Pakistan (BEOE licence MTN-3855). We connect skilled candidates with verified employers in Qatar, Saudi Arabia and the UAE.", r)
    s += header(r, "home")
    s += f'''<section class="hero">
  <div class="wrap">
    <div>
      <h1 class="hero-in">Work abroad, the licensed way.</h1>
      <p class="lede hero-in d1">Connecting talent with opportunity across the globe. We help job seekers find rewarding careers overseas and help companies hire the right candidates efficiently and securely.</p>
      <div class="hero-cta hero-in d2"><a class="btn btn-primary" href="find-a-job/">Find a job</a><a class="btn btn-ghost" href="hire-talent/">Hire talent</a></div>
      <a class="license hero-in d3" href="{VERIFY}" rel="noopener" target="_blank"><span class="dot">{ICON_CHECK}</span><span><small>Bureau of Emigration &amp; Overseas Employment</small><b>LICENSE MTN-3855</b></span></a>
    </div>
    <div class="route-wrap hero-in d1">{route_svg()}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div class="plate"><img src="assets/img/seal.webp" alt="" width="360" height="351" loading="lazy"></div>
    <div>
      <h2>Authorized by the Bureau of Emigration &amp; Overseas Employment</h2>
      <p>Abu Muhammad Enterprises is a fully licensed Overseas Employment Promoter, officially registered with the Bureau of Emigration &amp; Overseas Employment under <strong>License No. MTN-3855</strong>. We operate under government regulations, ensuring a transparent, legal and secure recruitment process for both job seekers and international employers.</p>
      <p>Our license reflects our commitment to authenticity, compliance and professional excellence.</p>
      <a class="btn btn-line" href="{VERIFY}" rel="noopener" target="_blank">Verify our license</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="paths">
      <div class="path seek">
        <h2>Looking for a job abroad?</h2>
        <p>Apply for overseas jobs in Qatar, Saudi Arabia and the UAE. We guide you from application to departure.</p>
        <ul><li>Security guards</li><li>Drivers</li><li>Bike riders</li><li>Construction workers</li><li>Masons</li><li>Carpenters</li><li>Electricians</li><li>Plumbers</li><li>Welders</li><li>Painters</li><li>Technicians</li><li>Hospitality staff</li><li>Cleaners</li><li>Helpers</li><li>General labour</li><li>Warehouse staff</li><li>Factory workers</li><li>Gardeners</li><li>Office staff</li><li>Healthcare</li></ul>
        <a class="btn btn-primary" href="find-a-job/">See jobs and countries</a>
      </div>
      <div class="path hire">
        <h2>Hiring skilled workers?</h2>
        <p>Share your requirements. We screen, verify and deploy candidates, and handle the paperwork.</p>
        <ul class="checks"><li>Screened</li><li>Verified</li><li>Background-checked</li><li>Trade-tested</li><li>Medically cleared</li><li>Interviews arranged</li><li>Offer letters issued</li><li>Visa handled</li><li>Travel arranged</li><li>Pre-departure briefing</li><li>Onboarding support</li></ul>
        <a class="btn btn-green" href="recruitment-request/">Send a recruitment request</a>
      </div>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="section-head"><h2>Why candidates and employers choose us</h2><p>From application to deployment, every step is handled with care.</p></div>
    <div class="rows">
      <div class="row"><h3>Verified recruitment</h3><p>We ensure all candidates are properly screened and verified to meet international standards.</p></div>
      <div class="row"><h3>End-to-end process</h3><p>From application to deployment, we manage the complete hiring process with efficiency and care.</p></div>
      <div class="row"><h3>Global opportunities</h3><p>Connecting skilled individuals with trusted employers across multiple countries.</p></div>
      <div class="row"><h3>Reliable partnerships</h3><p>Building strong relationships with companies by delivering consistent and dependable workforce solutions.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split flip">
    <div class="plate"><img src="assets/img/partners.webp" alt="Logos of Qatar, Saudi Arabia and UAE flags and partner companies G4S, Al Sraiya Security Services, ServeU, QBEC, Falcon Eye and On Moove" width="420" height="292" loading="lazy"></div>
    <div>
      <h2>Our global experience</h2>
      <p>We have connected skilled candidates with leading employers across the Middle East, with a strong presence in <strong>Qatar</strong> and expanding operations in the <strong>United Arab Emirates</strong> and <strong>Saudi Arabia</strong>. We have worked with organizations such as G4S, Falcon Eye Security Services, Al Sraiya Security Services and SERVU LLC.</p>
      <p>Our commitment to quality recruitment and reliable service has helped us build strong partnerships, and we continue to expand our international network.</p>
      <a class="btn btn-green" href="recruitment-request/">Partner with us</a>
    </div>
  </div>
</section>

<section class="section dark" style="padding-top:0">
  <div class="wrap">
    <div class="section-head" style="padding-top:clamp(56px,8vw,104px)"><h2>Our successful placements</h2><p>We take pride in placing skilled candidates in international roles across the Middle East. Our growing track record reflects our commitment to reliable recruitment and life-changing opportunities.</p></div>
    <div class="stats">
      <div class="stat"><b data-count="500" data-suffix="+">500+</b><span>Successful placements</span></div>
      <div class="stat"><b data-count="3" data-suffix="+">3+</b><span>Countries served</span></div>
      <div class="stat"><b data-count="10" data-suffix="+">10+</b><span>Trusted partner companies</span></div>
      <div class="stat"><b data-count="9" data-suffix="+">9+</b><span>Years of experience</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <img src="assets/img/skyline.webp" alt="A man looking out over a city skyline under a bright sun" width="768" height="512" loading="lazy">
    <div>
      <h2>Find opportunities abroad</h2>
      <p>Take the next step toward a brighter future with international job opportunities that match your skills. We guide you through every stage, from application to deployment, so your journey abroad is smooth and secure.</p>
      <p>Join the candidates who have trusted us to turn their career goals into reality.</p>
      <a class="btn btn-primary" href="job-application/">Apply for a job</a>
    </div>
  </div>
</section>
'''
    s += cta_band(r)
    s += footer(r)
    write("index.html", s)


# ---------------------------------------------------------------- ABOUT
def build_about():
    r = "../"
    s = head("About Us — " + NAME, "Licensed overseas employment promoter established in 2016 in Pakistan (BEOE licence MTN-3855), connecting skilled people with trusted employers in Qatar, UAE and Saudi Arabia.", r)
    s += header(r, "about")
    s += page_hero(r, "About us", "Overseas employment promoter since 2016", "Connecting skilled professionals with trusted international employers through ethical and reliable recruitment services.")
    s += f'''<section class="section">
  <div class="wrap stack">
    <div class="split"><div><h2>Who we are</h2>
      <p>Abu Muhammad Enterprises is a licensed Overseas Employment Promoter established in 2016 in Pakistan, with a clear vision: to connect skilled individuals with trusted international employers and create meaningful career opportunities abroad.</p>
      <p>We have grown from a small recruitment initiative into a trusted name in overseas employment. Our journey is built on hard work, honesty and long-term relationships with candidates and employers.</p>
      <p>Seeking a job abroad is not just about employment. It is about dreams, responsibilities and a better future. That is why we treat every application with care and every employer requirement with full dedication.</p></div>
    <div class="mapcard">{pak_map()}</div></div>
    <figure class="banner"><img src="{r}assets/img/team.webp" alt="Workers from many professions walking together: construction, office, hospitality and healthcare" width="1200" height="585"><figcaption><b>Since 2016</b><span>BEOE License MTN-3855</span></figcaption></figure>
  </div>
</section>

<section class="section alt">
  <div class="wrap rows">
    <div class="row"><h2 style="font-size:2rem">Our mission</h2><p>Our mission is to simplify and secure the overseas employment process by providing ethical, transparent and reliable recruitment services. We aim to bridge the gap between skilled workers and global employers while ensuring fairness and trust at every step.</p><p style="margin-top:1em">We believe every individual deserves the opportunity to grow, and every company deserves the right talent. Our role is to make that connection possible with professionalism and integrity.</p></div>
    <div class="row"><h2 style="font-size:2rem">Our vision</h2><p>We envision becoming a leading global recruitment partner, recognized for trust, efficiency and excellence in overseas employment services. Our goal is to keep expanding our international network and open more doors for skilled professionals seeking opportunities abroad.</p><p style="margin-top:1em">We are committed to a future where geographical boundaries do not limit talent, and where every skilled individual has access to global opportunities.</p></div>
  </div>
</section>

<section class="section dark">
  <div class="wrap split">
    <div><h2>Licensed and government approved</h2>
      <p>Abu Muhammad Enterprises is officially registered with the Bureau of Emigration &amp; Overseas Employment under <strong style="color:var(--gold)">License No. MTN-3855</strong>.</p>
      <p>This license is not just a number for us. It is a symbol of trust, responsibility and compliance with government regulations. It keeps our recruitment process legal, transparent and secure for both candidates and employers.</p>
      <a class="btn btn-primary" href="{VERIFY}" rel="noopener" target="_blank">Verify our license</a></div>
    <div class="plate"><img src="{r}assets/img/seal.webp" alt="Bureau of Emigration and Overseas Employment licence seal" width="360" height="351" loading="lazy"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
    <div><h2>Our journey since 2016</h2>
    <p>Since our establishment in 2016, we have connected numerous skilled candidates with reputable employers across Qatar, the United Arab Emirates and Saudi Arabia.</p>
    <p>Our experience includes working with respected organizations such as G4S, Falcon Eye Security Services, Al Sraiya Security Services and SERVU LLC, among others.</p>
    <p>Each placement reflects our commitment to quality recruitment, careful screening and long-term satisfaction for both employers and employees.</p></div>
    <div class="plate"><img src="{r}assets/img/partners.webp" alt="Flags of Qatar, Saudi Arabia and UAE with the logos of G4S, Al Sraiya Security Services, ServeU, QBEC, Falcon Eye and On Moove" width="420" height="292" loading="lazy"></div>
    </div>
    <div class="timeline" aria-label="From 2016 to today">
      <div class="tline"><svg class="tplane" viewBox="-17 -10 34 20" width="34" height="20" aria-hidden="true"><path d="M12 0L-1 -3.2L-7 -9.5L-9.6 -8.6L-6 -2L-12 -1.2L-13.6 -4.4L-16 -4.2L-14.6 0L-16 4.2L-13.6 4.4L-12 1.2L-6 2L-9.6 8.6L-7 9.5L-1 3.2Z"/></svg></div>
      <div class="tlabels"><div><b>2016</b><span>Established in Pakistan</span></div><div><b>Today</b><span>500+ placements in 3 countries</span></div></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head"><h2>What we stand for</h2><p>We are not just a recruitment agency. We are a bridge between ambition and opportunity.</p></div>
    <div class="rows">
      <div class="row"><h3>For job seekers</h3><p>We represent hope, guidance and a pathway to a better future.</p><ul class="plain"><li>Honest guidance on documents and the process</li><li>Verified employers and genuine job offers</li><li>Support from application to departure</li></ul></div>
      <div class="row"><h3>For employers</h3><p>We represent trust, reliability and access to skilled manpower.</p><ul class="plain"><li>Screened, verified and trade-tested workers</li><li>Visa, travel and paperwork fully handled</li><li>Follow-up support after deployment</li></ul></div>
    </div>
    <p style="text-align:center;color:#000;max-width:none;margin:32px 0 0;font-size:1.1rem">Every success story we create strengthens our belief that with the right support, people can achieve more than they imagine. Our strength lies in combining experience, transparency and commitment, from candidate selection to final placement.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Countries we serve</h2></div>
    <div class="countries">
      <div class="country"><h3>Qatar</h3><p>We connect skilled and reliable candidates with opportunities across Qatar’s infrastructure, hospitality and service sectors.</p></div>
      <div class="country"><h3>Saudi Arabia</h3><p>We provide workforce solutions for Saudi Arabia’s growing construction, technical, industrial and service sectors.</p></div>
      <div class="country"><h3>United Arab Emirates</h3><p>We connect qualified candidates with opportunities across the UAE’s construction, logistics, security, technical and administrative sectors.</p></div>
      <div class="country other"><div><h3>Other countries</h3><p>Need a different destination? We also arrange recruitment for other countries as per demand. Tell us your requirement and we will let you know what is possible.</p></div><a class="btn btn-green" href="{r}contact-us/">Ask about other countries</a></div>
    </div>
  </div>
</section>
'''
    s += cta_band(r, "Let’s build your future together", "Whether you want to start a career abroad or need qualified professionals for your organization, we support you at every step.", ("Find a job", "find-a-job/"), ("Contact us", "contact-us/"))
    s += footer(r)
    write("about-us/index.html", s)


# ---------------------------------------------------------------- HIRE TALENT
def bullets(items):
    return "<ul>" + "".join(f"<li><strong>{a}</strong>{b}</li>" for a, b in items) + "</ul>"


def build_hire():
    r = "../"
    s = head("Hire Talent — " + NAME, "Hire trained, verified and job-ready workers: security staff, drivers, construction workers, technicians, general labour and cleaners for Qatar, Saudi Arabia and the UAE.", r)
    s += header(r, "hire")
    s += page_hero(r, "Hire talent", "Hire skilled talent for your business", "We connect you with trained, verified and job-ready candidates for your workforce needs.",
                   f'<div class="hero-cta"><a class="btn btn-primary" href="{r}recruitment-request/">Send a recruitment request</a><a class="btn btn-ghost" href="{WA}" rel="noopener">Chat on WhatsApp</a></div>')
    s += '''<section class="section"><div class="wrap narrow">
  <h2>Your trusted recruitment partner</h2>
  <p>We provide reliable and efficient recruitment solutions for companies seeking skilled manpower. From sourcing candidates to final placement, we manage the entire process to ensure quality and satisfaction.</p>
</div></section>
'''
    steps = [
        ("Requirement analysis", "We understand your workforce needs and job requirements.",
         "This is where we align our recruitment strategy with your goals. We look beyond the job title to the specific project.",
         [("Consultative approach: ", "In-depth meetings to understand the technical skills, physical requirements and soft skills needed."),
          ("Market benchmarking: ", "We review current labor market trends and advise on competitive salaries and benefits."),
          ("Cultural fit: ", "We learn your company culture so candidates integrate smoothly and stay productive."),
          ("SLA establishment: ", "Clear timelines and deliverables, so you know when your workforce will be on the ground.")]),
        ("Candidate selection", "We shortlist and verify suitable candidates based on your criteria.",
         "A multi-layered vetting system filters out noise and identifies high-performing individuals.",
         [("Sourcing strategy: ", "Our database and regional networks find qualified experts, not just people looking for work."),
          ("Rigorous screening: ", "Every resume is checked for employment history, technical certifications and education."),
          ("Background and integrity checks: ", "Comprehensive background checks and reference verification with previous employers."),
          ("Pre-qualification: ", "Only the top 5–10% of applicants who meet every criterion reach your final shortlist.")]),
        ("Interview and approval", "We arrange interviews and finalize candidates as per your approval.",
         "We bridge talent and employer so the final decision is efficient and transparent.",
         [("Logistics management: ", "In-person interviews at our facilities or by video call. We handle scheduling and technical setup."),
          ("Technical evaluation: ", "Preliminary trade tests or skill assessments, such as driving tests or technical exams."),
          ("Client collaboration: ", "You keep full control, with detailed candidate profiles and our internal assessment notes."),
          ("Final documentation: ", "Once you approve a candidate, we issue offer letters and secure their commitment.")]),
        ("Deployment", "We handle documentation and ensure smooth deployment of candidates.",
         "Our administrative expertise manages the logistics of moving people from recruitment to the job site.",
         [("Regulatory compliance: ", "Government formalities including labor contracts, visa processing and medical clearances."),
          ("Pre-departure orientation: ", "A briefing on job responsibilities, local laws and your company’s expectations."),
          ("Travel and logistics: ", "Ticketing and transport, so workers arrive on schedule and ready to start."),
          ("Onboarding support: ", "We stay in touch after deployment to resolve early hurdles for employer and employee.")]),
    ]
    s += '<section class="section alt"><div class="wrap"><div class="section-head"><h2>Our hiring process</h2></div><ol class="steps">'
    for t, sub, intro, bl in steps:
        s += f'<li><div><h3>{t}</h3></div><p class="sub">{sub}</p><div><p style="color:var(--muted);margin:0 0 6px">{intro}</p>{bullets(bl)}</div></li>'
    s += '</ol></div></section>'

    jobs = [
        ("Security staff", "We provide disciplined, highly trained security personnel who prioritize safety and asset protection. We focus on physical fitness, alertness and professional conduct.",
         [("Professional guarding: ", "Static guarding, patrolling and access control for corporate and industrial sites."),
          ("Specialized roles: ", "CCTV monitoring, event security management and executive protection."),
          ("Emergency preparedness: ", "Staff trained in fire safety, basic first aid and crisis management.")]),
        ("Drivers", "Reliable drivers who understand punctuality and road safety.",
         [("Heavy and light vehicle operators: ", "Trucks, trailers, buses and commercial vans."),
          ("Delivery and bike riders: ", "Time-sensitive riders for e-commerce and courier work."),
          ("Regulatory compliance: ", "Valid licenses, clean driving records and proficiency with modern navigation tools.")]),
        ("Construction workers", "A robust workforce for large-scale infrastructure and building projects.",
         [("Skilled tradesmen: ", "Masons, carpenters, steel fixers and painters."),
          ("Site support: ", "Site preparation, material handling and structural assembly."),
          ("Safety first: ", "Every worker is briefed on international safety standards.")]),
        ("Technicians", "Professionals who maintain and repair complex systems.",
         [("MEP services: ", "Electricians, plumbers and HVAC technicians."),
          ("Maintenance experts: ", "Mechanical and industrial technicians for production lines and warehouse machinery."),
          ("Certified professionals: ", "We prioritize vocational training and proven hands-on experience.")]),
        ("General labor", "Essential support for warehousing, manufacturing and logistics.",
         [("Versatile manpower: ", "Loading and unloading, packing, sorting and inventory assistance."),
          ("High productivity: ", "Selected for stamina, work ethic and ability to follow instructions."),
          ("Scalable solutions: ", "Scale your labor force quickly for seasonal demand or project milestones.")]),
        ("Cleaning staff", "Professional cleaning and housekeeping personnel who keep your facilities hygienic and well presented.",
         [("Commercial and residential cleaners: ", "Trained on industrial cleaning equipment and safe handling of cleaning agents."),
          ("Specialized services: ", "Deep cleaning, window and facade maintenance, and sanitization for healthcare or offices."),
          ("Hospitality support: ", "Room attendants and housekeeping staff who know hospitality service standards.")]),
        ("Hospitality staff", "Courteous, well-presented staff for hotels, restaurants and venues.",
         [("Front-of-house roles: ", "Waiters, stewards, receptionists and guest service staff."),
          ("Service standards: ", "Candidates who understand hospitality etiquette and work well in busy shifts."),
          ("Event and seasonal staffing: ", "Extra hands for events, tourism seasons and peak periods.")]),
        ("Warehouse and logistics staff", "Dependable people to keep goods moving through your supply chain.",
         [("Warehouse roles: ", "Store keepers, packers, loaders, pickers and inventory assistants."),
          ("Equipment operators: ", "Forklift operators with relevant experience and safety awareness."),
          ("Shift ready: ", "Workers selected for stamina, punctuality and following instructions.")]),
        ("Factory and manufacturing workers", "Production staff for plants, workshops and processing units.",
         [("Production line workers: ", "Machine operators, assemblers, packers and quality helpers."),
          ("Skilled trades: ", "Welders, fitters and machine technicians for industrial work."),
          ("Safety awareness: ", "Candidates briefed on workplace safety and equipment handling.")]),
        ("Office and administrative staff", "Organised team members for day-to-day business operations.",
         [("Administrative roles: ", "Office assistants, receptionists, data entry operators and clerks."),
          ("Customer-facing roles: ", "Cashiers, sales staff and customer service support."),
          ("Skills checked: ", "Basic computer skills and communication verified before shortlisting.")]),
        ("Healthcare support staff", "Caring, trained support staff for clinics, hospitals and care facilities.",
         [("Patient support: ", "Healthcare assistants, ward attendants and caregivers."),
          ("Facility support: ", "Sterilisation, laundry and housekeeping staff for medical settings."),
          ("Documents verified: ", "Qualifications and certificates checked before presentation to you.")]),
        ("Kitchen and catering staff", "Staff to keep your kitchen and catering running smoothly.",
         [("Kitchen roles: ", "Cooks, kitchen helpers, dishwashers and food preparation staff."),
          ("Catering support: ", "Servers and helpers for canteens, camps and catering companies."),
          ("Hygiene focus: ", "Workers who understand food safety and cleanliness standards.")]),
        ("Gardeners and landscaping staff", "Careful, hard-working staff for gardens, farms and outdoor spaces.",
         [("Gardening roles: ", "Gardeners, landscape workers and nursery helpers."),
          ("Grounds maintenance: ", "Upkeep of lawns, plants and irrigation for compounds and resorts."),
          ("Outdoor ready: ", "Workers used to long hours outdoors and physical work.")]),
        ("Tailors and textile workers", "Skilled hands for garment, uniform and textile work.",
         [("Tailoring: ", "Tailors, stitchers and finishing staff for shops and factories."),
          ("Textile units: ", "Machine operators, cutters and packing staff."),
          ("Quality focus: ", "Candidates tested on stitching quality and speed.")]),
    ]
    s += '<section class="section"><div class="wrap"><div class="section-head"><h2>Workforce we provide</h2><p>Select a category to see the roles we recruit.</p></div><div class="work">'
    for t, d, bl in jobs:
        s += f'<details class="job"><summary>{t}</summary><div class="body"><p>{d}</p>{bullets(bl)}</div></details>'
    s += f'</div><p style="margin-top:28px"><a class="btn btn-green" href="{r}contact-us/">Contact us</a></p></div></section>'

    cts = [
        ("Qatar", "As Qatar continues toward its National Vision, we provide the manpower to sustain its growing infrastructure and service sectors.",
         [("Infrastructure support: ", "Specialized labor for urban development, transport projects and stadium maintenance."),
          ("Hospitality and service: ", "Trained hospitality and cleaning staff for tourism and events."),
          ("Compliance expertise: ", "We follow Qatari labor laws and “Kawader” requirements for full legal transparency.")]),
        ("Saudi Arabia", "With the expansion driven by Vision 2030, we help provide the human capital for the Kingdom’s transformation.",
         [("Giga-project support: ", "Large-scale construction and technical teams for major development projects."),
          ("Industrial and energy: ", "Skilled technicians and general labor for oil, gas and manufacturing."),
          ("End-to-end mobilization: ", "We handle the Saudi visa process and professional verification (SVP).")]),
        ("United Arab Emirates", "The UAE is a global hub for innovation and commerce. We provide a workforce that fits its world-class business environment.",
         [("Diverse industry reach: ", "Security, technical and administrative staff, from Dubai offices to Abu Dhabi industrial zones."),
          ("Logistics and trade: ", "A steady supply of licensed drivers and warehouse personnel."),
          ("Quality assurance: ", "Candidates who adapt to a fast-paced, multicultural work environment.")]),
    ]
    s += '<section class="section alt"><div class="wrap"><div class="section-head"><h2>Serving employers across</h2></div><div class="countries">'
    for t, d, bl in cts:
        s += f'<div class="country"><h3>{t}</h3><p>{d}</p>{bullets(bl)}</div>'
    s += f'<div class="country other"><div><h3>Other countries</h3><p>Hiring for a different country? We also arrange recruitment for other destinations as per demand. Share your requirement with us.</p></div><a class="btn btn-green" href="{r}recruitment-request/">Send a request</a></div>'
    s += '</div></div></section>'

    why = [
        ("Licensed and government approved", "Our agency is fully licensed, so every placement complies with local and international labor laws.",
         [("Legal security: ", "Working with an approved agency protects you from the risks of unauthorized recruitment."),
          ("Ethical practices: ", "Our accreditation reflects fair labor practices and transparent operations."),
          ("Smooth processing: ", "Faster handling of documentation, visas and labor contracts through official channels.")]),
        ("Experienced recruitment team", "We don’t just find people. We match talent to your business environment.",
         [("Industry expertise: ", "Years of experience across construction, security and hospitality."),
          ("Global network: ", "Sourcing offices and local partners across multiple regions."),
          ("Proactive problem solving: ", "We anticipate hiring challenges and resolve them before they affect your timeline.")]),
        ("Verified and skilled candidates", "Every candidate we present has been vetted for skills and character.",
         [("Skill assessment: ", "Practical trade tests confirm hands-on ability matches the resume."),
          ("Comprehensive vetting: ", "Background checks, past employment verification and medical fitness clearance."),
          ("Performance ready: ", "Workers ready to start, reducing your training time.")]),
        ("End-to-end hiring support", "A turnkey solution from your requirements to workers safely on site.",
         [("Administrative heavy lifting: ", "Visa processing, flight bookings and government clearances."),
          ("Logistics coordination: ", "International mobilization managed so workers arrive on time."),
          ("Post-deployment follow-up: ", "Ongoing support after the worker arrives.")]),
    ]
    s += '<section class="section dark"><div class="wrap"><div class="section-head"><h2>Why employers choose us</h2></div><div class="rows">'
    for t, d, bl in why:
        s += f'<div class="row"><h3>{t}</h3><p style="margin-bottom:12px">{d}</p>{bullets(bl).replace("<ul>", "<ul style=\"margin:0;padding-left:1.1em;color:#b4c8b9\">")}</div>'
    s += '</div></div></section>'
    s += cta_band(r, "Tell us your requirements", "Need skilled workers for your organization? Share your requirements with our recruitment team.", ("Send a recruitment request", "recruitment-request/"), ("Contact us", "contact-us/"))
    s += footer(r)
    write("hire-talent/index.html", s)


# ---------------------------------------------------------------- FIND A JOB
def build_jobs():
    r = "../"
    s = head("Find a Job — " + NAME, "Apply for trusted overseas jobs in Qatar, Saudi Arabia and the UAE: security, drivers, construction, technicians, hospitality, healthcare and more.", r)
    s += header(r, "jobs")
    s += page_hero(r, "Find a job", "Build your future with overseas opportunities", "We help skilled and hardworking candidates find trusted overseas jobs in multiple countries and industries. Apply today and begin your journey toward a better future.",
                   f'<div class="hero-cta"><a class="btn btn-primary" href="{r}job-application/">Apply now</a><a class="btn btn-ghost" href="{WA}" rel="noopener">Ask on WhatsApp</a></div>')
    s += '''<section class="section"><div class="wrap">
  <div class="section-head"><h2>Why choose us</h2></div>
  <div class="rows">
    <div class="row"><h3>Verified job opportunities</h3><p>We connect candidates with trusted international employers.</p></div>
    <div class="row"><h3>Complete application guidance</h3><p>Our team assists with documentation, interviews and application procedures.</p></div>
    <div class="row"><h3>Fast processing</h3><p>We aim to make the recruitment process smooth and efficient.</p></div>
    <div class="row"><h3>Professional support</h3><p>From application to departure, we stay connected with candidates.</p></div>
  </div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="section-head"><h2>Jobs we recruit for</h2><p>Select any role to start your application.</p></div>
  <ul class="chips"><li><a href="{r}job-application/">Security Guard</a></li><li><a href="{r}job-application/">Security Supervisor</a></li><li><a href="{r}job-application/">CCTV Operator</a></li><li><a href="{r}job-application/">Light Vehicle Driver</a></li><li><a href="{r}job-application/">Heavy Vehicle Driver</a></li><li><a href="{r}job-application/">Bus Driver</a></li><li><a href="{r}job-application/">Delivery Rider</a></li><li><a href="{r}job-application/">Forklift Operator</a></li><li><a href="{r}job-application/">Mason</a></li><li><a href="{r}job-application/">Carpenter</a></li><li><a href="{r}job-application/">Steel Fixer</a></li><li><a href="{r}job-application/">Painter</a></li><li><a href="{r}job-application/">Plasterer</a></li><li><a href="{r}job-application/">Tile Fixer</a></li><li><a href="{r}job-application/">Welder</a></li><li><a href="{r}job-application/">Electrician</a></li><li><a href="{r}job-application/">Plumber</a></li><li><a href="{r}job-application/">AC Technician</a></li><li><a href="{r}job-application/">Mechanic</a></li><li><a href="{r}job-application/">Maintenance Technician</a></li><li><a href="{r}job-application/">Pipe Fitter</a></li><li><a href="{r}job-application/">Scaffolder</a></li><li><a href="{r}job-application/">Site Helper</a></li><li><a href="{r}job-application/">General Labour</a></li><li><a href="{r}job-application/">Warehouse Worker</a></li><li><a href="{r}job-application/">Packer</a></li><li><a href="{r}job-application/">Loader</a></li><li><a href="{r}job-application/">Factory Worker</a></li><li><a href="{r}job-application/">Machine Operator</a></li><li><a href="{r}job-application/">Cleaner</a></li><li><a href="{r}job-application/">Housekeeping Staff</a></li><li><a href="{r}job-application/">Room Attendant</a></li><li><a href="{r}job-application/">Waiter</a></li><li><a href="{r}job-application/">Cook</a></li><li><a href="{r}job-application/">Kitchen Helper</a></li><li><a href="{r}job-application/">Laundry Worker</a></li><li><a href="{r}job-application/">Salesman</a></li><li><a href="{r}job-application/">Cashier</a></li><li><a href="{r}job-application/">Office Assistant</a></li><li><a href="{r}job-application/">Receptionist</a></li><li><a href="{r}job-application/">Data Entry Operator</a></li><li><a href="{r}job-application/">Store Keeper</a></li><li><a href="{r}job-application/">Gardener</a></li><li><a href="{r}job-application/">Tailor</a></li><li><a href="{r}job-application/">Healthcare Assistant</a></li><li class="more"><a href="{r}job-application/">And many others</a></li></ul>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>Countries we serve</h2></div>
  <div class="countries">
    <div class="country"><h3>Qatar</h3><p>Qatar offers career opportunities across construction, hospitality, transportation, facility management and technical services. Its growing economy and continuous development projects make it a popular destination for candidates seeking stable employment and professional growth.</p></div>
    <div class="country"><h3>Saudi Arabia</h3><p>Saudi Arabia is one of the leading destinations for overseas employment, with strong demand for skilled and unskilled workers in construction, healthcare, hospitality, transportation and engineering. The Kingdom offers competitive benefits and long-term career opportunities.</p></div>
    <div class="country"><h3>UAE</h3><p>The UAE is known for its dynamic job market and diverse workforce. From hospitality and retail to logistics, security, administration and construction, it offers a wide range of opportunities in a modern, fast-growing environment.</p></div>
    <div class="country other"><div><h3>Looking for another country?</h3><p>Don’t see your country here? We also receive applications for other countries as per demand. Send your application or contact us to check what is available.</p></div><div class="acts"><a class="btn btn-green" href="{r}job-application/">Apply now</a><a class="btn btn-line" href="{r}contact-us/">Contact us</a></div></div>
  </div>
</div></section>
'''
    s += cta_band(r, "Ready to work abroad?", "Apply today and let our experienced recruitment team help you find the right overseas opportunity.", ("Apply now", "job-application/"), ("Contact us", "contact-us/"))
    s = s.replace('{r}', r)
    s += footer(r)
    write("find-a-job/index.html", s)


# ---------------------------------------------------------------- FORMS PAGES
def build_application():
    r = "../"
    s = head("Job Application — " + NAME, "Apply for an overseas job. Fill in your details and our recruitment team will contact you about suitable opportunities.", r)
    s += header(r, "apply")
    s += page_hero(r, "Job application", "Apply for your overseas career", "Complete the form with accurate information. Our recruitment team will review your profile and contact you about suitable opportunities.")
    body = (
        '<div class="grid2">' + field("First name", "first", autocomplete="given-name") + field("Last name", "last", autocomplete="family-name") + '</div>'
        + '<div class="grid2">' + field("Email", "email", "email", autocomplete="email") + field("Phone number (WhatsApp preferred)", "phone", "tel", autocomplete="tel") + '</div>'
        + '<div class="grid2">' + field("Age", "age", "number", extra=' min="18" max="65" inputmode="numeric"') + field("Your country", "country", "select", options=country_options()) + '</div>'
        + '<div class="grid2">' + field("Country applying for", "applying", "select", options=simple_options(["Qatar", "Saudi Arabia", "UAE"]), hint="We currently place candidates in these countries only.")
        + field("Job category", "category", "select", options=simple_options(["Security Guard", "Driver", "Bike Rider", "Labor", "Technician", "Cleaner / Helper", "Construction Worker", "Other"])) + '</div>'
        + '<div class="grid2">' + field("Passport number", "passport") + field("Passport validity", "validity", "select", options=simple_options(["Less than 6 months", "6–12 months", "More than 1 year"])) + '</div>'
        + field("Additional details (experience, skills)", "details", "textarea", required=False)
    )
    s += '<section class="section"><div class="wrap narrow">' + form("Job application", "Your details", "Fields marked as required must be filled in.", body, "Submit application", "job") + '</div></section>'
    s += footer(r)
    write("job-application/index.html", s)


def build_request():
    r = "../"
    s = head("Recruitment Request — " + NAME, "Tell us your workforce requirements and we will connect you with qualified, verified candidates.", r)
    s += header(r, "hire")
    s += page_hero(r, "Recruitment request", "Tell us who you need to hire", "Share your workforce requirements and our team will work with you to identify suitable, verified candidates.")
    body = (
        field("Company name", "company", autocomplete="organization")
        + '<div class="grid2">' + field("Contact person first name", "first", autocomplete="given-name") + field("Contact person last name", "last", autocomplete="family-name") + '</div>'
        + '<div class="grid2">' + field("Email", "email", "email", autocomplete="email") + field("Phone number", "phone", "tel", autocomplete="tel") + '</div>'
        + '<div class="grid2">' + field("Country of hiring", "country", "select", options=country_options())
        + field("Job position / category", "position", "select", options=simple_options(["Security Staff", "Drivers", "General Labor", "Technicians", "Construction Workers", "Cleaning Staff", "Other"])) + '</div>'
        + '<div class="grid2">' + field("Number of employees required", "count", "select", options=simple_options(["1-10", "10-50", "50-100", "100+"]))
        + field("Hiring timeline", "timeline", "select", options=simple_options(["Urgent", "1–3 Months", "Flexible"])) + '</div>'
        + field("Job requirements (skills, experience, salary)", "requirements", "textarea")
        + field("Additional message", "message", "textarea", required=False)
    )
    s += '<section class="section"><div class="wrap narrow">' + form("Recruitment request", "Your requirements", "We will reply with candidate options and next steps.", body, "Send request", "request") + '</div></section>'
    s += footer(r)
    write("recruitment-request/index.html", s)


MAP_EMBED = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3448.205339062877!2d71.5190988!3d30.202686300000003!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x393b35d8f49191bf%3A0x9d058b233d993e70!2sABU%20MUHAMMAD%20ENTERPRISES%20LIC%23%20HRD%2F3855%2FMTN!5e0!3m2!1sen!2s!4v1796470147133!5m2!1sen!2s"   # paste the src="..." URL from Google Maps > Share > Embed a map


def map_block():
    if MAP_EMBED:
        return f'<div class="map"><iframe title="Map showing our office in New Multan" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'
    return f'<a class="map mapfall" href="{MAPS}" target="_blank" rel="noopener"><span><b>Abu Muhammad Enterprises</b>Al-Falah Market, Bismillah Plaza, New Multan<em>Open in Google Maps</em></span></a>'


def build_contact():
    r = "../"
    s = head("Contact Us — " + NAME, "Call, WhatsApp, email or visit our office in New Multan, Punjab, Pakistan.", r)
    s += header(r, "contact")
    s += page_hero(r, "Contact us", "Get in touch", "Whether you are looking for overseas employment or reliable talent for your organization, our team is here to help.")
    body = (
        '<div class="grid2">' + field("First name", "first", autocomplete="given-name") + field("Last name", "last", autocomplete="family-name") + '</div>'
        + field("Email", "email", "email", autocomplete="email") + field("Country", "country", "select", options=country_options())
        + field("Message", "message", "textarea")
    )
    s += f'''<section class="section"><div class="wrap contact-grid">
  <div>
    <ul class="contact-list">
      <li><h3>Call us</h3><p>Speak directly with our team.</p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
      <li><h3>WhatsApp</h3><p>Quick enquiries and assistance.</p><a href="{WA}" rel="noopener">{PHONE_DISPLAY}</a></li>
      <li><h3>Email us</h3><p>Send your questions or requirements.</p><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><h3>Visit our office</h3><p>Al-Falah Market, Bismillah Plaza, 1st Floor, New Multan, Multan, Punjab, Pakistan.</p><a href="{MAPS}" rel="noopener" target="_blank">Open in Google Maps</a></li>
    </ul>
    {map_block()}
  </div>
  {form("Contact message", "Send us a message", "Have a question or need more information? Our team will get back to you as soon as possible.", body, "Send message", "contact").replace('href="../privacy-policy/"', 'href="../privacy-policy/"')}
</div></section>
'''
    s += footer(r)
    write("contact-us/index.html", s)


def build_privacy():
    r = "../"
    s = head("Privacy Policy — " + NAME, "How Abu Muhammad Enterprises collects, uses and protects your personal information.", r)
    s += header(r, "")
    s += page_hero(r, "Privacy policy", "Privacy policy", "Last updated: August 20, 2026")
    contact = f'''<h2>17. Contact Us</h2>
<p>If you have any questions, concerns or requests regarding this Privacy Policy or the way we handle your information, please contact us.</p>
<p><strong>{NAME}</strong><br><strong>Phone / WhatsApp:</strong> {PHONE_DISPLAY}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br><strong>Office address:</strong> Al-Falah Market, Bismillah Plaza, 1st Floor, New Multan, Multan, Punjab, Pakistan.</p>'''
    s += f'<section class="section"><div class="wrap"><div class="prose">{PRIVACY}{contact}</div></div></section>'
    s += footer(r)
    write("privacy-policy/index.html", s)


def build_404():
    """Standalone page: all CSS inline so it looks right at any URL depth (GitHub Pages serves it for every missing address)."""
    plane = '<path d="M12 0L-1 -3.2L-7 -9.5L-9.6 -8.6L-6 -2L-12 -1.2L-13.6 -4.4L-16 -4.2L-14.6 0L-16 4.2L-13.6 4.4L-12 1.2L-6 2L-9.6 8.6L-7 9.5L-1 3.2Z"/>'
    s = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Oops, something went wrong — {NAME}</title>
<meta name="robots" content="noindex"><meta name="theme-color" content="#06241a">
<link rel="icon" href="/assets/img/favicon-32.png" data-abs>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700..800&family=Hanken+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;min-height:100vh;display:grid;place-items:center;padding:28px 20px;background:#06241a;color:#c5d8ca;font:400 1.1rem/1.65 "Hanken Grotesk","Segoe UI",system-ui,sans-serif;position:relative;overflow-x:hidden}}
body::before{{content:"";position:fixed;inset:0;background:radial-gradient(circle at 1px 1px,rgba(127,214,142,.16) 1.2px,transparent 1.6px) 0 0/26px 26px;pointer-events:none}}
main{{position:relative;width:min(640px,100%);text-align:center}}
.logo{{display:inline-block;background:#fff;border-radius:16px;padding:10px 16px;margin-bottom:26px}}
.logo img{{display:block;height:84px;width:auto}}
.sky{{width:100%;height:auto;overflow:visible;margin-bottom:-6px}}
.sky .arc{{fill:none;stroke:#7fd68e;stroke-width:2;stroke-dasharray:3 8;stroke-linecap:round}}
.sky .pl{{fill:#fff}}
.code{{font:800 clamp(5rem,22vw,9rem)/1 "Bricolage Grotesque","Segoe UI",system-ui,sans-serif;letter-spacing:-.04em;color:#d9a93a;margin:0}}
h1{{font:800 clamp(1.8rem,5vw,2.6rem)/1.15 "Bricolage Grotesque","Segoe UI",system-ui,sans-serif;color:#fff;margin:.2em 0 .5em;letter-spacing:-.02em}}
p{{margin:0 auto 1.6em;max-width:48ch}}
.acts{{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}}
.btn{{font:700 1rem/1 "Hanken Grotesk","Segoe UI",sans-serif;padding:16px 26px;border-radius:999px;border:2px solid transparent;text-decoration:none;cursor:pointer;transition:transform .15s,background .15s}}
.btn:hover{{transform:translateY(-2px)}}
.p{{background:#d9a93a;color:#06241a}}.p:hover{{background:#e6b94c}}
.g{{background:transparent;color:#fff;border-color:#fff}}.g:hover{{background:rgba(255,255,255,.1)}}
.btn:focus-visible{{outline:3px solid #d9a93a;outline-offset:3px}}
.small{{margin:28px 0 0;font-size:.92rem;color:#7fa68a}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style></head>
<body><main>
<a class="logo" href="/" data-abs aria-label="{NAME} — home"><img src="/assets/img/logo.png" alt="{NAME}" data-abs width="109" height="84"></a>
<svg class="sky" viewBox="0 0 600 110" aria-hidden="true"><path id="a" class="arc" d="M20,95 Q300,-35 580,80"/><g class="pl">{plane}<animateMotion dur="5s" repeatCount="indefinite" rotate="auto"><mpath href="#a"/></animateMotion></g></svg>
<p class="code" aria-hidden="true">404</p>
<h1>Oops! Something went wrong</h1>
<p>Don’t worry. Refresh the page, check your internet connection, or try again in a few minutes. We’ll be right with you.</p>
<div class="acts"><button class="btn p" type="button" onclick="location.reload()">Refresh page</button><a class="btn g" href="/" data-abs>Go to home page</a><a class="btn g" href="/contact-us/index.html" data-abs>Contact us</a></div>
<p class="small">Error 404 · This page could not be found</p>
</main>
<script>if(location.protocol==="file:"){{document.querySelectorAll("[data-abs]").forEach(function(e){{var k=e.hasAttribute("src")?"src":"href",v=e.getAttribute(k);e.setAttribute(k,v==="/"?"./index.html":"."+v)}})}}</script>
</body></html>
"""
    write("404.html", s)


if __name__ == "__main__":
    build_home(); build_about(); build_hire(); build_jobs(); build_application(); build_request(); build_contact(); build_privacy(); build_404()
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("Built into", OUT)
