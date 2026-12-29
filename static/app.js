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
  $("notice").hidden = true;
  $("app").hidden = false;
}
boot().catch((error) => {
  document.getElementById("notice").textContent =
    "The model could not load. Open RentWise through its web server and refresh.";
  console.error(error);
});
