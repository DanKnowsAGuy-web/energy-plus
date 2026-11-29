Energy+ redesign v3 draft (local, unpublished).
Open via any static server from this folder root, then visit /lab/redesign-v3/index.html
(e.g. python -m http.server 5178, then http://localhost:5178/lab/redesign-v3/index.html).
The page loads shared files from ../../assets and ../../overspend-calculator, included here.

v4 (lab/redesign-v4): v3 plus the isometric building folded into the pinned bill
section (desktop only). Files changed from v3: index.html (scene markup, two tags),
v2.js (three "announce" lines), plus new building.js and building.css.
Preview other building types with ?facility=restaurant or ?facility=tower.

v5 (lab/redesign-v5): the story restructure. Hero promise, a three-way map,
zoom into the bill, the two other costs as the equipment's payoff, why nobody
fixes this, the diagnosis (Cliff), three steps, then "we handle all of it"
(the stack, the equipment, the money), proof, calculator, close.
New styles live in v5.css; everything else is carried from v4.

v6 (lab/redesign-v6): v5 with the copy pass. One word per idea (overpaying,
day one, payback, fixes, diagnosis/pilot), plainer bill chapters, shorter
stack rows and steps, short Cliff labels, money cut to Day one + Your call,
redundant lines and the duplicate FAQ removed. v6.css holds the money layout.

v7 (lab/redesign-v7): v6 with the motion pass. The "Your energy bill" icon
grows into the bill card; the peak spike gets cut, hits the ceiling and
settles under it (phone illustration and desktop building); the two cost
cards play slower and the replacement flag counts years forward; the vendor
chips land in the "we handle all of it" checklist; a line runs through the
three steps on phones and each step's picture plays; Cliff's figures flip
into place and his photo drifts; the cash flow chart draws itself.
New code lives in v7.css and v7.js (plus small hooks in building.js and v2.js).
Reduced motion and ?static=1 keep v6's still states.

v8 (lab/redesign-v8): the hybrid. v7 plus four pieces from earlier versions:
a power quality section (the pipe and bubbles picture from the August landing),
the quick ZIP code calculator above the facility walkthroughs (from the live
site), "Waiting isn't free" with the aging-roof plate (from the live site),
and a skepticism line under "So why isn't anyone fixing this?" (from July).
New code lives in v8.css and v8.js.

v8 update: the ZIP calculator is gone; "See what your building overpays" is now
Watt's section (his avatar cycles through his states with a line for each) and
sends visitors into the walkthrough. Peak story reads its kW and charges from
data attributes so facility pages can set their own.

v8 facility pages, one per Watt facility type (grocery, cold-storage, hotels, restaurants,
healthcare, convenience, manufacturing, fitness, data-centers, multifamily, office,
retail-centers; folders lab/redesign-v8-<slug>,
are generated from v8 by build-v8-facilities.py. Each one reuses
v8's CSS/JS and swaps in: hero, the third bill chapter (refrigeration, guest
rooms, kitchen + roof, air), a recomputed example bill, a "What's different
about ..." section, Watt deep-linked to that facility's path, the fixes intro,
and the stakes. Cold storage and healthcare move power quality up (motor-heavy).
Edit the general page or the FACILITIES list, then re-run the script.

v8 facility pages, metric update: each page now opens (right under the hero) with
"what a dollar saved is worth" for that building type and a slider (v8-metric.js):
sales-equivalent at the industry margin (grocery, cold storage, restaurants,
healthcare, manufacturing), room-nights (hotels), in-store baskets (c-stores),
members (fitness), property value at the cap rate (multifamily, office, retail),
overhead power at PUE 1.54 (data centers). The stakes section and the replacement
cost card now name the equipment that costs that building type the most to replace.
Every figure carries its source on the page; the numbers live in METRICS in the build script.

Metric update 2: the metric block now has three sliders: monthly bill (Watt's bill
bands for the type, log scale), share saved (Watt's typical low-to-high for the
type, from the engine run across all states and bill bands), and the type's money
measure over a sourced span (margin, GOP margin, dues, cap rate, or PUE). The
headline ratio follows the third slider. Spans live in M3 in the build script.

CPL versions (lab/cpl-v8 and lab/cpl-v8-<slug>): built by build-cpl-v8.py from the
v8 outputs, so run build-v8-facilities.py first, then build-cpl-v8.py. Changes: CPL
logo, Ron as the contact on every text and booking button (booking opens a text or
email sheet to Ron, cpl-v8/cpl.js), Cliff framed as the Energy Plus diagnostician CPL
brings in, Watt as the Energy Plus AI CPL uses, team = Ron, Jonathan, Dan (Founder,
Energy Plus), disclosures and footer in CPL's name. Not yet listed in the Ally Hub.
