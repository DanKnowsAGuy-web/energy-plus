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
