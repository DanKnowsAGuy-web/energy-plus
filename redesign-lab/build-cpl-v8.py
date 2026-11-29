#!/usr/bin/env python3
"""Build the CPL-branded copies of the v8 pages.

Run after build-v8-facilities.py. Reads lab/redesign-v8/index.html and every
lab/redesign-v8-<slug>/index.html and writes lab/cpl-v8/index.html and
lab/cpl-v8-<slug>/index.html with: the CPL logo, Ron as the contact on every
text and booking button, Cliff framed as the Energy Plus diagnostician CPL brings
in, Watt as the Energy Plus AI CPL uses, and the team as Ron, Jonathan and Dan.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.join(HERE, "lab")
IMG = "../cpl-v8/img/"

TEAM = (
    '        <div class="v7-person"><img src="' + IMG + 'ron-hansen.jpg" alt="" loading="lazy"><div><h3>Ron Hansen</h3>'
    '<p class="v7-person__role">CEO &middot; CPL</p><p>Ron pairs a passion for empowering people with a track record of high-impact '
    'execution, turning bold ideas into thriving realities through visionary leadership, clear communication, and strategic relationship-building.</p></div></div>\n'
    '        <div class="v7-person"><img src="' + IMG + 'jonathan-grinko.jpg" alt="" loading="lazy"><div><h3>Jonathan Grinko</h3>'
    '<p class="v7-person__role">Director of Systems &amp; Business Development &middot; CPL</p><p>Jonathan builds the internal systems behind sales, '
    'operations, and client delivery, including CRM workflows, automation, and documentation. His focus is simple: repeatable processes that protect '
    'quality, improve follow-through, and make growth sustainable.</p></div></div>\n'
    '        <div class="v7-person"><img src="../../assets/img/daniel.jpeg" alt="" loading="lazy"><div><h3>Daniel Gutierrez</h3>'
    '<p class="v7-person__role">Founder, Energy Plus</p><p>19 years connecting people, capital, and opportunity across 14+ industries. '
    'Former director of FDA-registered clinical trials. Works fee-for-performance.</p></div></div>\n'
)


def must(s, old, new, count=None):
    n = s.count(old)
    assert n and (count is None or n == count), (old[:70], n)
    return s.replace(old, new)


def cplify(s, what, general):
    # own files of v8 live one folder over (the general page links them locally)
    if general:
        s = re.sub(r'(href|src)="(v2|building|v5|v6|v7|peak-story|bill|v8)\.(css|js)"', r'\1="../redesign-v8/\2.\3"', s)
        s = s.replace('src="v8-metric.js"', 'src="../redesign-v8/v8-metric.js"')
        s = s.replace('src="stakes-roof.jpg"', 'src="../redesign-v8/stakes-roof.jpg"')
        s = re.sub(r'href="\.\./redesign-v8-([a-z-]+)/"', r'href="../cpl-v8-\1/"', s)
    else:
        s = must(s, 'href="../redesign-v8/#your-number"', 'href="../cpl-v8/#your-number"')

    # title, favicon, our css and script
    s = re.sub(r"<title>(?:Energy Plus for |Energy Plus )?(.*?)</title>",
               lambda m: "<title>CPL &middot; " + (m.group(1).lstrip("· ").replace("Run better. Spend less.", "Commercial energy program")) + "</title>", s, count=1)
    s = must(s, "</head>", '<link rel="icon" href="' + IMG + 'cpl-logo-ink.png">\n<link rel="stylesheet" href="../cpl-v8/cpl.css">\n</head>', 1)
    s = re.sub(r"<body([^>]*)>", lambda m: "<body" + m.group(1) + ' data-cpl-what="' + what + '">', s, count=1)
    s = must(s, "</body>", '<script src="../cpl-v8/cpl.js" defer></script>\n</body>', 1)

    # logos
    s = re.sub(r'<a class="v2-bar__mark"[^>]*>.*?</a>',
               '<a class="v2-bar__mark" href="#top" aria-label="CPL, home" data-mark><img class="cpl-mark" src="' + IMG +
               'cpl-logo-ink.png" alt="CPL &middot; Christ Power &amp; Light" width="70" height="30"></a>', s, count=1, flags=re.S)
    s = re.sub(r'<svg class="v2-foot__mark".*?</svg>',
               '<img class="v2-foot__cpl" src="' + IMG + 'cpl-logo-ink.png" alt="CPL &middot; Christ Power &amp; Light" width="103" height="44">',
               s, count=1, flags=re.S)

    # Ron on every text button
    s = s.replace("To Dan &middot; (864) 777-0688", "To Ron &middot; (561) 410-4253")
    s = s.replace('data-phone="+18647770688"', 'data-phone="+15614104253"')
    s = s.replace("Hi Dan,", "Hi Ron,").replace('aria-label="Message to Dan"', 'aria-label="Message to Ron"')
    s = s.replace("or text Dan", "or text Ron").replace(">Text Dan<", ">Text Ron<")
    s = s.replace('aria-label="Text Dan"', 'aria-label="Text Ron"').replace('aria-label="Text the founder"', 'aria-label="Text Ron at CPL"')

    # Cliff: Energy Plus's diagnostician, brought in by CPL
    s = must(s, "Your diagnosis is led by Cliff Suljak, who ran measurement for Sandia National Laboratories for the DOE and DOD.",
             "CPL brings in Cliff Suljak from Energy Plus as its diagnostician. He ran measurement for Sandia National Laboratories for the DOE and DOD.")
    s = s.replace("<h3>Cliff Suljak</h3>\n            <p>Chief Materials Engineer</p>",
                  "<h3>Cliff Suljak</h3>\n            <p>Chief Materials Engineer, Energy Plus</p>")

    # Watt: the Energy Plus AI that CPL uses
    s = must(s, "Tap your answers. No forms to fill in. Cliff checks every number before anything is installed.",
             "Watt is the Energy Plus AI that CPL uses for first-pass diagnostics. Tap your answers, no forms. Cliff checks every number before anything is installed.")

    # team: Ron, Jonathan, Dan
    s = re.sub(r'(<div class="v7-team__grid">\n).*?(      </div>\n    </div>\n  </section>)', lambda m: m.group(1) + TEAM + m.group(2), s, count=1, flags=re.S)

    # disclosures and footer
    s = s.replace('contact Energy Plus at <a href="mailto:dan@yourenergyplus.com">dan@yourenergyplus.com</a> or <a href="tel:+18647770688">(864) 777-0688</a>',
                  'contact CPL at <a href="mailto:ron@cpl.vision">ron@cpl.vision</a> or <a href="tel:+15614104253">(561) 410-4253</a>')
    s = s.replace("&copy; 2026 Energy Plus", "&copy; 2026 CPL")
    foot = s.index('<footer')
    head, tail = s[:foot], s[foot:]
    tail = tail.replace("Energy Plus", "CPL").replace('Run better. Spend less.<span class="v2-foot__tagline-sub">Proven before it&rsquo;s installed.</span>', 'Commercial energy, diagnosed first.<span class="v2-foot__tagline-sub">Diagnostics by Energy Plus.</span>')
    s = head + tail
    s = s.replace("Play the six-minute Energy Plus film", "Play the six-minute film")
    return s


def main():
    pages = [("redesign-v8", "cpl-v8", "a commercial building", True)]
    for d in sorted(glob.glob(os.path.join(LAB, "redesign-v8-*"))):
        slug = os.path.basename(d)[len("redesign-v8-"):]
        src = open(os.path.join(d, "index.html"), encoding="utf8").read()
        m = re.search(r"What&rsquo;s different about ([^<]+)</p>", src)
        pages.append(("redesign-v8-" + slug, "cpl-v8-" + slug, m.group(1) if m else "a commercial building", False))
    for src_dir, out_dir, what, general in pages:
        s = open(os.path.join(LAB, src_dir, "index.html"), encoding="utf8").read()
        s = cplify(s, what, general)
        os.makedirs(os.path.join(LAB, out_dir), exist_ok=True)
        open(os.path.join(LAB, out_dir, "index.html"), "w", encoding="utf8").write(s)
        left = sorted(set(re.findall(r"[^>]{0,40}(?:Energy Plus|Energy\+|\bDan\b)[^<]{0,40}", s[: s.index("<footer")])))
        print(out_dir, "| still mentions:", len(left))
        for l in left:
            print("    ", l.strip()[:110])


if __name__ == "__main__":
    main()
