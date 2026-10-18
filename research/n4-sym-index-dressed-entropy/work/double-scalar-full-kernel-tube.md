# Full scalar kernel in a cubic tube

Date: 2026-10-18. Two direct estimates preserve every numerator zero of a complete scalar block and put only a linear power of the small radial regulator in its norm. The first works in a narrow complex tube about a cubic phase; the second allows unequal exterior radii on the exact cubic rays. Neither estimates the current left after the external Vandermondes have already been consumed by the two retained-core Cauchy determinants. That reassembly, and the treatment of polar side pieces, remain open.

Write

$$
Q_{t,u}(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},\qquad c(t,u)=\frac{1-tu}{(1-t)(1-u)},
$$

and $K_m(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j)$. All statements below concern this entire $m$-point kernel, including its Haar zeros. Their direct use therefore requires $m=O(D)$ exceptional physical slots to have been grouped into exactly this kernel before zeros are allocated elsewhere.

## Determinant estimate

Put $v=(tu)^{-1}$ and $M=m(m-1)/2$. The ordinary Cauchy determinant gives the exact identity

$$
\boxed{
K_m(Z)=(1-t)^m t^{-M}(tu)^{2M}
\det_{i,j}\frac{1}{1-tz_i/z_j}
\prod_{i\ne j}\frac{1-vz_i/z_j}{1-uz_i/z_j}.
}
\tag{1}
$$

Indeed, the determinant accounts for $(1-z)(1-z^{-1})/((1-tz)(1-t/z))$ for each pair, while $(1-tu z)(1-tu/z)=(tu)^2(1-vz)(1-v/z)$ accounts for the rest.

Suppose a product of circular contours satisfies

$$
|z_i/z_j|\le e^A,\qquad |1-tz_i/z_j|,\ |1-uz_i/z_j|\ge c_0\delta,
\qquad |u-v|\le C_0\delta.
\tag{2}
$$

Each ratio in (1) is at most $1+C_0e^A/c_0$ in modulus. Hadamard bounds the determinant by $m^{m/2}(c_0\delta)^{-m}$. If $t,u$ stay in a fixed small neighborhood of a primitive cubic root $\omega$, all remaining scalar prefactors are bounded by $\exp(C_A m^2)$. Consequently

$$
\boxed{|c(t,u)^mK_m(Z)|\le \exp(C_A m^2)m^{m/2}\delta^{-m}.}
\tag{3}
$$

For $m=O(D)$ and $\delta\asymp N^{-2}$, this is $\exp[O(D^2)+O(D\log N)]$. The proof applies to guarded circular products in an annular current with their existing coefficient mass. It does not bound a radial side crossing a pole.

On equal unit circles, (2) holds when both radial gaps are comparable to $\delta$ and $t,u$ are within $O(\delta)$ of $\omega$. The mismatch condition is essential to this proof: a fixed chemical-phase neighborhood of $\omega$ does not satisfy it as $\delta\to0$.

## Exact cubic ray

Let

$$
t=\omega e^{\eta_t},\qquad u=\omega e^{\eta_u},\qquad \eta_t,\eta_u>0,
$$

put $a=e^{-\eta_t}$, $b=e^{-\eta_u}$, and suppose $\varepsilon=\min(1-a,1-b)\le1/2$. Simultaneous inversion leaves $Q$ unchanged. On $|z|=1$, define

$$
D_c(z)=|1-c\omega z|\,|1-c\omega^2z|.
$$

Then

$$
|Q_{t,u}(z)|=|1-z|^2\frac{D_{ab}(z)}{D_a(z)D_b(z)}.
\tag{4}
$$

Its logarithmic Fourier coefficient is

$$
A_k=\operatorname{Re}[(1-a^k\omega^{2k})(1-b^k\omega^{2k})]
=\begin{cases}
(1-a^k)(1-b^k),&3\mid k,\\
1+\tfrac12(a^k+b^k-(ab)^k),&3\nmid k.
\end{cases}
\tag{5}
$$

Thus $0\le A_k\le2$. To handle the Haar zero without a nonuniform Fourier boundary limit, set $r=1-\varepsilon$ and use the positive function

$$
Q_r(z)=|1-rz|^2\frac{D_{rab}(z)}{D_{ra}(z)D_{rb}(z)}.
$$

For $0\le c\le1$ and $|z|=1$,

$$
\frac{|1-cz|}{|1-rcz|}\le r^{-1/2}.
$$

For $c=a,b$, the reverse ratio is at most $1+(1-r)/(1-c)\le2$. Applying these comparisons to (4) gives $|Q_{t,u}(z)|\le16r^{-2}Q_r(z)\le64Q_r(z)$. The absolutely convergent Fourier series is

$$
\log Q_r(e^{i\theta})=-2\sum_{k\ge1}\frac{A_k r^k}{k}\cos(k\theta).
$$

Writing $p_k(Z)=\sum_j z_j^k$ on the unit torus therefore yields

$$
\begin{aligned}
\log|K_m(Z)|
&\le M\log64-\sum_{k\ge1}\frac{A_k r^k}{k}(|p_k(Z)|^2-m)\\
&\le M\log64+2m\log(1/\varepsilon).
\end{aligned}
$$

Hence, with a uniform constant for small positive $\eta_t,\eta_u$,

$$
\boxed{|c(t,u)^mK_m(Z)|\le \exp(Cm^2)\varepsilon^{-2m}.}
\tag{6}
$$

This gives the same desired scale when the smaller radial gap is of order $N^{-2}$, without requiring comparable gaps. Positivity in (5) uses the exact cubic phases. No extension to a fixed phase neighborhood follows from this argument.

## Current limitation

The inherited current in [double-scalar-inner-wall-current.md](double-scalar-inner-wall-current.md) contains complete Leray operators, angular side pieces, and inverse Young attachments. Its core extraction also spends external Haar factors inside two Cauchy determinants. Equations (3) and (6) cannot be multiplied onto those expressions unless an exact identity restores a full $K_m$ block without counting any zero twice. They provide a usable estimate for such a restored block, but do not supply the restoration or the uniform general-phase current norm.
