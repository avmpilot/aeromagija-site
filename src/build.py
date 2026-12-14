#!/usr/bin/env python3
"""Render docs/index.html (EN) and docs/lt/index.html (LT) from src/page.html.j2 + src/strings.py."""
import os, sys, time
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined
sys.path.insert(0, str(Path(__file__).parent))
import strings as S

root_dir = Path(__file__).resolve().parent.parent
env = Environment(loader=FileSystemLoader(str(root_dir / "src")), undefined=StrictUndefined, autoescape=True, trim_blocks=True, lstrip_blocks=True)
def faq_ld(g, faq):
    g["@graph"][-1]["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
    return g
env.filters["faq_ld"] = faq_ld
env.filters["caps"] = lambda lst, times: [list(c) + [tt] for c, tt in zip(lst, times)]
tpl = env.get_template("page.html.j2")
v = time.strftime("%Y%m%d%H%M")
common = dict(mail=S.MAIL, phone=S.PHONE, phone_href=S.PHONE_HREF, fb=S.FB, code=S.CODE, v=v)
BASE = "https://aeromagija.com/"
PAGES = ["home", "history", "team", "field", "faq"]
SLUG = {"home": "", "history": "history/", "team": "team/", "field": "ad-27-field/", "faq": "faq/"}

def ld_for(t, page, url):
    org = {"@type": "Organization", "@id": BASE + "#org", "name": "Aeromagija", "brand": {"@type": "Brand", "name": "Aeromagija"},
           "url": BASE, "logo": BASE + "favicon.svg", "email": S.MAIL,
           "address": {"@type": "PostalAddress", "addressLocality": "Vilnius", "addressCountry": "LT"},
           "founder": {"@type": "Person", "name": "Alexander Murakhovsky"}, "description": t["description"],
           "knowsAbout": ["light aircraft", "hybrid aircraft", "STOL", "personal air mobility", "unmanned aerial vehicles",
                          "flight control software", "autopilot", "computer vision"], "sameAs": [S.FB]}
    g = [org]
    if page == "home":
        g += [{"@type": "Thing", "name": "Binom1", "disambiguatingDescription": "Hybrid light aircraft by Aeromagija", "description": t["faq"][0][1], "image": BASE + "assets/v2/binom-orbit-poster.webp"},
              {"@type": "Thing", "name": "AD-27", "disambiguatingDescription": "Unmanned aerial vehicle by Aeromagija", "description": t["faq"][6][1], "image": BASE + "assets/v2/p-field.webp"},
              {"@type": "SoftwareApplication", "name": "NERINGA", "applicationCategory": "Flight control software", "creator": {"@id": BASE + "#org"}, "description": t["faq"][5][1]}]
    if page == "faq":
        g.append({"@type": "FAQPage", "url": url, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]})
    return {"@context": "https://schema.org", "@graph": g}

for base_t, lt, log, scan in ((S.EN, False, S.LOG, S.SCAN),
                              (S.LT, True, [(y, S.LOG_LT.get(n, n)) for y, n in S.LOG], S.SCAN_LT)):
    for page in PAGES:
        depth = (1 if lt else 0) + (0 if page == "home" else 1)
        root = "../" * depth
        t = dict(base_t, root=root, sub_prefix="lt/" if lt else "")
        t["home_href"] = (root + ("lt/" if lt else "")) or "./"
        other = ("" if lt else "lt/") + SLUG[page]
        other_href = (root + other) or "./"
        url_en, url_lt = BASE + SLUG[page], BASE + "lt/" + SLUG[page]
        url_self = url_lt if lt else url_en
        title = t["title"] if page == "home" else dict(t["page_titles"])[page] + " — Aeromagija"
        out = ("lt/" if lt else "") + SLUG[page] + "index.html"
        p = root_dir / "docs" / out; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(tpl.render(t=t, page=page, log=log, scan=scan, cities=S.CITIES[t['lang']], page_title=title,
                                url_self=url_self, url_en=url_en, url_lt=url_lt, other_href=other_href,
                                ld=ld_for(t, page, url_self), **common), encoding="utf-8")
        print("wrote", out)
