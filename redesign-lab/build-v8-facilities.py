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
  dict(
    slug="convenience", f="cstore", noun="store", nouns="stores", what="a convenience store",
    title="Energy Plus for convenience stores and fuel",
    h1="Your coolers never close, so neither does the meter.",
    sub="Coolers and cases use more power than anything else in a convenience store, every hour of the year. We diagnose your stores, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run convenience stores (multiple locations) and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=4000, kwh=14000, kw=26, kw_flat=22, kwh_after=12180, fleet=25,
    peak_p="When the coolers, rooftop units, and canopy lights all pull at once on a hot afternoon, that one 15 minutes sets a demand charge for the whole month. Stagger them, and the charge comes down.",
    ch3_eyebrow="The coolers",
    ch3_h="Your coolers work harder than they need to.",
    ch3_p="Reach-in coolers and walk-ins run every hour of the year. When compressors aren&rsquo;t matched to the cases they serve, they cycle more and burn power without keeping anything colder.",
    ch3_temp="36&deg;", ch3_same="SAME COOLER TEMPERATURE &middot; ILLUSTRATIVE",
    ch3_title="Two refrigeration units holding the same 36 degree cooler. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less compressor runtime",
    sig_h="Your coolers never get a night off, and neither do your lights.",
    sig=[
      ("Coolers use the most power.", "They use more power than anything else in the store, and they run every hour of the year."),
      ("The lights never go off either.", "Canopy and store lighting run around the clock at many locations, right alongside the coolers."),
      ("One store, every store.", "Your stores share the same equipment. Prove the fix in one, then roll it out to all of them."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your coolers years early.",
    stakes_big="24/7", stakes_line="Your coolers never get a day off, so every year of wasted runtime adds up.",
    stakes_note="And a failed cooler costs the product inside it, not just the repair.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How many coolers and cases per store?", "I&rsquo;ll work out where your stores overpay.", "Then Cliff checks every number."],
    fixes_sub="We start with your coolers and cases, then heating and cooling.",
  ),
  dict(
    slug="manufacturing", f="ind", noun="plant", nouns="plants", what="a manufacturing plant",
    title="Energy Plus for manufacturing and industrial",
    h1="Your biggest motors set your power bill.",
    sub="Motors and compressed air use most of a plant&rsquo;s power, and one big motor start can set the month&rsquo;s demand charge. We diagnose your plant, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a manufacturing plant and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=100000, kwh=105000, kw=240, kw_flat=180, kwh_after=94500,
    peak_p="When your biggest motors start at the same time, that one 15 minutes sets a demand charge for the whole month. Soften and stagger those starts, and the charge comes down.",
    ch3_eyebrow="The motors",
    ch3_h="Your motors work harder than they need to.",
    ch3_p="Motors, pumps, and compressors that aren&rsquo;t matched to the work they do run hot, draw more than they need, and wear out early.",
    ch3_temp="100%", ch3_same="SAME OUTPUT &middot; ILLUSTRATIVE",
    ch3_title="Two motor-driven units doing the same work. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less motor runtime",
    sig_h="Your demand charge is set by the moment your biggest motors start.",
    sig=[
      ("Motors use most of the power.", "Motors, pumps, and compressed air use most of a plant&rsquo;s electricity. That&rsquo;s where nearly all the savings sit."),
      ("One start can set the month.", "A big motor starting at the wrong moment can set your busiest-15-minutes charge for the entire month."),
      ("Big motors make dirty power.", "Their speed controls send dirty power back through your wiring. It wastes electricity you pay for and wears out equipment early."),
    ],
    pq_early=True,
    stakes_sub="The same dirty power that pads your bill is wearing out your motors years early.",
    stakes_big="Downtime", stakes_line="is what a failed motor really costs, on top of the repair.",
    stakes_note="None of that shows up on a bill until the day it does.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How many shifts do you run?", "I&rsquo;ll work out where your plant overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with your motors and the power feeding them.",
  ),
  dict(
    slug="fitness", f="fit", noun="club", nouns="clubs", what="a fitness center",
    title="Energy Plus for fitness centers",
    h1="Your members make the heat. You pay to remove it.",
    sub="Fitness centers have one of the highest cooling shares of any building. We diagnose your club, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a fitness club (or a few) and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=25000, kwh=30000, kw=82, kw_flat=66, kwh_after=25500,
    peak_p="A packed afternoon on a hot day: every rooftop unit at full tilt, plus pool pumps and heaters. That one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down.",
    ch3_eyebrow="The cooling",
    ch3_h="Your rooftop units fight a full room all day.",
    ch3_p="Bodies are heat. Units that aren&rsquo;t matched to that load cycle hard, wear out fast, and still leave the floor warm.",
    ch3_temp="68&deg;", ch3_same="SAME FLOOR COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two rooftop units keeping the same 68 degree floor. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="Your members generate the heat. Your HVAC pays to remove it.",
    sig=[
      ("Bodies are heat.", "Every member on the floor adds heat your HVAC has to remove, all day long."),
      ("Pools and spas never stop.", "If you have a pool, hot tub, or sauna, its pumps and heaters are steady, always-on costs worth looking at."),
      ("Comfort keeps members.", "A hot, stuffy floor costs you renewals. Every fix we make keeps the floor just as comfortable, and usually more even."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your rooftop units years early.",
    stakes_big="Peak hours", stakes_line="are when a rooftop unit usually picks to fail, with a full floor watching.",
    stakes_note="None of that shows up on a bill until the day it does.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "Any pool, hot tub, or sauna?", "I&rsquo;ll work out where your club overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with heating and cooling, where nearly all of a club&rsquo;s savings sit.",
  ),
  dict(
    slug="data-centers", f="dc", noun="site", nouns="sites", what="a data center",
    title="Energy Plus for data centers",
    h1="You pay for every watt twice.",
    sub="Every bit of heat your servers give off, you pay again to remove. We diagnose your site, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run a data center and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=20000, kwh=166000, kw=253, kw_flat=235, kwh_after=149400,
    peak_p="Your load is high and steady, so the peak is set by cooling on the hottest afternoon. That one 15 minutes sets a demand charge for the whole month. Take load off the cooling, and the charge comes down.",
    ch3_eyebrow="The cooling",
    ch3_h="Your cooling works harder than it needs to.",
    ch3_p="After the servers themselves, cooling is your biggest cost. Cooling units that aren&rsquo;t matched to the room run longer and burn power without keeping the servers any cooler.",
    ch3_temp="72&deg;", ch3_same="SAME SERVER ROOM TEMPERATURE &middot; ILLUSTRATIVE",
    ch3_title="Two cooling units keeping the same 72 degree server room. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less cooling runtime",
    sig_h="Every bit of heat your servers give off, you pay again to remove.",
    sig=[
      ("Cooling is the second biggest cost.", "After the servers, cooling is where the money goes, every hour of the year."),
      ("Every hour counts.", "Your site never slows down, so every bit of cooling efficiency drops straight to the bottom line."),
      ("Clean power protects the equipment.", "Servers, cooling units, and backup systems all run cooler and last longer on clean power. That makes it a big lever here."),
    ],
    pq_early=True,
    stakes_sub="The same waste that pads your bill is wearing out your cooling years early.",
    stakes_big="Uptime", stakes_line="is the whole business. Cooling that runs hard all year fails sooner.",
    stakes_note="And when cooling fails, the servers go with it.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How are your server rooms cooled?", "I&rsquo;ll work out where your site overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with cooling and the power feeding it.",
  ),
  dict(
    slug="multifamily", f="mf", noun="property", nouns="properties", what="a multifamily property",
    title="Energy Plus for multifamily",
    h1="Your common areas never sleep. Neither does your meter.",
    sub="Corridors, lobbies, garages, and amenities run every hour on the building&rsquo;s own meter. We diagnose your property, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I own or manage apartment properties and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=150000, kwh=60000, kw=150, kw_flat=120, kwh_after=52200,
    peak_p="A hot afternoon with the pool, gym, garage fans, and common-area cooling all running at once. That one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down.",
    ch3_eyebrow="The common areas",
    ch3_h="Your common-area equipment runs harder than it needs to.",
    ch3_p="Corridor air, garage fans, pool pumps, and amenity HVAC run every hour on your meter. Equipment that isn&rsquo;t matched to the space burns power without adding comfort.",
    ch3_temp="72&deg;", ch3_same="SAME CORRIDOR COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two units keeping the same 72 degree corridor. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="Your common areas are a 24/7 building inside your building.",
    sig=[
      ("Your meter, your money.", "Every dollar saved on the building&rsquo;s own meter goes straight to your bottom line (NOI)."),
      ("Amenities run around the clock.", "Pools, gyms, and garages run every hour, whether anyone is using them or not."),
      ("A central plant is one big lever.", "If the building has a central plant, one fix moves the whole common bill."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your common-area equipment years early.",
    stakes_big="NOI", stakes_line="takes the hit for every dollar of waste on the house meter.",
    stakes_note="And worn-out common-area equipment is a capital bill nobody budgeted for.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "How is the building cooled?", "I&rsquo;ll work out where your property overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with the common areas, the part of the bill that&rsquo;s all yours.",
  ),
  dict(
    slug="office", f="office", noun="building", nouns="buildings", what="an office or school",
    title="Energy Plus for offices and schools",
    h1="Stop paying to cool an empty building.",
    sub="Nights and weekends are about two thirds of the week. We diagnose your building, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I run an office building (or a school) and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=60000, kwh=75000, kw=205, kw_flat=160, kwh_after=63750,
    peak_p="A hot afternoon with every floor occupied and every unit running at once. That one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down.",
    ch3_eyebrow="The air",
    ch3_h="Your fans move air when nobody&rsquo;s breathing it.",
    ch3_p="Ventilation is often the biggest HVAC line in an office. Fans and units that aren&rsquo;t matched to the building, or to its schedule, run longer and burn power without adding comfort.",
    ch3_temp="72&deg;", ch3_same="SAME COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two units keeping the same 72 degrees. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="Your building is working hardest when no one&rsquo;s in it.",
    sig=[
      ("Two thirds of the week, nobody&rsquo;s there.", "Nights and weekends are about two thirds of the week. If the AC and heat run then, you pay full price for an empty building."),
      ("Ventilation is the big line.", "Fans moving air when nobody&rsquo;s breathing it cost real money."),
      ("Schools run hardest when they&rsquo;re closed.", "On a campus, summer cooling and weekend hours are where the waste hides."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your equipment years early.",
    stakes_big="$260K to $480K", stakes_line="to replace a worn-out set of rooftop units, per property.<sup>*</sup>",
    stakes_note="None of that shows up on a bill until the day it all does.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "Office, school, or something else?", "I&rsquo;ll work out where your building overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with heating, cooling, and ventilation, which can be half your bill.",
  ),
  dict(
    slug="retail-centers", f="retail", noun="center", nouns="centers", what="a retail center",
    title="Energy Plus for retail centers",
    h1="Your house meter is leaking NOI.",
    sub="Every dollar on the house meter you can&rsquo;t bill back comes out of your bottom line. We diagnose your center, handle every fix, and you&rsquo;re cash flow positive from day one.",
    sms="Hi Dan, I own or manage retail centers and I'd like to see what real energy savings could look like, without the sales song and dance. What does it take to qualify?",
    sqft=60000, kwh=50000, kw=170, kw_flat=135, kwh_after=43000,
    peak_p="A hot afternoon with every rooftop unit on the house meter running at once. That one 15 minutes sets a demand charge for the whole month. Stagger the big loads, and the charge comes down.",
    ch3_eyebrow="The common areas",
    ch3_h="Your rooftop units run on your schedule, not your tenants&rsquo;.",
    ch3_p="Common-area and vacant-suite units still heat and cool, and lighting runs whether anyone is shopping or not. Equipment that isn&rsquo;t matched to the space burns power without adding comfort.",
    ch3_temp="72&deg;", ch3_same="SAME COMFORT &middot; ILLUSTRATIVE",
    ch3_title="Two rooftop units keeping the same 72 degrees. The unmatched one cycles on and off and runs far longer; the matched one runs steadily and less.",
    ch3_note="Energy charge, with less runtime",
    sig_h="Vacant suites and parking lots still send you a bill. That&rsquo;s NOI leaking out.",
    sig=[
      ("The house meter is all yours.", "Parking lots, corridors, and common areas still send you a bill, and you can&rsquo;t pass it on."),
      ("Vacant suites still pull power.", "Empty spaces still pull HVAC and lighting, and the cost lands on you, not a tenant."),
      ("Savings are pure profit.", "Every dollar saved on the building&rsquo;s own meter goes straight to your bottom line (NOI)."),
    ],
    pq_early=False,
    stakes_sub="The same waste that pads your bill is wearing out your rooftop units years early.",
    stakes_big="$260K to $480K", stakes_line="to replace a worn-out set of rooftop units, per property.<sup>*</sup>",
    stakes_note="None of that shows up on a bill until the day it all does.",
    watt_lines=["Hi, I&rsquo;m Watt, your Energy+ AI.", "Who pays for tenant energy?", "I&rsquo;ll work out where your center overpays.", "Then Cliff checks every number."],
    fixes_sub="We start with the house meter: rooftop units, lighting, and common areas.",
  ),
]


# ---------------------------------------------------------------------------
# What a dollar saved is worth to each building type (slider under the hero),
# and the big piece of equipment that costs the most to replace.
# Every figure has its source next to it on the page.
# ---------------------------------------------------------------------------
METRICS = {
  "grocery": dict(
    eyebrow="What a dollar saved is worth to a supermarket",
    h="Every $1 you save on energy is worth about <b>$48 in sales</b>.",
    why="Grocers keep about 2 cents of every sales dollar. A dollar off the power bill drops straight to profit. Earning that same dollar at the register takes about $48 in new sales.",
    mode="margin", k=0.021, smin=500, smax=20000, step=100, sdef=3900,
    label="Monthly energy savings", outlabel="in new sales a year, to earn the same profit",
    sub="That&rsquo;s <b data-metric-out2></b> a year, straight to the bottom line.",
    src="Source: FMI, average net profit for food retailers, 2.1% in 2025.", src_url="https://www.fmi.org/our-research/supermarket-facts",
    rep_big="$235K to $265K", rep_line="for one supermarket refrigeration rack replacement, in two recent projects.",
    rep_src="Source: Hill Phoenix supermarket case studies.", rep_url="https://www.hillphoenix.com/case-studies-boost-roi-refrigeration-upgrades/",
    cost_line="Refrigeration racks that wear out early cost $235K to $265K to replace.",
  ),
  "cold-storage": dict(
    eyebrow="What a dollar saved is worth in food distribution",
    h="Every $1 you save on energy is worth about <b>$50 in sales</b>.",
    why="Food distribution runs on about 2 cents of profit per sales dollar. A dollar off the power bill drops straight to profit. Earning it on volume takes about $50 in new business.",
    mode="margin", k=0.02, smin=500, smax=20000, step=100, sdef=2900,
    label="Monthly energy savings", outlabel="in new business a year, to earn the same profit",
    sub="That&rsquo;s <b data-metric-out2></b> a year, straight to the bottom line.",
    src="Source: Sysco and US Foods, net profit margins about 1.9% to 2.2% (2025).", src_url="https://ycharts.com/companies/USFD/profit_margin",
    rep_big="$235K+", rep_line="to replace a single refrigeration rack at supermarket scale. Cold storage systems are usually bigger.",
    rep_src="Source: Hill Phoenix supermarket case studies.", rep_url="https://www.hillphoenix.com/case-studies-boost-roi-refrigeration-upgrades/",
    cost_line="Refrigeration systems that wear out early cost hundreds of thousands to replace.",
  ),
  "hotels": dict(
    eyebrow="What a dollar saved is worth to a hotel",
    h="Every <b>$56</b> you save is the profit from <b>one more room-night</b>.",
    why="The average U.S. room sells for about $161 a night, and hotels keep about 35% of revenue as gross operating profit. That&rsquo;s about $56 of profit per room-night. Energy savings are profit on day one.",
    mode="per", k=55.87, smin=500, smax=20000, step=100, sdef=3200,
    label="Monthly energy savings", outlabel="room-nights you&rsquo;d have to sell each year to earn the same profit",
    sub="That&rsquo;s <b data-metric-out2></b> a year, with no extra guests to clean up after.",
    src="Sources: CoStar, 2025 U.S. ADR $160.54; CBRE, 2025 GOP margin 34.8%.", src_url="https://lodgingmagazine.com/?p=124116",
    rep_big="$900 to $1,800", rep_line="per room to replace a guest room unit, installed. That&rsquo;s $135K to $270K for 150 rooms.",
    rep_src="Source: PTAC replacement cost guide.", rep_url="https://www.pickcomfort.com/ptac-unit-cost-price-ranges-installation-savings/",
    cost_line="Guest room units that wear out early cost $900 to $1,800 each to replace.",
  ),
  "restaurants": dict(
    eyebrow="What a dollar saved is worth to a restaurant",
    h="Every $1 you save on energy is worth about <b>$25 in sales</b>.",
    why="The median quick-service restaurant keeps about 4 cents of every sales dollar before taxes. A dollar off the power bill is a dollar of profit. Earning it at the counter takes about $25 in sales.",
    mode="margin", k=0.04, smin=500, smax=30000, step=100, sdef=6800,
    label="Monthly savings across your locations", outlabel="in new sales a year, to earn the same profit",
    sub="That&rsquo;s <b data-metric-out2></b> a year, straight to the bottom line.",
    src="Source: National Restaurant Association, 2025 Restaurant Operations Data Abstract (median limited-service pre-tax margin 4.0%).", src_url="https://bloomintelligence.com/blog/restaurant-profit-margins/",
    rep_big="$9K to $22K", rep_line="to replace one 5-ton rooftop unit, installed. Most restaurants have more than one, plus walk-ins.",
    rep_src="Source: rooftop unit installed cost guide, 2026.", rep_url="https://latestcost.com/5-ton-rtu-cost-equipment-installation/",
    cost_line="Rooftop units that wear out early cost $9K to $22K each to replace.",
  ),
  "convenience": dict(
    eyebrow="What a dollar saved is worth to a convenience store",
    h="Every $1 you save on energy equals the profit from <b>100 in-store baskets</b>.",
    why="NACS found the typical in-store basket made about 1 cent of profit after all expenses. A dollar off the power bill is worth a hundred customers.",
    mode="per", k=0.01, smin=250, smax=20000, step=50, sdef=7200,
    label="Monthly savings across your stores", outlabel="in-store baskets a year to earn the same profit",
    sub="That&rsquo;s <b data-metric-out2></b> a year, straight to the bottom line.",
    src="Source: NACS, profit per in-store basket about 1 cent (2024 data).", src_url="https://nacsmagazine.com/issues/june-2026/nacs-state-of-the-industry-summit-2026-takeaways",
    rep_big="$12K to $25K", rep_line="to put in a new walk-in cooler, installed.",
    rep_src="Source: walk-in cooler installed cost guide, 2026.", rep_url="https://www.thepricer.org/cost-to-install-a-walk-in-cooler/",
    cost_line="Walk-in coolers that wear out early cost $12K to $25K to replace.",
  ),
  "healthcare": dict(
    eyebrow="What a dollar saved is worth in healthcare",
    h="Every $1 you save on energy is worth about <b>$56 in revenue</b>.",
    why="The median U.S. hospital ran about a 1.8% operating margin in August 2026. A dollar off the power bill goes straight to care. Earning it from patients takes about $56 in revenue.",
    mode="margin", k=0.018, smin=500, smax=20000, step=100, sdef=1900,
    label="Monthly energy savings", outlabel="in revenue a year, to earn the same margin",
    sub="That&rsquo;s <b data-metric-out2></b> a year back into care.",
    src="Source: Kaufman Hall National Hospital Flash Report via Becker&rsquo;s, median operating margin 1.8% (Aug 2026).", src_url="https://www.beckershospitalreview.com/finance/why-43-of-hospitals-are-losing-money/",
    rep_big="$250K to $650K", rep_line="to replace one 200-ton chiller, installed.",
    rep_src="Source: chiller installed cost guide, 2026.", rep_url="https://latestcost.com/200-ton-chiller-cost-equipment-installation-prices/",
    cost_line="Chillers and air handlers that wear out early cost hundreds of thousands to replace.",
  ),
  "manufacturing": dict(
    eyebrow="What a dollar saved is worth to a manufacturer",
    h="Every $1 you save on energy is worth about <b>$8.50 in sales</b>.",
    why="U.S. manufacturers kept about 12 cents of every sales dollar after taxes at the end of 2025. A dollar off the power bill is a dollar of profit. Earning it on the line takes about $8.50 in sales.",
    mode="margin", k=0.118, smin=500, smax=30000, step=100, sdef=2400,
    label="Monthly energy savings", outlabel="in new sales a year, to earn the same profit",
    sub="That&rsquo;s <b data-metric-out2></b> a year, straight to the bottom line.",
    src="Source: U.S. Census Bureau Quarterly Financial Report, Q4 2025 ($247.3B after-tax profit on $2,088.9B sales).", src_url="https://www.census.gov/econ/qfr/",
    rep_big="$30K to $50K", rep_line="to buy a new 100-hp air compressor. Running one around the clock can cost about $73K a year in power.",
    rep_src="Source: Compressed Air Challenge fact sheet, 2026.", rep_url="https://www.compressedairchallenge.org/data/sites/1/media/library/factsheets2026/fact-sheet-9-compressed-air-system-economics_updated2026.pdf",
    cost_line="Motors and compressors that wear out early cost tens of thousands each to replace.",
  ),
  "fitness": dict(
    eyebrow="What a dollar saved is worth to a club",
    h="Every <b>$69</b> you save a month is worth <b>one more member</b>.",
    why="The average U.S. gym membership is about $69 a month. Energy savings are dues you keep without selling a single new membership.",
    mode="members", k=69, smin=100, smax=5000, step=50, sdef=800,
    label="Monthly energy savings", outlabel="members&rsquo; worth of dues, every month",
    sub="That&rsquo;s <b data-metric-out2></b> a year, with no new sign-ups needed.",
    src="Source: Health &amp; Fitness Association, average monthly dues $69 (2024).", src_url="https://walnutinvest.com/stats/gym-membership-cost-statistics",
    rep_big="$25K to $55K", rep_line="to replace one 20-ton rooftop unit, installed.",
    rep_src="Source: rooftop unit installed cost guide, 2026.", rep_url="https://latestcost.com/20-ton-rooftop-unit-cost-installation-prices/",
    cost_line="Rooftop units that wear out early cost $25K to $55K each to replace.",
  ),
  "data-centers": dict(
    eyebrow="What a watt costs a data center",
    h="Every 1 kW of servers costs you <b>0.54 kW more</b> to support.",
    why="The average data center runs at a PUE of 1.54, and that number has barely moved in six years. Everything above 1.0 is cooling, fans, and losses: power you pay for that never reaches a server.",
    mode="pue", k=1.54, rate=0.10, smin=100, smax=3000, step=50, sdef=500,
    label="Your IT load", outlabel="a year in overhead power, at 10 cents per kWh",
    sub="Every 0.1 you cut from your PUE saves <b data-metric-out2></b> a year.",
    src="Source: Uptime Institute Global Data Center Survey 2025, average PUE 1.54.", src_url="https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025",
    rep_big="$35K to $150K", rep_line="to replace a midsize precision cooling system, installed.",
    rep_src="Source: precision cooling installed cost guide, 2026.", rep_url="https://latestcost.com/precision-air-conditioner-price-server-rooms-data-centers/",
    cost_line="Cooling units that wear out early cost $35K to $150K to replace.",
  ),
  "multifamily": dict(
    eyebrow="What a dollar saved is worth to an owner",
    h="Every $1 of NOI you add is worth about <b>$18 in property value</b>.",
    why="Garden apartments traded around a 5.5% cap rate in 2026. Cut a dollar from the house meter and the property is worth about $18 more.",
    mode="cap", k=0.0551, smin=250, smax=15000, step=50, sdef=1400,
    label="Monthly energy savings", outlabel="added to what the property is worth",
    sub="That&rsquo;s <b data-metric-out2></b> a year in added NOI.",
    src="Source: Commercial Observer, 2026 CMBS cap rates (garden multifamily 5.51%).", src_url="https://commercialobserver.com/?p=571508",
    rep_big="$150K to $500K", rep_line="to replace a 100-ton central chiller, installed.",
    rep_src="Source: chiller installed cost guide, 2026.", rep_url="https://latestcost.com/100-ton-chiller-cost-equipment-installation-prices/",
    cost_line="Central plants and common-area units that wear out early cost hundreds of thousands to replace.",
  ),
  "office": dict(
    eyebrow="What a dollar saved is worth to an owner",
    h="Every $1 of NOI you add is worth about <b>$13 in building value</b>.",
    why="Office buildings averaged about a 7.9% cap rate in mid-2026. Cut a dollar from the energy bill and the building is worth about $13 more. For a school, that dollar goes back to the classroom.",
    mode="cap", k=0.079, smin=250, smax=15000, step=50, sdef=2000,
    label="Monthly energy savings", outlabel="added to what the building is worth",
    sub="That&rsquo;s <b data-metric-out2></b> a year in added NOI.",
    src="Source: Apartment Loan Store, Q2 2026 Cap Rate Outlook (office 7.9%).", src_url="https://apartmentloanstore.com/index.php/node/12718",
    rep_big="$25K to $55K", rep_line="to replace one 20-ton rooftop unit, installed. Most buildings have several.",
    rep_src="Source: rooftop unit installed cost guide, 2026.", rep_url="https://latestcost.com/20-ton-rooftop-unit-cost-installation-prices/",
    cost_line="Rooftop units that wear out early cost $25K to $55K each to replace.",
  ),
  "retail-centers": dict(
    eyebrow="What a dollar saved is worth to an owner",
    h="Every $1 of NOI you add is worth about <b>$15 in property value</b>.",
    why="Anchored retail centers traded around a 6.5% cap rate in 2026. Cut a dollar from the house meter and the center is worth about $15 more.",
    mode="cap", k=0.0648, smin=250, smax=15000, step=50, sdef=1400,
    label="Monthly energy savings", outlabel="added to what the center is worth",
    sub="That&rsquo;s <b data-metric-out2></b> a year in added NOI.",
    src="Source: Commercial Observer, 2026 CMBS cap rates (anchored retail 6.48%).", src_url="https://commercialobserver.com/?p=571508",
    rep_big="$25K to $55K", rep_line="to replace one 20-ton rooftop unit, installed. A center can have dozens.",
    rep_src="Source: rooftop unit installed cost guide, 2026.", rep_url="https://latestcost.com/20-ton-rooftop-unit-cost-installation-prices/",
    cost_line="Rooftop units that wear out early cost $25K to $55K each to replace.",
  ),
}


def metric_section(m):
    rate = ' data-rate="%s"' % m["rate"] if "rate" in m else ""
    return (
        '  <!-- FACILITY · what a dollar saved is worth -->\n'
        '  <section class="v8-metric" aria-labelledby="metric-h">\n'
        '    <div class="v2-wrap">\n'
        '      <div class="v8-metric__grid">\n'
        '        <div>\n'
        '          <p class="v2-eyebrow">%(eyebrow)s</p>\n'
        '          <h2 id="metric-h" class="v8-metric__h">%(h)s</h2>\n'
        '          <p class="v8-metric__why">%(why)s</p>\n'
        '        </div>\n'
        '        <div class="v8-metric__card" data-metric data-mode="%(mode)s" data-k="%(k)s"%(rate)s>\n'
        '          <label class="v8-metric__label" for="metric-range"><span>%(label)s</span><b data-metric-in></b></label>\n'
        '          <input id="metric-range" type="range" min="%(smin)s" max="%(smax)s" step="%(step)s" value="%(sdef)s">\n'
        '          <div class="v8-metric__out" data-metric-out aria-live="polite"></div>\n'
        '          <p class="v8-metric__outlabel">%(outlabel)s</p>\n'
        '          <p class="v8-metric__sub">%(sub)s</p>\n'
        '          <p class="v8-src"><a href="%(src_url)s" target="_blank" rel="noopener">%(src)s</a></p>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n\n'
    ) % dict(m, rate=rate)


# ---------------------------------------------------------------------------
# Three sliders per page: monthly bill (Watt's bill bands), share saved
# (Watt's typical low to high for the type), and the type's money measure
# (a sourced low-to-high span). Headline ratio follows the third slider.
# ---------------------------------------------------------------------------
M3 = {
  "grocery": dict(kind="margin", bills=(5000, 200000), sav=(15, 35), k=(1.0, 5.5, 2.1, 0.1),
    h="Every $1 you save on energy is worth about <b><span data-o=\"ratio\"></span> in sales</b>.",
    why="Grocers keep about 2 cents of every sales dollar, and the best-run chains about 5. A dollar off the power bill drops straight to profit. Move the sliders to match your stores.",
    k_label="Your net profit margin", big_label="in new sales a year, to earn the same profit",
    k_src="Margin span: FMI average 2.1% (2025); Kroger about 2.5%; Sprouts about 5.4%.", k_url="https://www.fmi.org/our-research/supermarket-facts"),
  "cold-storage": dict(kind="margin", bills=(3000, 160000), sav=(16, 37), k=(0.5, 3.0, 2.0, 0.1),
    h="Every $1 you save on energy is worth about <b><span data-o=\"ratio\"></span> in sales</b>.",
    why="Food distribution runs on thin margins, from well under 1% to about 2%. A dollar off the power bill drops straight to profit. Move the sliders to match your operation.",
    k_label="Your net profit margin", big_label="in new business a year, to earn the same profit",
    k_src="Margin span: United Natural Foods 0.25%, Performance Food Group 0.38%, US Foods 1.88%, Sysco about 2.2% (2025).", k_url="https://ycharts.com/companies/USFD/profit_margin"),
  "hotels": dict(kind="rooms", adr=160.54, bills=(3000, 200000), sav=(17, 34), k=(30, 45, 35, 1),
    h="Every <b><span data-o=\"ratio\"></span></b> you save is the profit from <b>one more room-night</b>.",
    why="The average U.S. room sells for about $161 a night. Hotels keep roughly 35% to 45% of revenue as gross operating profit, depending on the year and the hotel. Energy savings are that profit, with no extra guests.",
    k_label="Your GOP margin", big_label="room-nights a year you&rsquo;d have to sell to earn the same profit",
    k_src="ADR: CoStar, 2025 U.S. $160.54. GOP span: CBRE 34.8% (2025); HotelData.com 44.9% (H1 2026).", k_url="https://lodgingmagazine.com/?p=124116"),
  "restaurants": dict(kind="margin", bills=(1000, 45000), sav=(22, 43), k=(3, 24, 4, 0.5),
    h="Every $1 you save on energy is worth about <b><span data-o=\"ratio\"></span> in sales</b>.",
    why="A typical restaurant keeps 3 to 5 cents of each sales dollar after everything. At the four-wall (restaurant) level, the strongest chains run above 20%. Set the margin you manage to, and the bill for your locations.",
    k_label="Your margin (net to four-wall)", big_label="in new sales a year, to earn the same profit",
    k_src="Margin span: National Restaurant Association, typical pre-tax 3% to 5%; Chipotle restaurant-level margin 23.4% (Q4 2025).", k_url="https://www.restaurant.org/research-and-media/research/restaurant-economic-insights/analysis-commentary/elevated-costs-continue-to-pressure-restaurant-profitability/"),
  "convenience": dict(kind="margin", bills=(800, 35000), sav=(17, 38), k=(1, 5, 3, 0.1),
    h="Every $1 you save on energy is worth about <b><span data-o=\"ratio\"></span> in sales</b>.",
    why="NACS found the typical in-store basket made about 1 cent of profit after expenses. Across fuel and inside sales, stores keep a few cents per dollar. A dollar off the power bill is worth a lot of customers.",
    k_label="Your pretax margin on total sales", big_label="in new sales a year, to earn the same profit",
    k_src="NACS: about 1 cent profit per in-store basket (2024); store benchmarks show pretax profit around 3% to 4.5% of total sales.", k_url="https://nacsmagazine.com/issues/june-2026/nacs-state-of-the-industry-summit-2026-takeaways"),
  "healthcare": dict(kind="margin", bills=(4000, 300000), sav=(16, 32), k=(1, 8, 1.8, 0.1),
    h="Every $1 you save on energy is worth about <b><span data-o=\"ratio\"></span> in revenue</b>.",
    why="The median U.S. hospital ran about a 1.8% operating margin in August 2026, or about 7% before system overhead is charged back. A dollar off the power bill goes straight to care.",
    k_label="Your operating margin", big_label="in revenue a year, to earn the same margin",
    k_src="Margin span: Kaufman Hall via Becker&rsquo;s, Aug 2026 median 1.8% with allocations, 7.3% without.", k_url="https://www.beckershospitalreview.com/finance/why-43-of-hospitals-are-losing-money/"),
  "manufacturing": dict(kind="margin", bills=(3000, 220000), sav=(14, 23), k=(3, 15, 8, 0.5),
    h="Every $1 you save on energy is worth about <b><span data-o=\"ratio\"></span> in sales</b>.",
    why="U.S. manufacturers as a whole kept about 12 cents per sales dollar after taxes at the end of 2025, pulled up by the largest companies. Many plants run well below that. Set the margin your plant runs at.",
    k_label="Your net profit margin", big_label="in new sales a year, to earn the same profit",
    k_src="All-manufacturing average: U.S. Census Bureau Quarterly Financial Report, Q4 2025 (about 11.8%). Span shown is a working range.", k_url="https://www.census.gov/econ/qfr/"),
  "fitness": dict(kind="dues", bills=(1500, 90000), sav=(24, 44), k=(20, 180, 69, 1),
    h="Every <b><span data-o=\"ratio\"></span></b> you save a month is worth <b>one more member</b>.",
    why="Dues run from about $20 a month at budget gyms to $180 or more at boutique studios. The average is about $69. Energy savings are dues you keep without selling a single membership.",
    k_label="Your average monthly dues", big_label="members&rsquo; worth of dues, every month",
    k_src="Dues: Health &amp; Fitness Association average $69 (2024); Planet Fitness average dues paid $19.51 (2025).", k_url="https://walnutinvest.com/stats/gym-membership-cost-statistics"),
  "data-centers": dict(kind="pue", bills=(5000, 400000), sav=(15, 31), k=(1.20, 2.00, 1.54, 0.01),
    h="Every 1 kW of servers costs you <b><span data-o=\"ratio\"></span> more</b> to support.",
    why="The average data center runs at a PUE of 1.54, and that number has barely moved in six years. Newer sites do better, older ones worse. Everything above 1.0 is power that never reaches a server.",
    k_label="Your PUE", big_label="of your yearly bill goes to cooling, fans, and losses",
    k_src="PUE: Uptime Institute Global Data Center Survey 2025, average 1.54; sites built in the last five years average 1.48.", k_url="https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025"),
  "multifamily": dict(kind="cap", bills=(2000, 120000), sav=(20, 37), k=(4.5, 6.5, 5.5, 0.05),
    h="Every $1 of NOI you add is worth about <b><span data-o=\"ratio\"></span> in property value</b>.",
    why="Apartment cap rates mostly run from about 4.5% in the strongest markets to 6.5% for older assets. Cut a dollar from the house meter and the property is worth that many dollars more.",
    k_label="Your cap rate", big_label="added to what the property is worth",
    k_src="Cap rates: Commercial Observer, 2026 CMBS garden multifamily 5.51%; CBRE H1 2026 NYC stabilized 5% to 5.5%.", k_url="https://commercialobserver.com/?p=571508"),
  "office": dict(kind="cap", bills=(2000, 150000), sav=(23, 41), k=(6, 12.5, 7.9, 0.1),
    h="Every $1 of NOI you add is worth about <b><span data-o=\"ratio\"></span> in building value</b>.",
    why="Office cap rates run from about 6% for top downtown buildings to 12.5% for suburban buildings in soft markets. For a school, every dollar saved goes back to the classroom instead.",
    k_label="Your cap rate", big_label="added to what the building is worth",
    k_src="Cap rates: Apartment Loan Store Q2 2026 office average 7.9%; CBRE H1 2026 Midwest suburban Class A 10% to 12.5%.", k_url="https://apartmentloanstore.com/index.php/node/12718"),
  "retail-centers": dict(kind="cap", bills=(1500, 100000), sav=(23, 44), k=(6, 9, 6.5, 0.05),
    h="Every $1 of NOI you add is worth about <b><span data-o=\"ratio\"></span> in property value</b>.",
    why="Anchored centers trade around 6.5%, while malls run closer to 9%. Cut a dollar from the house meter and the center is worth that many dollars more.",
    k_label="Your cap rate", big_label="added to what the center is worth",
    k_src="Cap rates: Commercial Observer, 2026 CMBS anchored retail 6.48%, super-regional malls 8.94%.", k_url="https://commercialobserver.com/?p=571508"),
}


def metric3_section(slug, b_default, pct_default):
    import math
    c = M3[slug]
    m = METRICS[slug]
    lo, hi = c["bills"]
    bpos = int(round(1000 * math.log(max(lo, min(hi, b_default)) / lo) / math.log(hi / lo)))
    plo, phi = c["sav"]
    pdef = max(plo, min(phi, pct_default))
    kmin, kmax, kdef, kstep = c["k"]
    adr = ' data-adr="%s"' % c["adr"] if "adr" in c else ""
    def slider(key, label, mn, mx, val, step, extra=""):
        return ('          <div class="v8-sl">\n'
                '            <label class="v8-metric__label" for="sl-%s"><span>%s</span><b data-o="%s"></b></label>\n'
                '            <input id="sl-%s" type="range" data-s="%s" min="%s" max="%s" step="%s" value="%s"%s>\n'
                '          </div>\n') % (key, label, key, key, key, mn, mx, step, val, extra)
    return (
        '  <!-- FACILITY · what a dollar saved is worth (three sliders) -->\n'
        '  <section class="v8-metric" aria-labelledby="metric-h">\n'
        '    <div class="v2-wrap">\n'
        '      <div class="v8-metric__grid" data-metric data-kind="%(kind)s"%(adr)s>\n'
        '        <div>\n'
        '          <p class="v2-eyebrow">%(eyebrow)s</p>\n'
        '          <h2 id="metric-h" class="v8-metric__h">%(h)s</h2>\n'
        '          <p class="v8-metric__why">%(why)s</p>\n'
        '        </div>\n'
        '        <div class="v8-metric__card">\n'
        '%(s1)s%(s2)s%(s3)s'
        '          <div class="v8-metric__result">\n'
        '            <p class="v8-metric__save">%(save_line)s</p>\n'
        '            <div class="v8-metric__out" data-o="big" aria-live="polite"></div>\n'
        '            <p class="v8-metric__outlabel">%(big_label)s</p>\n'
        '          </div>\n'
        '          <p class="v8-src">Bill and savings ranges: Watt, Energy Plus estimates for this building type. <a href="%(k_url)s" target="_blank" rel="noopener">%(k_src)s</a></p>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n\n'
    ) % dict(kind=c["kind"], adr=adr, eyebrow=m["eyebrow"], h=c["h"], why=c["why"], big_label=c["big_label"],
             save_line=('You save <b data-o="save"></b> a month, <b data-o="year"></b> a year. Today, about' if c["kind"] == "pue"
                        else 'Saving <b data-o="save"></b> a month, <b data-o="year"></b> a year, is worth'),
             k_url=c["k_url"], k_src=c["k_src"],
             s1=slider("bill", "Monthly energy bill", 0, 1000, bpos, 1, ' data-lo="%d" data-hi="%d"' % (lo, hi)),
             s2=slider("pct", "Share of the bill saved", plo, phi, pdef, 1),
             s3=slider("k", c["k_label"], kmin, kmax, kdef, kstep))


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
    a = s.index('      <h3 class="v8-door__h v2-reveal">Or see the story for your type of building.</h3>')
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
    # what a dollar saved is worth, right under the hero
    m = METRICS[fac["slug"]]
    s = must(s, "  <!-- v5 · THE MAP", metric3_section(fac["slug"], b["t0"], round(b["save"] / b["t0"] * 100)) + "  <!-- v5 · THE MAP")
    s = must(s, '<script src="../redesign-v8/v8.js" defer></script>',
             '<script src="../redesign-v8/v8.js" defer></script>\n<script src="../redesign-v8/v8-metric.js" defer></script>')
    # the equipment this building pays to replace
    s = must(s, "Equipment that runs matched and clean lasts years longer before it has to be replaced.<sup",
             m["cost_line"] + "<sup")
    a = s.index('<p class="v8-stakes__fig">')
    z = s.index("</p>", a) + 4
    s = s[:a] + '<p class="v8-stakes__fig"><span>%s</span> %s</p>' % (m["rep_big"], m["rep_line"]) + s[z:]
    s = must(s, '<p class="v8-stakes__note">%s</p>' % fac["stakes_note"],
             '<p class="v8-stakes__note">%s</p>\n          <p class="v8-src"><a href="%s" target="_blank" rel="noopener">%s</a></p>' % (fac["stakes_note"], m["rep_url"], m["rep_src"]))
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
