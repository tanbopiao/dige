<!-- mcp-name: io.github.tanbopiao/geo-lattice -->
# 地格 · 空间格网 · geo-lattice

> 铭文：地分其格，物归其位

## English

**geo-lattice** is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. 空间划格，物按坐标落位，一格可容多物，越界如实说。 Pure Python standard library, zero dependencies, stdio transport.

### Install

```bash
pip install geo-lattice
```

### Run as MCP server (stdio)

```bash
geo-lattice-mcp
```

### Use as a library

```python
from geo_lattice.core import lattice, place, cell_at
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
