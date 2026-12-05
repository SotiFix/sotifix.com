"use strict";
const toggle = document.querySelector(".menu-toggle");
const nav = document.getElementById("primary-nav");
if (toggle && nav) {
  const mobile = window.matchMedia("(max-width: 960px)");
  function setOpen(open) {
    nav.hidden = mobile.matches && !open;
    toggle.setAttribute("aria-expanded", String(open));
  }
  function sync() { toggle.hidden = !mobile.matches; setOpen(!mobile.matches); }
  toggle.addEventListener("click", () => setOpen(toggle.getAttribute("aria-expanded") !== "true"));
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && mobile.matches && !nav.hidden) { setOpen(false); toggle.focus(); }
  });
  mobile.addEventListener("change", sync);
  sync();
}
