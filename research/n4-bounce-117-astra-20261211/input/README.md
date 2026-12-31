# 输入与版本

## 原题

2026-12-12 UTC 核对 [Atlas 官方 #117][atlas]。[题面](problem.md)保留英文原文，仅将六处相对链接指向同版官方文件。官方 `main` 的 HEAD 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 UTC），由 `git ls-remote`、GitHub tree API 和本机 `TopicRef/theoretical-physics--problem-atlas--chimingchang` 的 Git 对象交叉核对。题面 Git blob 为 `c26b091c908e776fba2a4761d463ecff34274c44`，原文件 SHA-256 为 `6dcfea3876c8335fae382b0c31b065f4834108f9a645fc2b8ec06ebadb9ac3c7`。

* 同路径旧提交 `c239c9dc470205da00724fa3d3b5600855714993` 的 blob 相同。[Comparator 的题面][local]与[旧单元原题][old]逐字相同，SHA-256 为 `698158fdc484c222c21e940baef749462fc202d4b398c8776857c2aa826ca6e8`。将官方原文链接转成旧账号和旧提交的绝对地址后与二者字节一致。没有数学差异。
* [准入审计][audit]的条件命题、[11 月 15 日文献审计][update]的 #116、#117 行和官方 issue/PR 1–5 未给 #117 新增条件或勘误。官方最后一次合并修改 #109。题面所称 v2 最新限于原审计日期。
* [Comparator 的两次审阅][review]只核对形式化说明。该仓在 `72201c4d` 将构造指定热关联的 Lean 定义列为受阻。题面已假定有限秩物理输入，构造性存在和 Lean 实施不在本单元目标内。

## 历史证据

[任务登记][task]只载名称、种类与编号。[11 月 16 日评估][assessment]读到 `d796708`，明示没有复核证明。[旧单元报告][report]最终提交为 `f94b4ebd44939461591aad7d4e1e8514ba9c7a06`。其中的相位差、Riesz 平均、输运代价是充分判据，尚无满足它们的精确 SYM 估计。一般正谱模型可有超多项式延拓，不能当作本题的反例。经典引力、有限阶弦修正、caloron 近似和自由场均须保留各自适用范围。旧路线及停止条件不继承。

查重入口为 research-task 的 [task/research-swarm/atlas/STATUS.state.md][swarm]，#117 属于 spectral-b，分配给 t154。另见 [task/research-swarm/lean/review/partial-spectral.md][partial]，旧相位差判据只在两项跨秩控制下成立。[查重与复用](screen.md)记录分组稿、公开仓版本及有关论文的适用范围。

[atlas]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/117-finite-n-thermal-bounce-polynomial-bound.md
[local]: https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0117-finite-n-thermal-bounce-polynomial-bound/source/entry.md
[old]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/input/117-finite-n-thermal-bounce-polynomial-bound.md
[audit]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/finite-n-thermal-ope-admission-audit-2026-10-26.md
[update]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/literature-status-audit-2026-11-15.md
[review]: https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0117-finite-n-thermal-bounce-polynomial-bound/review.toml
[task]: https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/n4-bounce-117/status.toml
[assessment]: https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/n4-bounce-117/review.md
[report]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/output/report.md
[swarm]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/atlas/STATUS.state.md
[partial]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/partial-spectral.md
