# 完整条带的截断 Fourier 变换

日期：2026-10-22。本文处理 bare 完整条带积分，不截取 core 小箱，不固定中心模。得到一个有限域上的精确变换：Weyl 展开的阶乘项合并成逐行截断的离散 Fourier 行列式。进一步把共同中心轴上的截断压缩到显式角部矩阵，并给出该矩阵的全范围 Gaussian 上界。完整积分的 signed 下界仍未闭合；共同中心轴上的估计不代替横向 Fresnel 积分。新推导尚待独立复核。

本结果与 [有限 Fresnel 端点](finite-beta-full-strip-fresnel-endpoint.md)、[完整 core 的 range reduction](finite-beta-core-range-reduction.md)、[精确 cyclic-gap 公式](finite-beta-full-strip-cyclic-gap.md) 互补。实际 \(h/v\) source 的接口仍须遵守 [完整 source transfer](finite-beta-full-strip-source-transfer.md) 中的 rank 依赖。

## 定义

令 \(K\geq1\)，

\[
 Q_K(x)=K\sum_{j=0}^{K-1}x_j^2-
 \left(\sum_{j=0}^{K-1}x_j\right)^2
 =\sum_{j<\ell}(x_j-x_\ell)^2,
\]

\[
 V_K(x)=\prod_{j<\ell}4\sin^2\pi(x_j-x_\ell),
 \qquad
 Z_K=\frac1{K!}\int_{[-1,1]^K}e^{i\pi Q_K(x)}V_K(x)\,dx.
 \tag{1}
\]

所有下述有限域积分都是普通 Lebesgue 积分，不需要 Gaussian regulator。记

\[
 \rho=(0,1,\ldots,K-1),\qquad
 \omega=e^{2\pi i/K},\qquad
 c_K=\exp\left[-\frac{2\pi i}{K}\sum_{j=0}^{K-1}j^2\right],
\]

\[
 F_K=(\omega^{jk})_{0\leq j,k<K}.
 \tag{2}
\]


## 有限域的精确变换

对每个排列 \(\sigma\in S_K\)，定义

\[
 n_{\sigma,j}=\sigma(j)-j.
\]

由于 \(\sum_jn_{\sigma,j}=0\)，完成平方给出

\[
 Q_K(x)+2\sum_jn_{\sigma,j}x_j
 =Q_K\left(x+\frac{n_\sigma}{K}\right)
 -\frac{\|n_\sigma\|^2}{K}.
 \tag{3}
\]

Vandermonde 的两个排列和中，利用 cube 与 \(Q_K\) 的置换对称性，可把一个排列和吸收为 \(K!\)。于是精确地有

\[
 Z_K=\sum_{\sigma\in S_K}\operatorname{sgn}(\sigma)
 e^{-i\pi\|n_\sigma\|^2/K}
 \int_{[-1,1]^K+n_\sigma/K}e^{i\pi Q_K(y)}\,dy.
 \tag{4}
\]

这里各积分域的平移必须保留。把它们换成同一个无限域会删除实际有限条带的边界干涉。

由

\[
 e^{-i\pi\|n_\sigma\|^2/K}
 =c_K\prod_j\omega^{j\sigma(j)},
\]

可将 (4) 的加权 indicator 合并为一个行列式：

\[
 \boxed{
 Z_K=c_K\int_{[-2,2]^K}e^{i\pi Q_K(y)}
 \det\left[
 \omega^{jk}\,\mathbf1_{\{|Ky_j+j-k|\leq K\}}
 \right]_{0\leq j,k<K}\,dy.}
 \tag{5}
\]

在任意固定行 \(j\)，非零列是一个连续区间。由于 indicator 区间在列变量上的长度是 \(2K\)，这一行只能是 full、prefix、suffix 或 empty。公式 (5) 的域是包含真实 support 的固定有限 cube；没有丢弃任何 Weyl 项，也没有中心模补全。

## 中心模的精确消去

令

\[
 H_K=\left\{r\in\mathbb R^K:\sum_jr_j=0\right\},
 \qquad y=r+c\mathbf1.
\]

若 \(d\sigma(r)\) 是 \(H_K\) 上的 Euclidean 测度，则

\[
 dy=\sqrt K\,dc\,d\sigma(r),\qquad Q_K(y)=K\|r\|^2.
\]

定义完整的 signed 中心长度

\[
 \mathcal L_K(r)=
 \sum_{\sigma\in S_K}\operatorname{sgn}(\sigma)
 e^{-i\pi\|n_\sigma\|^2/K}
 \left[2-\operatorname{range}
 \left(r-\frac{n_\sigma}{K}\right)\right]_+,
 \tag{6}
\]

其中 \(\operatorname{range}(v)=\max_jv_j-\min_jv_j\)。那么

\[
 \boxed{
 Z_K=\sqrt K\int_{H_K}e^{i\pi K\|r\|^2}
 \mathcal L_K(r)\,d\sigma(r).}
 \tag{7}
\]

这是紧支撑的普通积分。每个 (6) 中的长度是相应平移 cube 在固定相对坐标 \(r\) 上的真实中心截面长度，因此 (7) 也完全保留中心模。

同时，

