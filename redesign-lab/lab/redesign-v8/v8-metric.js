/* v8 facility pages: "what a dollar saved is worth" with three sliders.
   [data-metric] carries:
     data-kind   margin | cap | rooms | dues | pue
     data-adr    (rooms only) average daily rate
   Sliders inside: [data-s="bill"] (log scale, data-lo / data-hi in $),
                   [data-s="pct"] (savings %), [data-s="k"] (the type's money measure).
   Outputs: [data-o="ratio"] [data-o="bill"] [data-o="pct"] [data-o="k"]
            [data-o="save"] [data-o="year"] [data-o="big"] */
(() => {
  const money = (v) => "$" + Math.round(v).toLocaleString("en-US");
  const count = (v) => Math.round(v).toLocaleString("en-US");
  const big = (v) => (v >= 1e6 ? "$" + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1).replace(/\.0$/, "") + " million" : money(v));
  const pct = (v, d) => String(Number((+v).toFixed(d))) + "%";
  const ratio = (v) => "$" + (v >= 10 ? Math.round(v) : v.toFixed(2).replace(/0$/, ""));

  document.querySelectorAll("[data-metric]").forEach((box) => {
    const kind = box.dataset.kind;
    const adr = parseFloat(box.dataset.adr || "0");
    const S = (k) => box.querySelector('[data-s="' + k + '"]');
    const O = (k) => box.querySelectorAll('[data-o="' + k + '"]');
    const set = (k, t) => O(k).forEach((e) => { e.textContent = t; });
    const bill = S("bill"), sp = S("pct"), sk = S("k");
    const lo = parseFloat(bill.dataset.lo), hi = parseFloat(bill.dataset.hi);
    const billVal = () => {                          /* log scale: 0..1000 maps lo..hi */
      const raw = lo * Math.pow(hi / lo, bill.value / 1000);
      const step = raw >= 100000 ? 5000 : raw >= 20000 ? 1000 : raw >= 5000 ? 500 : 100;
      return Math.round(raw / step) * step;
    };
    const fill = (el) => el.style.setProperty("--fill", ((el.value - el.min) / (el.max - el.min)) * 100 + "%");

    const paint = () => {
      [bill, sp, sk].forEach(fill);
      const b = billVal(), p = parseFloat(sp.value) / 100, k = parseFloat(sk.value);
      const save = b * p, year = save * 12;
      set("bill", money(b) + " a month");
      set("pct", pct(sp.value, 0));
      set("save", money(save));
      set("year", money(year));
      if (kind === "margin") {
        set("k", pct(k, 1));
        set("ratio", ratio(100 / k));
        set("big", big(year / (k / 100)));
      } else if (kind === "cap") {
        set("k", pct(k, 2));
        set("ratio", ratio(100 / k));
        set("big", big(year / (k / 100)));
      } else if (kind === "rooms") {
        const perNight = adr * (k / 100);
        set("k", pct(k, 0));
        set("ratio", "$" + Math.round(perNight));
        set("big", count(year / perNight));
      } else if (kind === "dues") {
        set("k", "$" + Math.round(k) + " a month");
        set("ratio", "$" + Math.round(k));
        set("big", count(save / k));
      } else if (kind === "pue") {
        set("k", k.toFixed(2));
        set("ratio", (k - 1).toFixed(2) + " kW");
        set("big", money(b * 12 * ((k - 1) / k)));
      }
    };
    [bill, sp, sk].forEach((el) => el.addEventListener("input", paint));
    paint();
  });
})();
