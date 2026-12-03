// 購物清單勾選狀態記在這台裝置的瀏覽器裡
(function () {
  var KEY = "plato-dinner-checked";
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { saved = {}; }
  document.querySelectorAll(".shop input[data-key]").forEach(function (box) {
    var k = box.getAttribute("data-key");
    if (saved[k]) box.checked = true;
    box.addEventListener("change", function () {
      if (box.checked) saved[k] = 1; else delete saved[k];
      try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {}
    });
  });
})();

// 入口網站：依今天日期把聚會分成「下一次／即將到來／過去」，並顯示倒數天數
(function () {
  var all = document.getElementById("all-gatherings");
  if (!all) return;
  var today = new Date(); today.setHours(0, 0, 0, 0);
  var cards = Array.prototype.slice.call(all.querySelectorAll(".g-card[data-date]"));
  var upcoming = [], past = [];
  cards.forEach(function (c) {
    var p = c.getAttribute("data-date").split("-");
    var d = new Date(+p[0], +p[1] - 1, +p[2]);
    var days = Math.round((d - today) / 86400000);
    c._days = days;
    (days >= 0 ? upcoming : past).push(c);
  });
  if (!upcoming.length) { document.getElementById("past-title").textContent = "過去的聚會"; return; }
  upcoming.sort(function (a, b) { return a._days - b._days; });
  upcoming.forEach(function (c) {
    var b = c.querySelector(".g-countdown");
    b.textContent = c._days === 0 ? "🥳 就是今天！" : "⏳ 還有 " + c._days + " 天";
    b.hidden = false;
  });
  var next = upcoming.shift();
  next.classList.add("featured");
  document.querySelector("#next .next-slot").appendChild(next);
  document.getElementById("next").hidden = false;
  if (upcoming.length) {
    var grid = document.querySelector("#upcoming .g-grid");
    upcoming.forEach(function (c) { grid.appendChild(c); });
    document.getElementById("upcoming").hidden = false;
  }
  if (past.length) document.getElementById("past-title").textContent = "過去的聚會";
  else document.getElementById("past").hidden = true;
})();
