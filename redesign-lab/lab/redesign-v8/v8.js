/* v8: Watt greets the visitor in the "See what your building overpays" section.
   He cycles through his walkthrough states with a line for each while the section is on screen. */
(() => {
  const seat = document.querySelector("[data-watt-seat]");
  const line = document.querySelector("[data-watt-line]");
  if (!seat || !window.Watt) return;
  Watt.mount(seat, 168, { state: "hello" });
  const still = new URLSearchParams(location.search).has("static") ||
    (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  const lines = (seat.dataset.lines || "").split("|").filter(Boolean);
  const LINES = lines.length ? lines : [
    "Hi, I’m Watt, your Energy+ AI.",
    "Tell me about your building.",
    "I’ll work out where it overpays.",
    "Then Cliff checks every number."
  ];
  const STATES = ["hello", "listen", "work", "found"];
  if (still) return;
  let i = 0, timer = 0, on = false;
  const say = (t) => {
    if (!line) return;
    line.classList.add("is-swapping");
    setTimeout(() => { line.textContent = t; line.classList.remove("is-swapping"); }, 250);
  };
  const step = () => {
    i = (i + 1) % STATES.length;
    Watt.set(STATES[i]);
    say(LINES[i % LINES.length]);
    timer = setTimeout(step, i === 0 ? 3600 : 2600);
  };
  new IntersectionObserver((es) => {
    es.forEach((e) => {
      if (e.isIntersecting && !on) { on = true; timer = setTimeout(step, 2200); }
      else if (!e.isIntersecting && on) { on = false; clearTimeout(timer); }
    });
  }, { threshold: 0.4 }).observe(seat);
})();
