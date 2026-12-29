"use strict";
async function boot() {
  const response = await fetch("static/model.json");
  if (!response.ok) throw new Error("Model unavailable");
  const D = await response.json();
  const $ = (id) => document.getElementById(id),
    money = (n) => "₹" + Math.round(n).toLocaleString("en-IN");
  $("trainingCount").textContent = D.train.toLocaleString("en-IN");
  $("testCount").textContent = D.test.toLocaleString("en-IN");
  $("totalCount").textContent = D.n.toLocaleString("en-IN");
  $("error").textContent = money(D.median_error);
  function route() {
    const id =
      ["home", "market", "compare", "models"].find(
        (x) => "#" + x === location.hash,
      ) || "home";
    document
      .querySelectorAll("main>div")
      .forEach((x) => (x.hidden = x.id !== id));
    document
      .querySelectorAll("nav a")
      .forEach((x) => x.classList.toggle("active", x.hash === "#" + id));
    window.scrollTo(0, 0);
  }
  window.onhashchange = route;
  route();
  function escapeLabel(name) {
    const label = document.createElement("span");
    label.textContent = name;
    return label.innerHTML;
  }
  function chart(id, rows, format) {
    rows.sort((a, b) => b[1] - a[1]);
    $(id).innerHTML = rows
      .map(
        ([name, v, n]) =>
          '<div class="bar"><span>' +
          escapeLabel(name) +
          (n ? "<sup>" + n.toLocaleString("en-IN") + " listings</sup>" : "") +
          '</span><i><u style="width:' +
          (100 * v) / rows[0][1] +
          '%"></u></i><b>' +
          format(v) +
          "</b></div>",
      )
      .join("");
  }
  function market() {
    const i = $("group").selectedIndex;
    $("filter").hidden = i !== 0;
    const rows = D.stats[i]
      .filter(
        (r) =>
          i ||
          r[0].toLowerCase().includes($("filter").value.trim().toLowerCase()),
      )
      .map(([k, v, n]) => [i === 1 ? Number(k) + " BHK" : k, v, n]);
    if (rows.length) chart("bars", rows, money);
    else $("bars").textContent = "No matching locality. Try a shorter name.";
    $("note").textContent = [
      "Locality names follow the source. Some areas overlap. Compare properties to keep size and BHK fixed.",
      "The mix of localities and flat sizes varies by BHK.",
      "The groups include different localities and sizes, so the difference cannot be attributed to furnishing alone.",
    ][i];
  }
  $("filter").oninput = market;
  $("group").onchange = market;
  market();
  $("notice").hidden = true;
  $("app").hidden = false;
}
boot().catch((error) => {
  document.getElementById("notice").textContent =
    "The model could not load. Open RentWise through its web server and refresh.";
  console.error(error);
});
