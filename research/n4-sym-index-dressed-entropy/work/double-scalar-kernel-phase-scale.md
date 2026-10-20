# Phase scale of the complete scalar kernel

Date: 2026-10-20. The narrow cubic tube in [double-scalar-full-kernel-tube.md](double-scalar-full-kernel-tube.md) has an optimal order of phase width for a full-torus absolute kernel estimate. Four orbit clusters, balanced among the three limiting cubic phases, give a lower bound with quadratic loss $m^2\log(\sigma/\eta)$ whenever the common chemical phase drift $\sigma$ exceeds the radial regulator $\eta$. A direct determinant bound gives the same scale from above, up to absolute constants. This strengthens the fixed-phase total-variation obstruction in [double-scalar-exterior.md](double-scalar-exterior.md): the bad phase can approach the exact cubic point as the regulator tends to zero. The result concerns the complete kernel with all Haar zeros retained. It does not determine the signed current or its action on a holomorphic source.

## Parameter and norm

Let

$$
Q_{t,u}(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)},
$$

and $K_m(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j)$. Set

$$
\psi=\frac{2\pi}{3}+\sigma,\qquad
t=e^{\eta+i\psi},\qquad u=e^{2\eta+i\psi},\qquad
0<\eta\le c_0\sigma,\quad 0<\sigma\le\sigma_0,
\tag{1}
$$

where $c_0,\sigma_0$ are sufficiently small fixed constants. The distinct radial exponents show that the conclusion does not require $t=u$. The same proof works with any two fixed positive radial exponents in a compact set. Simultaneous inversion preserves $Q$ and the modulus of $c$, so the statement also has an interior-radii version near the conjugate cubic phase.

Define the normalized torus total variation

$$
\mathcal V_m(t,u)=\frac1{m!}\int_{\mathbb T^m}|c(t,u)^mK_m(Z)|\prod_{j=1}^m\frac{d\theta_j}{2\pi}.
\tag{2}
$$

There is a constant $C$, independent of $\eta,\sigma,m$, such that, for $m=6n$,

$$
\boxed{
e^{-Cm^2}\left(\frac\sigma\eta\right)^{m^2/18}
\le\mathcal V_m(t,u)
\le e^{Cm^2}\eta^{-m}\left(1+\frac\sigma\eta\right)^{m(m-1)}.
}
\tag{3}
$$

The upper bound holds at every rank. The lower-bound construction also supplies a point $Z\in\mathbb T^m$ satisfying

$$
\boxed{
|c(t,u)^mK_m(Z)|\ge e^{-Cm^2}\eta^{-m}\left(\frac\sigma\eta\right)^{m^2/18}.
}
\tag{4}
$$

## Determinant upper bound

Use the exact identity from the full-kernel note, with $v=(tu)^{-1}$ and $M=\binom m2$:

$$
K_m(Z)=(1-t)^m t^{-M}(tu)^{2M}
\det_{i,j}\frac1{1-tz_i/z_j}
\prod_{i\ne j}\frac{1-vz_i/z_j}{1-uz_i/z_j}.
\tag{5}
$$

On the unit torus, every $t$ denominator has modulus at least $e^\eta-1\ge\eta$, and every $u$ denominator has modulus at least $e^{2\eta}-1\ge2\eta$. Furthermore,

$$
|u-v|\le C(\eta+\sigma),\qquad
\left|\frac{1-vz}{1-uz}\right|
\le1+\frac{|u-v|}{|1-uz|}
\le C\left(1+\frac\sigma\eta\right).
\tag{6}
$$

Hadamard gives $m^{m/2}\eta^{-m}$ for the determinant. All scalar prefactors in (5), including $c^m$, cost at most $e^{Cm^2}$. Absorb $m^{m/2}$ into that bound. The resulting pointwise inequality proves the upper bound in (3), since the normalized torus measure has mass $1/m!\le1$.

## Balanced four-cluster lower bound

Put four clusters at the phases $r\psi$, $r=0,1,2,3$, with occupancies

$$
(k_0,k_1,k_2,k_3)=(n,2n,2n,n),\qquad m=6n.
\tag{7}
$$

Write each point in cluster $r$ as $e^{i(r\psi+\eta y)}$, with $0\le y\le1$. For a pair of points, let $h$ be the difference of their offsets. Uniformly for $|h|\le1$ and the parameter region (1), direct factor comparison gives

