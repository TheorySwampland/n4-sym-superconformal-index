# 查重与复用

2026-12-12 UTC。未找到覆盖原题的既有证明或否证。这个判断受限于以下查阅范围，不断言公开优先权。没有把形式化审阅、论文主张或旧单元推导记成独立核验。

## 本机与上游

核对 research-task 的 [task/research-swarm/atlas/STATUS.state.md][swarm] 及 [task/research-swarm/lean/screen/spectral-b.md][group] 的 #117 与 Search Record。分组稿为工作区文件，读取时 SHA-256 为 `82974f4189a199c5339cb4ac3669c6e0d2a3353b5418d68261ecac08fac54c6d`。组内放行，指出尚无该分支端点跨秩估计。交叉核对的公开仓 HEAD 与组内记录一致。

* [OpenAI/math][oa]、[Anthropic/formal-math][am]、[DeepMind/PaperLib][dm]、[Formal Conjectures][fc]、[Superhuman][sh] 依次为 `231fff3d`、`6bb031d7`、`6fbdced1`、`9c07ad10`、`cec5818b`。复用分组稿对目录、年度论文仓和主声明的筛查，未另做 Lean 编译。OpenAI 的[纯 Yang–Mills][ym]、[大质量 QCD][qcd]、[手征模型][ch]未给出指定超共形场论的热振幅。
* [Anthropic 公告][ant]和 [Hexagon 2611.00175v1][hp]涉及弱耦合球面热跃迁，所算自由能项不能替代局部标量两点函数。Hexagon 站内检索 [Bouncing singularities][bh]、[thermal correlators][th]、[thermal OPE][op]、[black hole singularity][si] 当时均显示 0 项。
* [本机旧稿][old]可复用按相同维数截断的相位差恒等式。若 $u=-z_b=(1-i)/2$，则
  \[
  H_N^\gamma(z_b)=H_N(u)+\lim_{L\to\infty}\sum_{0<\delta\le L}
  a_{\delta,N}u^\delta(e^{i\pi\delta}-1).
  \]
  精确偶整数维只从差值中消失。$|H_N(u)|\le 8H_N(1/2)$ 由物理条带正性给出。只要能直接界定等式左端，右端两部分不必分开估计。

## 文献覆盖

[INSPIRE 的 2609.31309 引文][in]以 `refersto:recid:3208067` 检出 19 条，另用题名、热 OPE、复时奇点、有限秩与平方根耦合等关键词交叉检索。下表记录会影响本题选择的论文范围。

| 文献 | 可复用的结论与局限 |
| --- | --- |
| [Komargodski v3][k] | 作者源码 `Mainv3.tex` 同旧单元 v2 比对，只变更引言引文及相应书目。第 2 节 Abel 界与第 4 节拼接界未改。截断阶数按 $C_T$ 的幂次增长是启发式判断。正的热外态范数含全部热单点函数。 |
| [Almheiri–Dodelson–Komargodski v1][adk] | 第 2 节正系数界付出重态维数的指数代价，第 3 节复温度域控制有限体积的未归一化函数。热力学极限中的商与指定点振幅另需证明。 |
| [Liu–Ruan v1][lr] | 有限 $c$ 的 QNM 变形使用有效亚纯性、轨迹和 UV 匹配假设。Liouville 与涨落机制不提供本题的精确余项。 |
| [Burić–Gusev–Parnachev v1][coset]、[Almheiri–Liu v1][jt] | 分别为 NS5 陪集反射振幅与 JT 圆盘。说明继续检验弦长、反作用和 Stokes 项有物理动机，不能据此移用一个振幅界。 |
| [Valach–Vrbica v1][vv]、[Jia–Rangamani v1][jr]、[Singhi v1][sg]、[Bozkurt–Knop–Pomoni v1][bkp] | 大秩引力计算、动量依赖的 WKB、零动量标量或流的热自举。局部位置点要覆盖全动量，且经典极限未控制有限秩序列。 |
| [Grozdanov–Valach–Vrbica v3][gvv]、[Barrat 等 v2][ba]、[Grassi–Jia v1][gj]、[Marchetto 等 v2][mmp] | 经典分支、整数维共振修正、重求和与固定理论的 Tauberian 信息属于背景。前两篇和最后一篇在 arXiv 的当前版本同题面。 |

[oa]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md
[am]: https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md
[dm]: https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819
[fc]: https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec
[sh]: https://github.com/google-deepmind/superhuman/tree/cec5818b73529a492d37c2cdc09e45d21dd368a0
[ym]: https://github.com/yang-mills-group/OpenAI-YM-20261104
[qcd]: https://github.com/yang-mills-group/OpenAI-QCD-20261104
[ch]: https://github.com/yang-mills-group/OpenAI-chiral-20261115
[ant]: https://www.anthropic.com/research/claude-black-hole-physics
[hp]: https://hexagonmath.org/2611.00175v1
[bh]: https://hexagonmath.org/search?q=Bouncing+singularities
[th]: https://hexagonmath.org/search?q=thermal+correlators
[op]: https://hexagonmath.org/search?q=thermal+OPE
[si]: https://hexagonmath.org/search?q=black+hole+singularity
[old]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/monodromy-bound.md
[in]: https://inspirehep.net/literature/3208067
[k]: https://arxiv.org/abs/2609.31309v3
[adk]: https://arxiv.org/abs/2610.31610v1
[lr]: https://arxiv.org/abs/2611.03347v1
[coset]: https://arxiv.org/abs/2610.12311v1
[jt]: https://arxiv.org/abs/2612.00662v1
[vv]: https://arxiv.org/abs/2611.18520v1
[jr]: https://arxiv.org/abs/2611.13261v1
[sg]: https://arxiv.org/abs/2611.05473v1
[bkp]: https://arxiv.org/abs/2612.13596v1
[gvv]: https://arxiv.org/abs/2603.15598v3
[ba]: https://arxiv.org/abs/2510.20894v2
[gj]: https://arxiv.org/abs/2610.37554v1
[mmp]: https://arxiv.org/abs/2312.13030v2
[swarm]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/atlas/STATUS.state.md
[group]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/screen/spectral-b.md
