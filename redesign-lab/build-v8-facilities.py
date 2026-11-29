#!/usr/bin/env python3
"""Build the facility versions of redesign v8.

Reads lab/redesign-v8/index.html (the general page) and writes
lab/redesign-v8-<slug>/index.html for each facility below. Each page reuses
v8's CSS and JS, swaps in the facility's story (hero, the third bill chapter,
"what's different" section, stakes, Watt deep link) and recomputes the example
bill so every figure on the page agrees.

Run from anywhere:  python3 redesign-lab/build-v8-facilities.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.join(HERE, "lab")
SRC = os.path.join(LAB, "redesign-v8", "index.html")

RATE, RATE_NEW, FUEL, DEMAND, CUSTOMER, TAX = 0.0650, 0.0590, 0.0120, 14.00, 45.00, 0.07

FACILITIES = [
  dict(
    slug="grocery", f="grocery", noun="store", nouns="stores", what="a supermarket",
    title="Energy Plus for supermarkets",
    h1="Stop overpaying to keep your store cold.",
    sub="Refrigeration is about half a supermarket&rsquo;s electric bill. We diagnose your store, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a grocery store (or a few) and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=45000, kwh=200000, kw=340, kw_flat=290, kwh_after=176000,
    peak_p="On a hot afternoon, compressors, defrost cycles, and rooftop units all kick on at once. That one 15 minutes sets a demand charge for the whole month. Stagger them, and the charge comes down.",
    ch3_eyebrow="The refrigeration",
    ch3_h="Your cases and compressors work harder than they need to.",
    ch3_p="Refrigeration runs every hour of the year, even after close. When compressors aren&rsquo;t matched to the cases they serve, they cycle more, defrost more, and burn power without keeping product any colder.",
    ch3_temp="34&deg;", ch3_same="SAME CASE TEMPERATURE &middot; ILLUSTRATIVE",
    ch3_title="Two refrigeration units holding the same 34 degree case. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less compressor runtime",
    sig_h="Your heating and your refrigeration are fighting each other, and you&rsquo;re paying both sides.",
    sig=[
      ("Open cases chill the aisles.", "Cold air spills off open cases into the store, so the heat runs in the aisles while the refrigeration works to stay cold. You pay both systems to fight."),
      ("Your compressors don&rsquo;t know you&rsquo;re closed.", "Lights and AC may turn down overnight, but refrigeration runs every hour of the year."),
      ("A warm case is a food-cost problem too.", "When refrigeration struggles, you risk product, not just power. Running it right protects both."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your compressors years early.",
    stakes_big="24/7", stakes_line="Your refrigeration never gets a day off, so every year of wasted runtime adds up.",
    stakes_note="And a failed rack doesn&rsquo;t just cost a repair. It costs the product in the cases.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How many refrigerated cases do you run?", "I&rsquo;ll work out where your store overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with refrigeration, about half your bill, then heating and cooling.",
  ),
  dict(
    slug="cold-storage", f="cold", noun="facility", nouns="facilities", what="a cold storage facility",
    title="Energy Plus for cold storage and food distribution",
    h1="Stop overpaying to keep it frozen.",
    sub="At a frozen site, refrigeration can be around three quarters of the electric bill. We diagnose your facility, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a cold storage / distribution facility and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=75000, kwh=156000, kw=250, kw_flat=200, kwh_after=140400,
    peak_p="When your refrigeration all pulls down at once, usually on the hottest afternoon, that 15 minutes sets a demand charge for the whole month. Your frozen inventory holds cold like a battery, so refrigeration can run when power is cheap and coast through the peak.",
    ch3_eyebrow="The refrigeration",
    ch3_h="Your refrigeration runs longer than it needs to.",
    ch3_p="Every open dock door pulls warm, wet air into a space you paid to freeze. The system runs longer to pull that heat back out and defrosts more often from the moisture. How it cycles and defrosts is where the money hides.",
    ch3_temp="&minus;10&deg;", ch3_same="SAME BOX TEMPERATURE &middot; ILLUSTRATIVE",
    ch3_title="Two refrigeration units holding the same minus 10 degree box. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less refrigeration runtime",
    sig_h="Your frozen inventory can hold cold like a battery. Most facilities never use it.",
    sig=[
      ("Every open door is a leak.", "Warm, wet air rushes in at every dock door. Your refrigeration runs longer to pull it back out, and frosts up faster from the moisture."),
      ("Defrost is set once and forgotten.", "Defrost schedules are rarely revisited. Every extra cycle melts ice you already paid to make."),
      ("Almost everything here is a motor.", "Compressors, evaporator fans, and conveyors are all motors. That makes clean power a bigger lever here than almost anywhere."),
    ],
    pq_early=True,
    stakes_sub="The same waste that pads your bill is wearing out your refrigeration years early.",
    stakes_big="24/7", stakes_line="Your refrigeration never gets a day off, so every year of wasted runtime adds up.",
    stakes_note="And when refrigeration fails, the whole inventory is at risk.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "Mostly frozen, or mostly chilled?", "I&rsquo;ll work out where your facility overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with refrigeration and the motors that drive it.",
  ),
  dict(
    slug="hotels", f="hotel", noun="property", nouns="properties", what="a hotel",
    title="Energy Plus for hotels",
    h1="Stop paying full price for empty rooms.",
    sub="Heating and cooling are the biggest part of a hotel&rsquo;s electric bill, and they run whether rooms are full or not. We diagnose your property, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a hotel (or a few) and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=100000, kwh=133000, kw=280, kw_flat=220, kwh_after=114400,
    peak_p="A hot afternoon at check-in: guest rooms, kitchen, laundry, and pool equipment all running at once. That one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down.",
    ch3_eyebrow="The guest rooms",
    ch3_h="Your room units run whether anyone&rsquo;s there or not.",
    ch3_p="Hundreds of small units under the windows, each one set by whoever stayed last and checked by nobody. They age fast and run hard. Small gains per room add up across the whole property.",
    ch3_temp="72&deg;", ch3_same="SAME ROOM COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two guest room units keeping the same 72 degrees. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="Your building is paying full price for rooms nobody is in.",
    sig=[
      ("Empty rooms still get cooled.", "Your HVAC runs whether the rooms are full or not. A slow week costs almost as much to cool as a sold-out one."),
      ("The common areas never stop.", "Corridors, lobbies, kitchens, and laundry run every hour. That&rsquo;s where a single fix moves the whole bill."),
      ("Guest comfort can&rsquo;t slip.", "Guests notice a warm room before anything else. Every fix we make keeps rooms just as comfortable, and usually more even."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your room units years early.",
    stakes_big="Out of order", stakes_line="A failed unit is a room you can&rsquo;t sell, on top of the repair.",
    stakes_note="None of that shows up on a bill until the day it does.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How are your guest rooms cooled?", "I&rsquo;ll work out where your property overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with heating and cooling, the biggest part of a hotel&rsquo;s bill.",
  ),
  dict(
    slug="restaurants", f="qsr", noun="restaurant", nouns="restaurants", what="a restaurant",
    title="Energy Plus for multi-unit restaurants",
    h1="Your kitchen is fighting your AC. You&rsquo;re paying for both.",
    sub="Fryers, grills, and hoods make rooftop units work harder than in almost any other building. We diagnose one restaurant, roll the fixes out to every location, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run restaurants (multiple locations) and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=3500, kwh=12400, kw=36, kw_flat=28, kwh_after=10540, fleet=20,
    peak_p="When every burner, fryer, hood fan, and rooftop unit is at full tilt on a hot afternoon, that one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down.",
    ch3_eyebrow="The kitchen and the roof",
    ch3_h="Your rooftop units fight the kitchen all day.",
    ch3_p="The kitchen heats the building your AC is trying to cool. Units that aren&rsquo;t matched to that load cycle hard, wear out fast, and still leave the dining room warm.",
    ch3_temp="72&deg;", ch3_same="SAME DINING ROOM COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two rooftop units keeping the same 72 degree dining room. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="Whatever we find in one kitchen, you have in every location.",
    sig=[
      ("The kitchen heats the building.", "Fryers, grills, and hoods pour heat into the space your rooftop units are trying to cool."),
      ("Walk-ins run all year.", "Walk-in coolers and freezers run every hour, even after close. A struggling walk-in is an energy leak and a food-cost risk."),
      ("One diagnosis, every location.", "Your restaurants share the same equipment and the same habits. Prove the fix in one, then roll it out to all of them."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your rooftop units and walk-ins years early.",
    stakes_big="Friday night", stakes_line="is when a walk-in or a rooftop unit usually picks to fail.",
    stakes_note="And a failed walk-in costs the food inside it, not just the repair.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How long is your kitchen running each day?", "I&rsquo;ll work out where your restaurants overpay.", "Then Cliff checks every number."],
    fixes_sub="We start with heating, cooling, and your walk-ins.",
  ),
  dict(
    slug="healthcare", f="health", noun="facility", nouns="facilities", what="a senior living or healthcare facility",
    title="Energy Plus for senior living and healthcare",
    h1="You can&rsquo;t turn the building down. So we make it run better.",
    sub="Senior living and healthcare buildings run every hour, with comfort and air quality that can&rsquo;t slip. We diagnose your facility, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a senior living / healthcare facility and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=60000, kwh=100000, kw=150, kw_flat=125, kwh_after=88000,
    peak_p="Afternoon heat, kitchen, laundry, and air handlers all running at once. That one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down without touching comfort.",
    ch3_eyebrow="The air",
    ch3_h="Your air handlers move the same air with more power than they need.",
    ch3_p="Ventilation rules set a floor you can&rsquo;t cut below. So the savings come from moving the same air with less power, not from less air. Fans and motors that aren&rsquo;t matched to the building run hot and wear out early.",
    ch3_temp="72&deg;", ch3_same="SAME AIR, SAME COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two air handling units keeping the same 72 degrees. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="You can&rsquo;t turn the building down, so the savings have to come from how it runs.",
    sig=[
      ("Comfort is care.", "The HVAC can&rsquo;t take a night off. That&rsquo;s exactly why efficiency pays every hour of the year."),
      ("Ventilation sets a floor.", "You can&rsquo;t move less air. We make the fans and motors move the same air with less power."),
      ("Motors are a big share of the load.", "Fans, pumps, and motors can use about a third of the power in a healthcare building. That makes clean power a big lever."),
    ],
    pq_early=True,
    stakes_sub="The same waste that pads your bill is wearing out your equipment years early.",
    stakes_big="No night off", stakes_line="Your equipment runs every hour, so waste wears it out faster than in almost any other building.",
    stakes_note="And when comfort is care, a failed unit is an emergency, not a repair.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "Senior living, clinic, or hospital?", "I&rsquo;ll work out where your facility overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with heating, cooling, and ventilation, the systems that never get a night off.",
  ),
]


def money(x):
    return "${:,.0f}".format(x)


def cents(x):
    return "${:,.2f}".format(x)


def pct(x):
    return "{:.2f}%".format(x * 100)


def bill(fac):
    kwh, kw, kwf, kwa = fac["kwh"], fac["kw"], fac["kw_flat"], fac["kwh_after"]
    energy = round(kwh * RATE, 2)
    fuel = round(kwh * FUEL, 2)
    demand = round(kw * DEMAND, 2)
    sub0 = CUSTOMER + energy + fuel + demand
    tax0 = round(sub0 * TAX, 2)
    t0 = sub0 + tax0
    eg = energy + fuel
    other = CUSTOMER + tax0
    price = round(kwh * (RATE - RATE_NEW))
    peak = round((kw - kwf) * DEMAND)
    equip = round((kwh - kwa) * (RATE_NEW + FUEL))
    t3 = (CUSTOMER + kwa * (RATE_NEW + FUEL) + kwf * DEMAND) * (1 + TAX)
    return dict(energy=energy, fuel=fuel, demand=demand, tax0=tax0, t0=t0, eg=eg, other=other,
                price=price, peak=peak, equip=equip, t3=t3, save=t0 - t3)


def must(s, old, new, count=1):
    n = s.count(old)
    assert n == count, (old[:80], n)
    return s.replace(old, new)


def build(fac, src):
    s = src
    b = bill(fac)
    noun = fac["noun"]

    # paths: v8's own files live one folder over
    for f in ["v2.css", "building.css", "v5.css", "v6.css", "v7.css", "peak-story.css", "bill.css", "v8.css"]:
        s = must(s, 'href="%s"' % f, 'href="../redesign-v8/%s"' % f)
    for f in ["v2.js", "building.js", "v7.js", "peak-story.js", "bill.js", "v8.js"]:
        s = must(s, 'src="%s"' % f, 'src="../redesign-v8/%s"' % f)
    s = must(s, 'src="stakes-roof.jpg"', 'src="../redesign-v8/stakes-roof.jpg"')

    s = must(s, "<title>Energy Plus · Run better. Spend less.</title>", "<title>%s · Run better. Spend less.</title>" % fac["title"])

    # hero
    s = must(s, '<h1 id="hero-h" data-hero-h1>Stop overpaying for energy.</h1>', '<h1 id="hero-h" data-hero-h1>%s</h1>' % fac["h1"])
    s = must(s, "We diagnose your building, handle every fix, and you&rsquo;re cash flow positive from day one.<sup", fac["sub"].rstrip(".") + ".<sup")
    s = must(s, "Hi Dan, I run a commercial building and I'd like to see what real energy savings could look like at my property, without the sales song and dance. What does it take to qualify?", fac["sms"], count=2)

    s = must(s, "Your building overpays three ways.", "Your %s overpays three ways." % noun)

    # the bill: base bar
    w_e, w_d, w_o = b["eg"] / b["t0"], b["demand"] / b["t0"], b["other"] / b["t0"]
    s = s.replace("--w:59.32%", "--w:" + pct(w_e)).replace("--w:33.71%", "--w:" + pct(w_d)).replace("--w:6.97%", "--w:" + pct(w_o))
    s = must(s, '<span class="v8-total">$10,384</span>', '<span class="v8-total">%s</span>' % money(b["t0"]))
    s = must(s, "Energy <b>$6,160</b>", "Energy <b>%s</b>" % money(b["eg"]))
    s = must(s, "Peak <b>$3,500</b>", "Peak <b>%s</b>" % money(b["demand"]))
    s = must(s, "Other <b>$724</b>", "Other <b>%s</b>" % money(b["other"]))

    kf_price = (b["eg"] - b["price"]) / b["eg"]
    kf_peak = fac["kw_flat"] / fac["kw"]
    kf_equip = (b["eg"] - b["equip"]) / b["eg"]
    s = must(s, "--kf:0.9221\"><i class=\"v8-seg__keep\" style=\"--k:92.21%\">",
             "--kf:%.4f\"><i class=\"v8-seg__keep\" style=\"--k:%s\">" % (kf_price, pct(kf_price)))
    s = must(s, "--kf:0.6000\"><i class=\"v8-seg__keep\" style=\"--k:60.00%\">",
             "--kf:%.4f\"><i class=\"v8-seg__keep\" style=\"--k:%s\">" % (kf_peak, pct(kf_peak)))
    s = must(s, "--kf:0.7521\"><i class=\"v8-seg__keep\" style=\"--k:75.21%\">",
             "--kf:%.4f\"><i class=\"v8-seg__keep\" style=\"--k:%s\">" % (kf_equip, pct(kf_equip)))
    s = must(s, 'data-v8-count="480"', 'data-v8-count="%d"' % b["price"])
    s = must(s, 'data-v8-count="1400"', 'data-v8-count="%d"' % b["peak"])
    s = must(s, 'data-v8-count="1527"', 'data-v8-count="%d"' % b["equip"])

    # chapter 02: the peak
    s = must(s, "You&rsquo;re billed for the power you use, and again for your busiest 15 minutes, when everything runs at once. That one moment sets a demand charge for the whole month, and it can be up to half your bill. Flatten the peak, and the charge comes down.",
             "You&rsquo;re billed for the power you use, and again for your busiest 15 minutes. " + fac["peak_p"])
    s = must(s, '<figure class="ps-story" data-peak-story data-stage="0">',
             '<figure class="ps-story" data-peak-story data-stage="0" data-kw="%d" data-kw-flat="%d" data-charge="%d" data-charge-flat="%d">'
             % (fac["kw"], fac["kw_flat"], fac["kw"] * DEMAND, fac["kw_flat"] * DEMAND))
    s = must(s, '<tspan class="ps-tag-kw">250</tspan>', '<tspan class="ps-tag-kw">%d</tspan>' % fac["kw"])
    s = must(s, '<tspan class="ps-ceil-kw">250</tspan>', '<tspan class="ps-ceil-kw">%d</tspan>' % fac["kw"])
    s = must(s, "&minus;$1,400 a month</span>", "&minus;%s a month</span>" % money(b["peak"]))
    s = must(s, "Example building, $14 per kW. Illustrative.", "Example %s, $14 per kW. Illustrative." % noun)

    # chapter 03: this facility's equipment
    s = must(s, '<p class="v8-cut__eyebrow">The equipment</p>', '<p class="v8-cut__eyebrow">%s</p>' % fac["ch3_eyebrow"])
    s = must(s, "<h3>Your equipment works harder than it needs to.</h3>", "<h3>%s</h3>" % fac["ch3_h"])
    s = must(s, "<p>Most units are installed and switched on, but never matched to your building or to each other. So they run longer, cycle more, and burn power without adding comfort.</p>", "<p>%s</p>" % fac["ch3_p"])
    s = must(s, "Two rooftop units keeping the same 72 degrees. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.", fac["ch3_title"])
    s = must(s, '<text class="v8-u-temp" x="10" y="200">72&deg;</text>', '<text class="v8-u-temp" x="10" y="200">%s</text>' % fac["ch3_temp"], count=2)
    s = must(s, "SAME COMFORT &middot; ILLUSTRATIVE", fac["ch3_same"])
    s = must(s, "Energy charge, with less runtime</span>", fac["ch3_note"] + "</span>")

    # payoff
    save, t3, t0 = b["save"], b["t3"], b["t0"]
    s = must(s, "<h3>Same building. $3,645 less every month.</h3>", "<h3>Same %s. %s less every month.</h3>" % (noun, money(save)))
    s = must(s, "<b>$10,384</b>", "<b>%s</b>" % money(t0))
    s = must(s, '<i style="--w:64.90%"></i></div><b>$6,739</b>', '<i style="--w:%s"></i></div><b>%s</b>' % (pct(t3 / t0), money(t3)))
    fleet = ""
    if fac.get("fleet"):
        fleet = '<p class="v8-payoff__fleet">Across %d locations, that&rsquo;s %s a month.</p>' % (fac["fleet"], money(save * fac["fleet"]))
    s = must(s, '<p class="v8-payoff__note">35% off the bill. Taxes and fees fall with it. Example building, illustrative.',
             fleet + '<p class="v8-payoff__note">%d%% off the bill. Taxes and fees fall with it. Example %s, illustrative.' % (round(save / t0 * 100), noun))

    # the line-items sheet
    sq = "{:,}".format(fac["sqft"])
    s = must(s, "Example building &middot; 60,000 sq ft &middot; illustrative", "Example %s &middot; %s sq ft &middot; illustrative" % (noun, sq))
    s = must(s, "Example building, 60,000 sq ft. Illustrative.", "Example %s, %s sq ft. Illustrative." % (noun, sq))
    k = "{:,}".format(fac["kwh"])
    s = must(s, "80,000 kWh &times; $0.0650", "%s kWh &times; $0.0650" % k)
    s = must(s, "80,000 kWh &times; $0.0120", "%s kWh &times; $0.0120" % k)
    s = must(s, "250 kW &times; $14.00", "%d kW &times; $14.00" % fac["kw"])
    s = must(s, '<span class="v2-bill__new">$5,200.00</span>', '<span class="v2-bill__new">%s</span>' % cents(b["energy"]))
    s = must(s, '<span class="v2-bill__new">$960.00</span>', '<span class="v2-bill__new">%s</span>' % cents(b["fuel"]))
    s = must(s, '<span class="v2-bill__new">$3,500.00</span>', '<span class="v2-bill__new">%s</span>' % cents(b["demand"]))
    s = must(s, '<span class="v2-bill__new">$679.35</span>', '<span class="v2-bill__new">%s</span>' % cents(b["tax0"]))
    s = must(s, '<span class="v2-bill__new">$10,384.35</span>', '<span class="v2-bill__new">%s</span>' % cents(t0))

    # what's different about this building
    cards = "".join(
        '\n        <article class="v8-sig__card v2-reveal"><span class="v8-sig__n">%02d</span><h3>%s</h3><p>%s</p></article>' % (i + 1, h, p)
        for i, (h, p) in enumerate(fac["sig"]))
    sig = ('  <!-- FACILITY · what\'s different about this building -->\n'
           '  <section class="v2-section v8-sig" id="your-building" aria-labelledby="sig-h">\n'
           '    <div class="v2-wrap" data-reveal-group>\n'
           '      <div class="v2-secintro v2-reveal">\n'
           '        <p class="v2-eyebrow">What&rsquo;s different about %s</p>\n'
           '        <h2 id="sig-h">%s</h2>\n'
           '      </div>\n'
           '      <div class="v8-sig__grid">%s\n      </div>\n'
           '    </div>\n'
           '  </section>\n\n') % (fac["what"], fac["sig_h"], cards)
    s = must(s, "  <!-- THREE COSTS -->", sig + "  <!-- THREE COSTS -->")

    # power quality moves up for motor-heavy buildings
    if fac["pq_early"]:
        a = s.index("  <!-- v8 · POWER QUALITY")
        z = s.index("  <!-- v5 · THE VILLAIN")
        pq = s[a:z]
        s = s[:a] + s[z:]
        s = must(s, "  <!-- THREE COSTS -->", pq + "  <!-- THREE COSTS -->")

    # Watt: straight into this facility's path
    s = must(s, 'href="../../../walkthrough/">Ask Watt about your building</a>',
             'href="../../../walkthrough/?f=%s">Ask Watt about your %s</a>' % (fac["f"], noun))
    s = must(s, '<h2 id="number-h">See what your building overpays.</h2>', '<h2 id="number-h">See what your %s overpays.</h2>' % noun)
    s = must(s, "Every answer shows you something about your building.", "Every answer shows you something about your %s." % noun)
    s = must(s, '<div class="v8-watt__seat" data-watt-seat></div>',
             '<div class="v8-watt__seat" data-watt-seat data-lines="%s"></div>' % "|".join(fac["watt_lines"]))
    a = s.index('      <h3 class="v8-door__h v2-reveal">Or start with your type of building.</h3>')
    z = s.index("</div>\n", s.index('<div class="v7-door__grid v2-reveal">')) + len("</div>\n")
    s = s[:a] + '      <p class="v8-other v2-reveal">Not %s? <a href="../redesign-v8/#your-number">See every type of building</a>.</p>\n' % fac["what"] + s[z:]

    # the fixes
    s = must(s, "We start with heating and cooling, which can be half your bill.", fac["fixes_sub"])

    # stakes
    s = must(s, "The same waste that pads your bill is wearing out your equipment years early.</p>", fac["stakes_sub"] + "</p>")
    s = must(s, '<p class="v8-stakes__fig"><span>$260K to $480K</span> to replace a worn-out set of rooftop units, per property.<sup>*</sup></p>',
             '<p class="v8-stakes__fig"><span>%s</span> %s</p>' % (fac["stakes_big"], fac["stakes_line"]))
    s = must(s, '<p class="v8-stakes__note">None of that shows up on a bill until the day it all does.</p>',
             '<p class="v8-stakes__note">%s</p>' % fac["stakes_note"])

    # close
    s = must(s, "Find out what your building is overpaying.</h2>", "Find out what your %s is overpaying.</h2>" % noun)
    s = must(s, "Fifteen minutes to see if your building qualifies.", "Fifteen minutes to see if your %s qualifies." % noun)
    return s, b


def main():
    src = open(SRC, encoding="utf8").read()
    for fac in FACILITIES:
        out, b = build(fac, src)
        d = os.path.join(LAB, "redesign-v8-" + fac["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf8").write(out)
        print("%-14s bill %s -> %s  (save %s, %d%%)" % (fac["slug"], money(b["t0"]), money(b["t3"]), money(b["save"]), round(b["save"] / b["t0"] * 100)))


if __name__ == "__main__":
    main()
