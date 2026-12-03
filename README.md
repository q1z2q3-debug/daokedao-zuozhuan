# 润泽说 道可道之左传

《春秋左传》编年通释读本。十二公为卷，一年为格，共二百五十五格；每格十四节：章旨、经传、传文、校勘、字义与句读、今译、史要、三传异同、义理、时代之问、跨典、存疑、双卡、少年读。

传文依《春秋左传正义》（杜预注 · 孔颖达疏），参校《国语》、清华简《系年》与今本《竹书纪年》；异文入校勘与存疑，不改传文。格号与已刊《春秋》CJ001–CJ255 同号，可对读。

> 站点：https://q1z2q3-debug.github.io/daokedao-zuozhuan/
> 卷首：https://q1z2q3-debug.github.io/daokedao-zuozhuan/book.html
> 首格：https://q1z2q3-debug.github.io/daokedao-zuozhuan/ch/zz001.html

## 体例要点

- 一公为卷、一年为格，共 255 格（ZZ001–ZZ255）。
- 每格十四节，顺序固定，不增减。
- 图一「故事图」HTML 讲本年事序，只取《左传》实有之事；图二「义理图」SVG 760×540 压一句断语。一图一体，不混用。
- 经依《春秋》，传依《左传》，三传异同另列一节，只辨异同，不排座次。

## 目录

- `book/` 母本（`ZZ###-公·年.md`）、`book/ascii/`（纯 ASCII 名单篇，占位已换 raw 直链）、`book/FULL.md`（合卷）、`book/index.json`（机器索引）
- `assets/story/` 故事图 HTML、`assets/fig/` 义理图 SVG
- `docs/` 站点（Pages 走 `main:/docs`）
- `scripts/` 构建脚本（`build_ascii` → `build_llm_bundle` → `build_book` → `build_site` → `gate`）

## 许可

正文 CC BY-NC-SA 4.0；经文、《左传》原文为公有领域；代码 MIT。
