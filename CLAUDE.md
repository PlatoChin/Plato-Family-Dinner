# Plato 家庭聚會 — Claude 專案說明與記憶

這個 repo 是 Plato 家庭聚會的**唯一資料中心**：每次聚會的菜單、每道菜的做法、建議購買方式，以及瀏覽用的網站，全部都放在這裡。

## 基本規則

- 更新網站**不需要再等 Plato 確認**，改好就直接 commit 並推送（2026-12-03 Plato 改口；之前曾要求先預覽）。需要時仍可用 `tools/make_preview.py` 做 claude.ai 私人預覽頁 https://claude.ai/artifact/GWbyYWSJmrE6CdtLWWHiQa 。
- **所有資料都獨立放在這個 repo 裡**，不放到其他地方，包括專案記憶（本檔）。例外是技能：`plan-gathering`、`add-recipe`、`shopping-list` 放在 [SKILL_REPO](https://github.com/PlatoChin/SKILL_REPO) 的 `.claude/skills/`，要修改請改那邊（2026-12-29 Plato 要求移過去）。
- 新學到、之後還會用到的事（家人口味、忌口、常去的市場、過去的決定），寫進本檔的「專案記憶」段落，不要只記在對話裡。
- 一律使用**繁體中文**（台灣用語）回覆與撰寫內容。
- 份量以「人份」計，重量用公克／台斤，容量用毫升／杯／大匙／小匙。

## 資料夾結構

| 位置 | 內容 |
|---|---|
| `_gatherings/` | 每次聚會一個檔案，檔名 `YYYY-MM-DD-英文代稱.md` |
| `_recipes/` | 每道菜一個檔案，檔名 `英文代稱.md`（例如 `braised-pork.md`），不同聚會共用 |
| `assets/photos/` | 每道菜的照片，檔名同食譜 |
| `assets/cute/` | 網站的可愛裝飾圖（飯碗吉祥物、小蝦、荷包蛋），只用於裝飾，菜色一律用照片 |
| `_data/stores.yml` | 購買地點分類（傳統市場、超市、網購…），購物清單依此分組 |
| `templates/` | 新增聚會、食譜時複製用的範本 |
| `_layouts/`、`_includes/`、`assets/`、`index.html`、`recipes.html`、`_config.yml` | 公開網站（GitHub Pages / Jekyll）：首頁＋每次聚會獨立網頁＋食譜頁 |

## 資料格式

### 聚會（`_gatherings/*.md`）

```yaml
---
title: 冬至家庭聚餐
date: 2026-12-21
guests: 10            # 人數
occasion: 冬至         # 場合
location: 老家
menu:                  # 對應 _recipes/ 的檔名（不含 .md）
  - braised-pork
  - white-cut-chicken
notes: 備註
prep:                  # 準備時程
  - when: 前兩天
    task: 買肉、雞
undated: true          # 選填：日期不詳時加這行，頁面和卡片都不顯示日期，首頁放在「日期不詳」區
photos:                # 聚會照片（選填），放 assets/gatherings/；第一張當封面
  - src: "/assets/gatherings/2026-12-05-saturday-dinner-1.jpg"
    caption: 合照
---
其他說明（Markdown）
```

### 食譜（`_recipes/*.md`）

```yaml
---
title: 紅燒肉
category: 主菜          # 主菜／海鮮／蔬菜／湯品／點心／主食
servings: 6            # 這份食譜是幾人份
time: 90 分鐘
difficulty: 中等
ingredients:
  - name: 五花肉
    amount: 1 台斤
    where: market      # 對應 _data/stores.yml 的 id
    tip: 選肥瘦相間、皮薄的
steps:
  - 五花肉切塊，冷水下鍋汆燙。
tips:
  - 可前一天做好，隔天更入味。
---
```

`where` 可用的值見 `_data/stores.yml`。聚會頁的購物清單會自動把所有菜的食材依購買地點合併。

## 網站

網站是 **GitHub Pages 公開網站**，家人都能瀏覽，不放在 claude.ai。

- **首頁就是聚會入口**：https://platochin.github.io/Plato-Family-Dinner/ （`index.html`），歡迎看板＋下一次聚會（倒數）＋依年份列出每一次聚會的可愛卡片（`_includes/gathering-card.html`，粉彩底色、紙膠帶、場合貼紙；貼紙對應在 `_data/occasions.yml`）。**新增 `_gatherings/` 檔案就會自動多一張卡片和連結**，不用改首頁。舊網址 `/gatherings/` 會自動轉到首頁。
- **每次聚會都有自己的獨立網頁**：`/gatherings/<聚會檔名>/`，例如 https://platochin.github.io/Plato-Family-Dinner/gatherings/2026-12-05-saturday-dinner/ 。頁面裡有菜單（每道菜可展開看材料與做法）、準備時程、可勾選的購物清單。
- 每道菜也有獨立網頁：`/recipes/<食譜檔名>/`；所有食譜：`/recipes/`。
- 版型檔：`_layouts/default.html`（共同外框，上方導覽「🏠 家庭活動」連回首頁、「食譜」）、`_layouts/gathering.html`（聚會頁）、`_layouts/recipe.html`（食譜頁）、`_includes/recipe-body.html`（材料與做法）、`index.html`（首頁）、`recipes.html`、`assets/style.css`、`assets/app.js`。
- **菜色照片**：Plato 要求**只用照片、不用插圖**。照片放 `assets/photos/<食譜檔名>.jpg`，食譜設 `image: "/assets/photos/<檔名>.jpg"`；參考照片要附 `image_credit` 和 `image_page`（來源頁，顯示作者與授權）。沒有照片時網站顯示「照片待補」。網站是公開的，只能用自己拍的或授權允許的照片。
- **更新方式**：改完資料推送到 `main`，GitHub Pages 約 1–2 分鐘自動重建，不需要另外發佈。
- 推送前可在本機 `jekyll build --baseurl ""` 檢查（沒有就先 `gem install jekyll`），輸出在 `_site/`（不提交）。
- GitHub Pages 用的是 **Jekyll 3.10**（本機是 4.x）：Liquid 寫法要相容，例如 `where_exp` 裡不能用 `and`。推送後到 Actions 確認「pages build and deployment」成功。
- 倒數天數與「下一次聚會」由 `assets/app.js` 依瀏覽當天日期計算。
- **repo 必須維持 public**：免費帳號的 GitHub Pages 只支援公開 repo，所以 repo 裡的資料也是公開的，不要放地址、電話等私人資訊。

## 專案記憶

> 這裡記錄需要長期記住的事。學到新的就更新，過時的就刪掉。

- 2026-12-03：建立 repo 第一版。網站曾短暫放在 claude.ai 私人頁面。
- 2026-12-03：Plato 決定網站要讓家人都能看、不放 claude.ai，改用 GitHub Pages 公開網站，repo 維持 public。
- `_gatherings/2026-12-21-winter-solstice.md` 是**範例聚會**，有真實聚會後可刪除或改寫。
- 家人口味／忌口：（尚未記錄）
- 常去的市場、店家：（尚未記錄）
- 網路存取：Plato 指定只能連 GitHub 和 Google Drive（2026-12-03）；同日 Plato 同意再開放 Wikimedia Commons（commons.wikimedia.org、upload.wikimedia.org）找菜色照片。其他網站（包括 Facebook）都不連，Plato 傳影片連結時請直接問菜名與做法。
- 2026-12-10：Plato 把家人合照（有慶生蛋糕）放上網站，屬於 12/5 週六聚餐（Plato 更正，原本誤建成 12/10 慶生頁，已刪除）。2026-12-28 另一張五人慶生合照 Plato 忘了日期，是在沖繩拍的，放在不寫日期的 `_gatherings/okinawa-birthday.md`（沖繩慶生聚會）。聚會照片會公開，放之前提醒一次。
- 慣用廚具：家裡有烤箱、微波爐（2026-12-03 Plato 確認）。
