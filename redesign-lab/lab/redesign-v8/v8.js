/* v8: the embedded overspend calculator reports its height and asks for scroll steps */
(() => {
  const frame = document.getElementById("calc-frame");
  const wrap = document.querySelector("[data-calc]");
  if (!frame) return;
  frame.addEventListener("load", () => {
    const l = wrap && wrap.querySelector(".v8-calc__loading");
    if (l) l.remove();
    if (wrap) wrap.classList.add("is-loaded");
  });
  addEventListener("message", (e) => {
    if (e.source !== frame.contentWindow) return;
    const d = e.data;
    let h = null;
    if (typeof d === "number") h = d;
    else if (d && typeof d === "object" && typeof d.height === "number") h = d.height;
    if (h && h > 200 && h < 20000) frame.style.height = h + "px";
    if (d && typeof d === "object" && typeof d.scrollTo === "number") {
      const y = frame.getBoundingClientRect().top + window.scrollY + d.scrollTo - 96;
      const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
      window.scrollTo({ top: Math.max(0, y), behavior: reduce ? "auto" : "smooth" });
    }
  });
})();
