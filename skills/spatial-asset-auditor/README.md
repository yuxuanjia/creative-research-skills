# 三维资源审计 · Spatial Asset Auditor

[All skills](../../README.md) · [SKILL.md](SKILL.md)

## 中文使用方法

提供纹理宽高、文件摘要和预算。按 RGBA8 估算基础纹理大小，区分重复引用和真正分配的显存。

```text
$spatial-asset-auditor 找出重复纹理并估算去重后的基础纹理大小。
```

## How to use

Estimate texture budgets and flag duplicate asset content.

Use the supplied asset inventory and compare identical digests. Estimate one base RGBA8 level per unique file. Exclude mipmaps, compressed formats and render targets from this estimate. Verify actual allocations in a renderer before recommending deletions.

```text
$spatial-asset-auditor Estimate texture budgets and flag duplicate asset content. Use the attached example and explain the limitations.
```

## 本地示例 · Local example

在本技能目录使用 Python 3.9+ 运行。Run from this skill folder.

```sh
python3 scripts/run.py references/sample.json
```

[示例输入 / Input](references/sample.json) · [运行结果 / Output](references/result.json)
