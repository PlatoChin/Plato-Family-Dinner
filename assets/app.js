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