$$
\begin{array}{c|c|c}
\text{cluster gap}&\text{pair scale of }|Q|&\text{number of cross pairs}\\\hline
0&\eta^2|h|^2&\sum_r\binom{k_r}{2}=5n^2-3n\\
1&\sigma\eta^{-2}&k_0k_1+k_1k_2+k_2k_3=8n^2\\
2&\eta\sigma^{-2}&k_0k_2+k_1k_3=4n^2\\
3&\sigma^2&k_0k_3=n^2.
\end{array}
\tag{8}
$$

Here “scale” means bounded above and below by fixed positive multiples, except that the gap-zero expression vanishes when $h=0$. The reasons for the nontrivial powers are explicit. At gap one, the two scalar denominators are of order $\eta$, while one mixed numerator has phase $3\psi$ and is of order $\sigma$. At gap two, one mixed numerator is of order $\eta$, while the two scalar denominators with phase $3\psi$ have size $\sigma$. At gap three, the two Haar factors have size $\sigma$ each, and all other factors stay bounded away from zero. All remaining factors in the first three rows are uniformly separated from zero. The radial coefficients $1,2,3$ in (1) ensure that small radial factors have a uniform lower bound of the indicated order even when offsets coincide.

For each cluster of size $k$, restrict its ordered offset $y_j$ to

$$
\frac{j-1}{k}+\frac1{4k}\le y_j\le\frac{j-1}{k}+\frac1{2k},
\qquad 1\le j\le k.
\tag{9}
$$

These intervals have width $1/(4k)$, and every pair satisfies $|y_i-y_j|\ge3|i-j|/(4k)$. The elementary Vandermonde estimate

$$
\prod_{i<j}\left(\frac{j-i}{k}\right)^2\ge e^{-Ck^2}
\tag{10}
$$

therefore controls all gap-zero offset factors without a quadratic $\log m$ loss. Multiplying the four rows of (8) gives, throughout this product set,

$$
\begin{aligned}
|c^mK_m|
&\ge e^{-Cm^2}
\eta^{10n^2-6n}
(\sigma\eta^{-2})^{8n^2}
(\eta\sigma^{-2})^{4n^2}
(\sigma^2)^{n^2}\\
&=e^{-Cm^2}\eta^{-6n}\left(\frac\sigma\eta\right)^{2n^2}.
\end{aligned}
\tag{11}
$$

The factor $c$ has uniformly positive bounded modulus in (1). Thus (11) proves (4). The product set in (9) has angular volume

$$
\eta^m\prod_{r=0}^3(8\pi k_r)^{-k_r}
\ge\eta^m e^{-Cm\log(m+1)}.
\tag{12}
$$

Integrate (11), include $1/m!$, and absorb both logarithmic-rank losses into $e^{-Cm^2}$. This proves the lower bound in (3).

The balancing in (7) is essential to this sharpened scale. As $\sigma\to0$, clusters zero and three approach the same cubic phase. The total occupancies of the three limiting phase groups are $(2n,2n,2n)$. This removes the extra positive power of $\sigma$ that occurs in the three-cluster construction with occupancies $(n,2n,n)$. The latter construction by itself gives only $(\sigma^2/\eta)^{n^2}$ after integration when its fixed-phase constants are tracked.

## Consequence for a shrinking phase tube

Suppose one seeks a bound

$$
\mathcal V_m(t,u)\le \exp(C_1m^2)\eta^{-C_2m}
\tag{13}
$$

uniformly in the rank and in a shrinking common-phase neighborhood, with $C_1,C_2$ independent of the regulator. For any path with $\sigma(\eta)/\eta\to\infty$, (3) contradicts (13) after first making the ratio sufficiently large and then taking $m$ sufficiently large compared with $\log(1/\eta)/\log(\sigma/\eta)$. Thus a phase width $O(\eta)$ is necessary for this uniform absolute-norm statement; the determinant estimate supplies that order of width.

For the concrete polynomial choice $\eta=N^{-2}$ and $\sigma=\eta^a$, $0<a<1$, the lower bound reads

$$
\log\mathcal V_m(t,u)\ge\frac{1-a}{9}m^2\log N-Cm^2.
\tag{14}
$$

This displays the prohibited quadratic regulator logarithm even though the chemical phase tends to the cubic point. It concerns allowed ranks $m=6n$; comparison with a target linear loss $O(m\log N)$ requires growing $m$, as the formulas explicitly show.

This conclusion does not prohibit a signed current estimate, a regrouping with retained-core zeros, or a contour that preserves cancellations without estimating the full torus total variation. It does show that replacing those operations by the absolute norm of a complete scalar block cannot be extended from an $O(\eta)$ tube to a parametrically wider common-phase tube at the same cost.
