# Plato 家庭聚會

每次家庭聚會的菜單、每道菜的做法與建議購買方式，所有資料都獨立放在這個 repo。

🌐 網站：https://platochin.github.io/Plato-Family-Dinner/

- `_gatherings/`：每次聚會（菜單、人數、準備時程）
- `_recipes/`：食譜（材料、做法、去哪買）
- `CLAUDE.md`：給 Claude 的專案說明與記憶
- Claude 技能（規劃聚會、新增食譜、購物清單）放在 [SKILL_REPO](https://github.com/PlatoChin/SKILL_REPO)
- `templates/`：新增資料用的範本

- `_layouts/`、`index.html`：網站版型；每次聚會都有自己的網頁 `/gatherings/<檔名>/`

新增聚會：複製 `templates/gathering.md` 到 `_gatherings/YYYY-MM-DD-名稱.md` 填寫，推送後網站會自動更新。
