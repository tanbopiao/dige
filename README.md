<!-- mcp-name: io.github.tanbopiao/dige -->
# 地格 · 空间格网 · dige

> 铭文：地分其格，物归其位

## English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**dige** is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. 空间划格，物按坐标落位，一格可容多物，越界如实说。 Pure Python standard library, zero dependencies, stdio transport.

### Install

```bash
pip install dige
```

### Run as MCP server (stdio)

```bash
dige-mcp
```

### Use as a library

```python
from dige.core import lattice, place, cell_at
```

### Tools

| Tool | Input | Output |
| --- | --- | --- |
| `lattice` | bounds, cell size | lattice |
| `place` | coordinate, item | placement |
| `cell_at` | coordinate | items in cell |

## 逻辑本体

空间划为格网，物按坐标落位；一格可容多物；按坐标查格，越界如实说。

## 架构

```
格网（坐标索引）
  ├─ 建格 lattice：划定范围与格距
  ├─ 落位 place：物按坐标入格
  └─ 查格 cell_at：按坐标取格中物
```

## 算子注册

- `lattice`
- `place`
- `cell_at`


<!-- STAR:START -->
---
💡 如果这个工具对你有用，欢迎给仓库点个 ⭐，让更多开发者找到它。
<!-- STAR:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is dige?**
地格 · 空间格网 · dige (dige) — bash pip install dige. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

## Agent 一键接入

```bash
pip install dige
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
