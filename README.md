# Plato 家庭聚會

每次家庭聚會的菜單、每道菜的做法與建議購買方式，所有資料都獨立放在這個 repo。

🌐 網站（claude.ai 私人頁面）：https://claude.ai/artifact/GWbyYWSJmrE6CdtLWWHiQa

- `_gatherings/`：每次聚會（菜單、人數、準備時程）
- `_recipes/`：食譜（材料、做法、去哪買）
- `CLAUDE.md`：給 Claude 的專案說明與記憶
- `.claude/skills/`：Claude 技能（規劃聚會、新增食譜、購物清單）
- `templates/`：新增資料用的範本

- `site.html`：網站範本，`jekyll build` 後產生 `_site/site.html` 再發佈

新增聚會：複製 `templates/gathering.md` 到 `_gatherings/YYYY-MM-DD-名稱.md` 填寫，再請 Claude 重新發佈網站。
