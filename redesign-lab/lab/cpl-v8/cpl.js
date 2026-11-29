/* CPL versions of the v8 pages: every "Book a 15-minute call" button opens a
   small sheet to text or email Ron at CPL instead of the Energy Plus scheduler.
   Runs in the capture phase so the shared v2.js booking handler never fires. */
(() => {
  const PHONE = "+15614104253";
  const PHONE_SHOW = "(561) 410-4253";
  const EMAIL = "ron@cpl.vision";
  const what = document.body.dataset.cplWhat || "a commercial building";
  const MSG = "Hi Ron, I run " + what + " and I'd like to set up a 15-minute call to see what real energy savings could look like. What does it take to qualify?";
  const isIOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (/Mac/.test(navigator.userAgent) && "ontouchend" in document);

  const d = document.createElement("dialog");
  d.className = "cpl-sheet";
  d.setAttribute("aria-labelledby", "cpl-sheet-h");
  d.innerHTML =
    '<div class="cpl-sheet__body">' +
    '<button type="button" class="cpl-sheet__x" aria-label="Close">&times;</button>' +
    '<h2 id="cpl-sheet-h">Set up a 15-minute call with Ron</h2>' +
    '<p class="cpl-sheet__to">Ron Hansen, CPL &middot; <a href="tel:' + PHONE + '">' + PHONE_SHOW + "</a></p>" +
    '<textarea rows="4" aria-label="Message to Ron"></textarea>' +
    '<div class="cpl-sheet__row">' +
    '<a class="v2-btn cpl-sheet__sms" href="#">Send as a text</a>' +
    '<a class="v2-btn v2-btn--outline cpl-sheet__mail" href="#">Send as an email</a>' +
    "</div>" +
    '<p class="cpl-sheet__hint">Opens your messages or email, ready to send.</p>' +
    "</div>";
  document.body.appendChild(d);
  const ta = d.querySelector("textarea");
  ta.value = MSG;
  const sync = () => {
    d.querySelector(".cpl-sheet__sms").href = "sms:" + PHONE + (isIOS ? "&" : "?") + "body=" + encodeURIComponent(ta.value);
    d.querySelector(".cpl-sheet__mail").href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("15-minute energy call") + "&body=" + encodeURIComponent(ta.value);
  };
  ta.addEventListener("input", sync);
  sync();
  d.querySelector(".cpl-sheet__x").addEventListener("click", () => d.close());
  d.addEventListener("click", (e) => { if (e.target === d) d.close(); });

  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-book]");
    if (!b) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    if (d.showModal) d.showModal(); else location.href = "sms:" + PHONE;
  }, true);
})();
