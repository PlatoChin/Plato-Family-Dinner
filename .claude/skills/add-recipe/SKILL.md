---
name: add-recipe
description: 新增或修改一道菜的食譜（材料、做法、建議購買方式），存成 _recipes 檔案。當 Plato 想加一道菜、問某道菜怎麼做或去哪買時使用。
---

# 新增食譜

1. 先查 `_recipes/` 有沒有同一道菜，有就改，不要重複建立。
2. 複製 `templates/recipe.md` 到 `_recipes/<英文-slug>.md`（小寫、用連字號）。
3. 填寫：
   - `title`、`category`（主菜／海鮮／蔬菜／湯品／點心／主食）、`servings`、`time`、`difficulty`。
   - `ingredients`：每項有 `name`、`amount`、`where`、`tip`。
     - `where` 只能用 `_data/stores.yml` 裡的 id。
     - `tip` 寫實用的挑選或購買建議：怎麼挑新鮮、哪個部位、當季與否、可以請攤商代處理（例如切塊、去鱗）、要不要提前預訂。
     - 調味料一般放 `pantry`（家裡常備）。
   - `steps`：一步一句，寫清楚火候與時間。
   - `tips`：可提前準備的部分、替代食材、失敗補救。
4. 做法以台灣家常做法為準；不確定的資訊（例如節令價格）要查證或註明是估計。
5. **圖片**：在 `tools/make_illustrations.py` 的 `dish()` 加這道菜的畫法，執行 `python3 tools/make_illustrations.py` 產生 `assets/dishes/<slug>.svg`。Plato 提供照片時放 `assets/photos/`，設定 `image` 與 `image_credit`。
6. 遵守 `CLAUDE.md` 專案記憶裡的忌口與口味偏好。
