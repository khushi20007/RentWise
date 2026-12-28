// Temporary layout preview while the dashboard is being built.
document.getElementById("notice").hidden = true;
document.getElementById("app").hidden = false;
function preview() {
  const page = document.getElementById(location.hash.slice(1)) || document.getElementById("home");
  document.querySelectorAll("main > div").forEach(el => el.hidden = el !== page);
}
window.onhashchange = preview;
preview();
