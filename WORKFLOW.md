# 一格一推 · 工作流（v1）

本文件是《左传》卷格推进的标准作业程序。每格（ZZ0NN）严格按下列 9 步走，任何一步失败即停，不带病推进。

## 一、取原文（唯一查证入口）

```
web_fetch  https://zuozhuan.5000yan.com/<卷>/<年页>.html
```

卷与年页的对应已逐格验证（襄公卷 = `/xiang/22365+N.html`，襄元年 22366 … 襄二十四年 22389）。页面一次给经、传、白话、注释，够用即止；OCR 乱码（如「于biang」应作「于鄬」、「乙朱朔」应作「乙未朔」）按文义校正，并在「校勘／存疑」注明。

## 二、写母本

`book/ZZ0NN-<公>·<公><年>.md`，十四节固定：

章旨／经传／传文／校勘／字义与句读／今译／史要（人物·地理·制度三表）／三传异同／义理（四论＋反证）／时代之问／跨典／存疑／双卡／少年读。

硬规矩：
- 传文小标题写成 `**（一）……**` 粗体行，**不可用 `###`**（否则门禁按独立节计数，报「节数 ≠ 14」）。
- 章旨后不放任何图占位；文末两行才是占位：`{{story:zz0NNa|…}}`、`{{fig:zz0NNb|…}}`。
- 薄年厚写：材料短的年份，把书法条例、制度细节、外交层次、议论放到最大，不硬凑篇幅。
- 反证编号连号（其一…其七），数量与正文所叙一致。
- 成文后扫一遍外文残留与异体标点：`grep -o "[A-Za-z]\{2,\}"`（正常只余 `fig`／`story`／`zz` 与拼音注音）；`grep -c "»\|１"` 须 0。

## 三、写故事图数据

`/tmp/zz0NNa_data.py`，只含 `DATA["zz0NNa"]`：`title/sub/meta/acts/tl/after/howto/foot`。

- `meta` 是**三元组列表** `[("时","…"),("地","…"),("要","…")]`，不是字符串。
- `acts` 每项 `h/when/ps/dlg/effect/src`，`src` 必填史源原文；对白须有据（不编不演义）。
- 写完后 `python3 -c "import ast;ast.parse(open(p).read())"` 验语法（中文引号后误接 `]` 会 unterminated）。

插入：Python 字符串切片插到 `scripts/build_story_zz.py` 的 `if __name__ == "__main__":` 之前，并 `assert` 该 `DATA` 键唯一；禁用 `sed` 改含中文标点的行。

```
python3 scripts/build_story_zz.py zz0NNa     # 打印 bytes
```

## 四、出义理图

在仓根用 `sys.path.insert(0,'scripts')` 后 `from gen_zz_fig import fig`，调用 **11 参**：

```
fig(cid, slug, 断语, lead, boxes3, listtitle, lines, box2, note, quote, mark)
```

- `cid` 不带 b；`lines` 正文区**最多 4 行**（第 5 行会被下方双框压掉且不报错）；断语行可容 18 字；`box2` 每项为 3 元组 `(h,t,s)`。

```
cairosvg.svg2png(url='assets/fig/zz0NNb-<slug>.svg', write_to='/tmp/zz0NNb.png', output_width=1140)
```

再 `Read` 目检有无压字、越界。

## 五、一键发布（脚本）

```
python3 scripts/zz_publish.py --cid zz174 --ver 0.7.23 \
    --name "襄公二十四年" --duan "三不朽" --slug "san-bu-xiu" --acts 62 \
    --note "要点一；要点二；要点三"
```

它做六件事：前置校验（母本 14 节／故事图／义理图在）→ 写 VERSION → CHANGELOG 顶部插条（幂等）→ `build_ascii → build_llm_bundle → cp FULL.md docs/llms-full.txt → build_book → build_site` → `gate.py` 与 `check_layout.py` → commit 与 push。

## 六、同步总站（脚本）

```
python3 scripts/zz_sync_site.py --ver v0.7.23 --chars-num 126.9 --xiang 24 \
    --entry "襄公卷 ZZ174 二十四年（三不朽）" --cid zz174
```

脚本自动：清 `index.lock` → `fetch` → `reset --soft origin/main`（避并发写冲突）→ 正则替换 ver／chars（**连括号内分卷说明一起换**）／extra 末条 → `build.py`（固定 176 页）→ commit → push。

## 七、等 Pages 生效

用 `Wait` 工具 130–140 秒（`sleep` 后接循环会被判 blocking）。Pages 新页首次常 503，再等 60–90 秒转 200；raw 全程可用，可作备链。

## 八、复核五类链接

```
curl -s -o /dev/null -w '%{http_code}' <url>
```

必须全 200：

1. 单章页 `…/daokedao-zuozhuan/ch/zz0NN.html`
2. 故事图 `…/daokedao-zuozhuan/fig/zz0NNa.html`
3. 义理图 `…/daokedao-zuozhuan/assets/fig/zz0NNb-<slug>.svg`
4. 源文 raw `https://raw.githubusercontent.com/q1z2q3-debug/daokedao-zuozhuan/main/book/ascii/ZZ0NN.md`
5. 总站书页 `…/runze-daokedao/books/zuozhuan.html`

备链（raw）：`…/main/docs/ch/zz0NN.html`、`…/main/docs/fig/zz0NNa.html`（带 `docs/` 前缀）；源文 raw 无 `docs/` 前缀。

## 九、回单

一句断语立骨 + 四条主线 + 工程值（字节、门禁、版面 h）+ 五类链接 + 下一格预告。不追问确认。

## 附：常见坑（历史实打实踩过）

| 坑 | 处置 |
|---|---|
| 传文小标题用 `###` | 改 `**（一）…**` |
| 章旨后留图占位 | 占位只在文末两行 |
| `meta` 写成字符串 | 改三元组列表 |
| 义理图第 5 行被压 | 正文区压到 4 行 |
| `grep -c "[?]"` 为 0 时 exit 1 | 命令尾补 `; true` |
| 总站 chars 断言失败 | 括号内分卷说明一并替换（脚本已处理） |
| 总站并发写冲突 | 脚本内置 lock 清理＋软重置 |
| Bash 工作目录回落 | 每条命令带 `cd <仓根> &&` |
| Pages 503 | `Wait` 后再等，非构建问题 |