\[
 \mathcal L_K(r)=c_K\int_{\mathbb R}
 \det\left[
 \omega^{jk}\mathbf1_{\{|K(r_j+c)+j-k|\leq K\}}
 \right]dc.
 \tag{8}
\]

虽然 (6) 中每个长度非负，带权的 \(\mathcal L_K\) 一般是复数。这一精确 range reduction 本身不是正测度表示。

## 共同中心轴上的角部矩阵

以下只分析 (8) 的 \(r=0\) 截面，用来说明截断的结构，不把它当成 (7) 的积分值。

对 \(1\leq m\leq K\)，令

\[
 F_K^{(m)}(j,k)=
 \begin{cases}
 \omega^{jk},&j-k\leq K-m,\\
 0,&j-k>K-m,
 \end{cases}
 \qquad
 R_{K,m}=\frac{\det F_K^{(m)}}{\det F_K}.
 \tag{9}
\]

当 \((m-1)/K<c<m/K\) 时，(8) 中的矩阵正是 \(F_K^{(m)}\)。当 \(c>1\) 时，不存在非零排列项：每个保留项都要求 \(\sigma(j)-j\geq K(c-1)>0\)，与其和为零矛盾。负半轴通过同时反转行列指标得到相同的行列式。因此

\[
 \boxed{
 \mathcal L_K(0)=c_K\det F_K\,
 \frac2K\sum_{m=1}^{K}R_{K,m}.}
 \tag{10}
\]

\(F_K^{(m)}\) 只删除一个深度 \(m-1\) 的左下三角角部。矩阵行列式引理把其比值进一步压缩为

\[
 R_{K,m}=\det(I_{m-1}-T_{K,m}),
 \tag{11}
\]

\[
 (T_{K,m})_{ab}
 =\frac1K\sum_{r=1}^{m-b-1}\omega^{r(a-b)},
 \qquad 0\leq a,b\leq m-2.
 \tag{12}
\]

约定 \(R_{K,1}=1\)。证明只需使用 \(F_K^{-1}=K^{-1}\overline F_K^T\)：被删除的矩阵仅在前 \(m-1\) 列非零，故其非平凡 determinant lemma 压缩恰为 (12)。

这给出了所有有限 \(K,m\) 的显式表达，不要求 \(m/K\) 趋于零。

## 角部的定量界

逐行 Hadamard 不等式与 \(|\det F_K|=K^{K/2}\) 给出

\[
 |R_{K,m}|
 \leq\prod_{r=1}^{m-1}\left(1-\frac rK\right)^{1/2}
 \leq\exp\left[-\frac{m(m-1)}{4K}\right].
 \tag{13}
\]

因此共同中心轴的 signed 长度满足

\[
 \frac{|\mathcal L_K(0)|}{K^{K/2}}
 \leq\frac2K\sum_{m=1}^{K}
 e^{-m(m-1)/(4K)}
 =O(K^{-1/2}).
 \tag{14}
\]

这是完整角部和的上界，不需要对其相位作假设。

小角部也有明确的非零区间。设

\[
 b_{K,m}^2=
 \frac{(m-1)^2m(2m-1)}{6K^2}.
\]

则

\[
 \|T_{K,m}\|_{\rm HS}\leq b_{K,m},\qquad
 \operatorname{tr}T_{K,m}=\frac{m(m-1)}{2K}.
\]

若 \(b_{K,m}<1\)，沿 \(tT_{K,m}\), \(0\leq t\leq1\)，选取从零出发的 logarithm，就有

\[
 \left|\log R_{K,m}+\frac{m(m-1)}{2K}\right|
 \leq\frac{b_{K,m}^2}{2(1-b_{K,m})}.
 \tag{15}
\]

这是由 \(\log\det(I-T)=-\sum_{n\geq1}\operatorname{tr}T^n/n\) 和 \(|\operatorname{tr}T^n|\leq\|T\|_{\rm HS}^2\|T\|^{n-2}\) 直接得到的。特别地，\(m\leq\sqrt K\) 时 (15) 给出统一的右半平面区间及非零下界。它并不控制余下角部项相对于这一部分的 signed 抵消。

## 尚缺的全局估计

公式 (5) 和 (7) 是完整有限 cube 的精确变换；(10)–(15) 只给出其共同中心轴的代数结构和界。要从这里推出

\[
 |Z_K|\geq e^{-o(K^2)},
\]

仍须控制 (7) 中完整的相对坐标 Fresnel 积分。不能把 \(\mathcal L_K(r)\) 换成 \(\mathcal L_K(0)\)：截断超平面相隔 \(1/K\)，而 Gaussian 的单坐标自然尺度为 \(K^{-1/2}\)，因此大量截断面处于同一 Fresnel 尺度内。

实际 \(h/v\) source 也不能直接乘入 (5) 的单一行列式。完成平方后，第 \(\sigma\) 项的 source 是原 source 在 \(y-n_\sigma/K\) 的值；这些值一般依赖排列。可以保留这一完整加权和，或使用既有 source moment operator，但 bare 行列式的非零性即使得到证明，也仍需一个控制实际 source 的全局 signed 转移论证。

本文未声称新的 bare 全积分下界、实际 full-strip 下界或全 index 的不抵消结论。
