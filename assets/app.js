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

// 聚會入口（首頁）：所有聚會卡片顯示倒數天數，並把最近一次即將到來的聚會複製到「下一次聚會」
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll(".entry-list .g-card[data-date]"));
  if (!cards.length) return;
  var today = new Date(); today.setHours(0, 0, 0, 0);
  var next = null;
  cards.forEach(function (c) {
    var p = c.getAttribute("data-date").split("-");
    var days = Math.round((new Date(+p[0], +p[1] - 1, +p[2]) - today) / 86400000);
    if (days < 0) { c.classList.add("past"); return; }
    var b = c.querySelector(".g-countdown");
    b.textContent = days === 0 ? "🥳 就是今天！" : "⏳ 還有 " + days + " 天";
    b.hidden = false;
    if (!next || days < next.days) next = { card: c, days: days };
  });
  if (!next) return;
  var box = document.getElementById("next");
  var copy = next.card.cloneNode(true);
  copy.classList.add("featured");
  box.querySelector(".next-slot").appendChild(copy);
  box.hidden = false;
})();
