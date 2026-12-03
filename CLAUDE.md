# Plato 家庭聚會 — Claude 專案說明與記憶

這個 repo 是 Plato 家庭聚會的**唯一資料中心**：每次聚會的菜單、每道菜的做法、建議購買方式，以及瀏覽用的網站，全部都放在這裡。

## 基本規則

- **所有資料都獨立放在這個 repo 裡**，不放到其他地方。包括專案記憶（本檔）和技能（`.claude/skills/`）。
- 新學到、之後還會用到的事（家人口味、忌口、常去的市場、過去的決定），寫進本檔的「專案記憶」段落，不要只記在對話裡。
- 一律使用**繁體中文**（台灣用語）回覆與撰寫內容。
- 份量以「人份」計，重量用公克／台斤，容量用毫升／杯／大匙／小匙。

## 資料夾結構

| 位置 | 內容 |
|---|---|
| `_gatherings/` | 每次聚會一個檔案，檔名 `YYYY-MM-DD-英文代稱.md` |
| `_recipes/` | 每道菜一個檔案，檔名 `英文代稱.md`（例如 `braised-pork.md`），不同聚會共用 |
| `_data/stores.yml` | 購買地點分類（傳統市場、超市、網購…），購物清單依此分組 |
| `templates/` | 新增聚會、食譜時複製用的範本 |
| `.claude/skills/` | Claude 技能：規劃聚會、新增食譜、產生購物清單 |
| `_layouts/`、`assets/`、`index.html`、`recipes.html` | 網站版型（Jekyll / GitHub Pages） |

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

- 用 GitHub Pages（Jekyll）直接從 `main` 分支產生，不需要另外 build。
- 網址：https://platochin.github.io/Plato-Family-Dinner/
- 首頁依日期列出所有聚會；每個聚會頁有菜單、準備時程、購物清單；每道菜有自己的做法頁。

## 專案記憶

> 這裡記錄需要長期記住的事。學到新的就更新，過時的就刪掉。

- 2026-12-03：建立 repo 第一版。`_gatherings/2026-12-21-winter-solstice.md` 是**範例聚會**，有真實聚會後可刪除或改寫。
- 家人口味／忌口：（尚未記錄）
- 常去的市場、店家：（尚未記錄）
- 慣用廚具（例如是否有烤箱、電鍋）：（尚未記錄）
