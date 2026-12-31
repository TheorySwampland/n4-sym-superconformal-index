# 查重与引用范围

截至 2026-12-12 UTC 的定向核查，没有定位到决定[原题](problem.md)的公开解答。这里只记录可检索范围，不据此宣称优先权。与[版本记录](README.md)配合使用。

## 本机与上游

已读 research-task 的 [task/research-swarm/atlas/STATUS.state.md](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/atlas/STATUS.state.md)、[task/research-swarm/lean/review/partial-spectral.md](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/partial-spectral.md) 和 [task/research-swarm/lean/screen/spectral-b.md](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/screen/spectral-b.md)，最后一份在启动后补齐，读取时 SHA-256 为 `82974f4189a199c5339cb4ac3669c6e0d2a3353b5418d68261ecac08fac54c6d`。谱组放行 #116。以下复用该组按目录、题名和 arXiv 编号做的比对，另查了下表四个 Git 仓默认分支与 Hexagon 检索页。

| 来源 | 所见范围 |
| --- | --- |
| [OpenAI 数学目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) | 版本 `231fff3d` 与筛查时一致。现有纯 Yang–Mills、有质量 QCD 和手征 SU(5) 工程未提供本题的热态电流。 |
| [Anthropic](https://www.anthropic.com/research/claude-black-hole-physics) 与 [formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) | `6bb031d7`。相关[弱耦合工作](https://hexagonmath.org/2611.00175v1)研究球面 Hawking–Page 相变中的微扰系数。 |
| [DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md) 与 [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md) | `6fbdced1` 与 `0647711a`。组内另查年度库、Formal Conjectures、Aletheia 和 Cogentic，未报告同题结论。 |
| Hexagon | 实查 [R-current](https://hexagonmath.org/search?q=R-current)、[bouncing singularities](https://hexagonmath.org/search?q=bouncing+singularities)、[thermal OPE](https://hexagonmath.org/search?q=thermal+OPE)，各返回零项。 |

## 论文

从 INSPIRE 上的[有限中心荷](https://inspirehep.net/literature/3208067)与[有限弦长](https://inspirehep.net/literature/3212991)两项追查直接引用，合并查询得到 19 条记录。补查热关联和有关作者的近期条目。以下区分正文范围与摘要判断。

* [Bozkurt–Knop–Pomoni v1](https://arxiv.org/pdf/2612.13596v1#page=59)，2026-12-08。已核对 §3.4 与 §7.3。式 (7.40) 明取平面且无限耦合，(7.45)–(7.47) 的 Borel 极点与轮廓留数解释耗散贡献。§3.4.3 明确保留大维数及弧积分问题。与旧稿的[经典求和](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/classical-resummation.md)相容，不能将脚注 13 的有限中心荷说法外推到平面极限。
* [Komargodski v3](https://arxiv.org/pdf/2609.31309v3#page=5)，替代旧稿 v1 作为参考。式 (10) 的常数依赖固定理论的 OPE 部分和。式 (11)–(12) 使用热外态范数。正文对象为零空间分离的标量。空间积分与大秩均需另做论证。
* [Burić 等 v1](https://arxiv.org/html/2610.12311v1#S4)。精确的陪集反射与 SYM 是两个模型。该文把 SYM 的非微扰有限弦长问题保留为开放方向，提及的微扰工作不足以判定本题。
* 仅作范围筛选的有 [2611.18520](https://arxiv.org/abs/2611.18520) 的高频动量标度、[2611.21127](https://arxiv.org/abs/2611.21127) 的近光锥 DIS、[2611.34824](https://arxiv.org/abs/2611.34824) 的极端黑膜标量与 [2610.10861](https://arxiv.org/abs/2610.10861) 的量子弦近似。未见给出所选耦合尾的完整电流。这些摘要筛选不替代证明复核。
