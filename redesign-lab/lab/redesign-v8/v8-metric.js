/* v8 facility pages: "what a dollar saved is worth" slider.
   Each [data-metric] block carries its own conversion in data attributes:
     data-mode   margin | cap | per | members | pue
     data-k      margin (0.021), cap rate (0.055), profit per unit ($55.87), dues ($69), or PUE (1.54)
     data-rate   $/kWh (pue mode only)
   The range input is monthly savings in dollars (IT load in kW for pue). */
(() => {
  const money = (v) => "$" + Math.round(v).toLocaleString("en-US");
  const count = (v) => Math.round(v).toLocaleString("en-US");
  const compact = (v) => {
    if (v >= 1e6) return "$" + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1).replace(/\.0$/, "") + " million";
    return money(v);
  };
  document.querySelectorAll("[data-metric]").forEach((box) => {
    const input = box.querySelector("input[type=range]");
    const val = box.querySelector("[data-metric-in]");
    const out = box.querySelector("[data-metric-out]");
    const out2 = box.querySelector("[data-metric-out2]");
    const mode = box.dataset.mode;
    const k = parseFloat(box.dataset.k);
    const rate = parseFloat(box.dataset.rate || "0.10");
    const paint = () => {
      const x = parseFloat(input.value);
      const pct = ((x - input.min) / (input.max - input.min)) * 100;
      input.style.setProperty("--fill", pct + "%");
      if (mode === "pue") {
        val.textContent = count(x) + " kW";
        const overheadKw = x * (k - 1);
        out.textContent = money(overheadKw * 8760 * rate);
        if (out2) out2.textContent = money(x * 0.1 * 8760 * rate);
        return;
      }
      val.textContent = money(x) + " a month";
      const yr = x * 12;
      if (mode === "margin" || mode === "cap") out.textContent = compact(yr / k);
      else if (mode === "per") out.textContent = count(yr / k);
      else if (mode === "members") out.textContent = count(x / k);
      if (out2) out2.textContent = money(yr);
    };
    input.addEventListener("input", paint);
    paint();
  });
})();
