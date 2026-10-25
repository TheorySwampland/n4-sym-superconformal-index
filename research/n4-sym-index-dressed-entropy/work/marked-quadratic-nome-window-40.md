# A quadratic nome window for every marked order

Date: 2026-10-25. Batch 40, based on commit `60401a4`. The exploration entry was reread in full. A uniform coefficient majorant now sums a nome-excess window whose width is quadratic in the marked order. At the physical nome, all coefficients through excess $r^2/100+rN/30$ have an entire mark sum and decay exponentially in the gauge rank. This replaces the fixed-excess statement of batch 39 by a window growing on the same quadratic scale as the onset. The complementary excess remains uncontrolled. The derivation and exact scalar certificate await separate review.

## Result

Retain the complete one-nome source of [batch 39](marked-one-nome-layer-39.md):

$$
x=\omega^2p^{17},\qquad q=p^{50},\qquad \omega=e^{2\pi i/3},
\qquad b_m=m^2+17Nm.
\tag{1}
$$

For every fixed $N,m\ge1$, write the complete original sector and the complete marked coefficient as

$$
G_N^{(m)}(p)=p^{b_m}\sum_{K\ge0}g_{N,m,K}p^K,
\qquad
a_{N,r}(p)=p^{b_r}\sum_{K\ge0}c_{N,r,K}p^K.
\tag{2}
$$

These are convergent Taylor expansions on $|p|<1$. The exact onsets and the finite binomial identity relating them were proved in batch 39. At the physical point,

$$
p_*=e^{-13/170-5\pi i/102},\qquad s=|p_*|=e^{-13/170}.
$$

Define the integer window

$$
L_{N,m}=\left\lfloor\frac{m^2}{100}+\frac{mN}{30}\right\rfloor.
\tag{3}
$$

Then the original sectors obey the joint estimate

$$
\boxed{
s^{b_m}\sum_{K=0}^{L_{N,m}}|g_{N,m,K}|s^K
\le\exp\left(-\frac{m^2}{125}-\frac{mN}{120}\right).
}
\tag{4}
$$

It controls the absolute sum of coefficients in this window after the exact unitary and character contraction. It is not an absolute bound on the unintegrated circular contour density.

For the marked coefficient, put

$$
a^{\mathrm{win}}_{N,r}(p_*)
=p_*^{b_r}\sum_{K=0}^{L_{N,r}}c_{N,r,K}p_*^K.
\tag{5}
$$

For every finite $U\ge0$,

$$
\boxed{
\sum_{r\ge1}U^r|a^{\mathrm{win}}_{N,r}(p_*)|
\le\sum_{m\ge1}
e^{-m^2/125-mN/120}\bigl[(1+U)^m-1\bigr]<\infty.
}
\tag{6}
$$

Thus the whole window, including arbitrarily large marked orders, defines an entire function of the mark $u$. Its nonconstant part is $O_U(e^{-N/120})$. The physical constant coefficient $a_{N,0}=R_N$ is not estimated by this assertion.

## Cauchy contraction before the bound

Use the exact pure-vector double-unitary sector formula from [batch 35](global-fredholm-pure-vector-subtraction-35.md). Its prefactor is $p^{m^2}\rho^{mN}$, its insertion is $\det(VU^{-1})^N$, and its remaining factors are

$$
W_{m,p}(U)W_{m,p}(V),\qquad
\prod_{i,j}\frac{(1-\rho v_j/(pu_i))(1-p\rho v_j/u_i)}{(1-\rho v_j/u_i)^2},
\qquad E_\delta(U,V;\rho),
\tag{7}
$$

with

$$
\delta_k=(1-p^k)
\left[\frac{1-p^{50k}}{(1-\omega^{2k}p^{17k})^3}-1\right].
\tag{8}
$$

The leading negative-charge factor in $E_\delta$ is

$$
\mathscr C_3(v;U,V)
=\exp\sum_{k\ge1}\frac{3v^k}{k}
\operatorname{Tr}U^k\operatorname{Tr}V^{-k},
\qquad v=\omega^2p^{17}/\rho.
\tag{9}
$$

The degree-$d$ coefficient of (9), in the two Schur bases, is the compression to partitions of length at most $m$ of

$$
T_3p_\mu=3^{\ell(\mu)}p_\mu
\quad\text{on }\Lambda_d,
\qquad \|T_3|_{\Lambda_d}\|\le3^d.
\tag{10}
$$

The norm is the ordinary positive Hall norm, in which both Schur functions and normalized power sums are orthonormal. Equation (10) is exact, because $\ell(\mu)\le d$. Compression does not increase this norm.

For Laurent trace words $F(U),H(V)$ of the required central degrees, Bessel's inequality in each unitary group therefore gives

$$
\left|\int_{U(m)^2}F(U)H(V)[v^d]\mathscr C_3(v;U,V)\,dU\,dV\right|
\le3^d\|F\|_{L^2(U(m))}\|H\|_{L^2(U(m))}.
\tag{11}
$$

Only the polynomial Schur component of each Laurent word is paired, so the same bound applies when the word has negative powers. Determinant factors have modulus one. Each additional trace factor has modulus at most $m$, hence each paired insertion from (7) costs at most $m^2$. This is the step that avoids the much larger fixed-excess dimension estimate of batch 39: the entire homogeneous character contraction is bounded at once.

## Uniform excess majorant

For $0<t<1$, define the positive scalar series

$$
D(t)=(1+t)\left[\frac{1+t^{50}}{(1-t^{17})^3}-1\right],
\qquad B(t)=D(t)-3t^{17}.
\tag{12}
$$

The absolute Taylor coefficients of mode $\delta_k$ are bounded by those of $D(t^k)$. After its leading term $3\omega^{2k}p^{17k}$ is removed, the remainder is bounded by $B(t^k)$. Both scalar series have nonnegative coefficients, and $B(t)=3t^{18}+O(t^{34})$.

Set

$$
\begin{aligned}
F(t)={}&2\sum_{k\ge1}\frac{t^k+D(t^k)}k
+\sum_{k\ge1}\frac{B(t^k)}{k(3t^{17})^k}\\
&+\sum_{k\ge1}\frac{(3t^{16})^k+2(3t^{17})^k+(3t^{18})^k}{k}
+\sum_{k\ge1}\frac{(3t^{17})^kD(t^k)}k.
\end{aligned}
\tag{13}
$$

This converges for $0<t<3^{-1/16}$. Its apparent negative powers are removed by the factor $t^{18k}$ in $B(t^k)$.

The complete joint coefficient estimate is

$$
\boxed{
\sum_{K\ge0}|g_{N,m,K}|t^K
\le3^{mN}\exp\bigl[m^2F(t)\bigr]
\qquad(0<t<3^{-1/16}).
}
\tag{14}
$$

Here the sum includes every excess degree and every physical source mode. The small auxiliary radius $t$ is used to bound Taylor coefficients; it does not replace the physical nome in (4).

To prove (14), expand the factors outside (9) in paired trace insertions. Let their net positive central charge be $Q$ in the $V$ species. The central integral forces (9) to have degree $d=mN+Q\ge0$. Its contribution in (11) is bounded by

$$
3^{mN}3^Q|p|^{17mN+17Q}\rho^{-mN-Q}.
\tag{15}
$$

The powers of $\rho$ cancel those of the insertion and the external trace words. Removing the exact baseline $p^{b_m}$ leaves the following scalar costs:

* The two $W$ factors contribute $2\sum t^k/k$.
* The two charge-zero residual factors contribute $2\sum D(t^k)/k$.
* A negative-charge residual correction of mode $k$ reduces $d$ by $k$. Its cost is $B(t^k)/(3t^{17})^k$.
* A positive-charge residual insertion increases $d$ by $k$. Its cost is $(3t^{17})^kD(t^k)$.
* The logarithm of the cross factor in (7) has coefficient $2-p^k-p^{-k}$ and positive central charge $k$. After compensation by (9), its absolute cost is $(3t^{16})^k+2(3t^{17})^k+(3t^{18})^k$.

Every such insertion costs at most $m^2$ by (11), and its exponential expansion supplies its factorial denominator. Summing these nonnegative bounds gives (13)–(14). Terms that would force $d<0$ have zero projection; including their nonnegative scalar bounds only enlarges the estimate.

The cross logarithm here is used as a formal series in positive central degree. It is not asserted to converge as a series in $p^{-1}$ on the small nome circle. After central compensation, each positive charge $k$ costs at least $16k$ nome degrees. Consequently every prescribed excess coefficient uses finitely many such terms. Equivalently, one can expand the finite polynomial numerator of (7) first and then apply the same majorant. This justifies the charge regrading without an infinite Laurent interchange.

## Physical window certificate

For $0<t\le1/100$, elementary positive-series bounds give

$$
D(t)\le4t^{17},\qquad
B(t)\le3t^{18}+8t^{34},
$$

$$
\boxed{
F(t)\le-2\log(1-t)-3\log(1-t/3)+5t^{16}.
}
\tag{16}
$$

For example, after the two displayed logarithms are removed, the remaining terms of (13) are at most

$$
4t^{16}+19t^{17}+4t^{18}+13t^{34}<5t^{16}.
$$

At $t_0=1/300$, use $-\log(1-y)\le y/(1-y)$ to obtain the rational bound

$$
F(t_0)\le\frac2{299}+\frac3{899}+\frac5{300^{16}}
=\frac{2695}{268801}+\frac5{300^{16}}
<\frac{101}{10000}.
\tag{17}
$$

The [exact certificate](marked_layer_window_certificate_40.py) checks (16)–(17), $\log300<23/4$, and $\log3<11/10$ using rational arithmetic and finite positive exponential sums. Its [output](marked-layer-window-certificate-40.json) records the margins.

Since $s/t_0<300$ and $L_{N,m}\le m^2/100+mN/30$, equation (14) gives

$$
\begin{aligned}
\log\left(s^{b_m}\sum_{K\le L_{N,m}}|g_{N,m,K}|s^K\right)
\le{}&m^2\left[-\frac{13}{170}+F(t_0)+\frac{\log300}{100}\right]\\
&+mN\left[-\frac{13}{10}+\log3+\frac{\log300}{30}\right]\\
<{}&-\frac{m^2}{125}-\frac{mN}{120}.
\end{aligned}
\tag{18}
$$

This proves (4), including both unbounded ranks. If only the smaller window $K\le\lfloor m^2/100\rfloor$ is retained, the stronger linear-rank factor remains explicit:

$$
s^{b_m}\sum_{K\le m^2/100}|g_{N,m,K}|s^K
\le e^{-m^2/125}\bigl(3e^{-13/10}\bigr)^{mN}.
\tag{19}
$$

No numerical gauge-rank experiment or finite-mode approximation enters these statements.

## Transfer to the physical marked coefficient

Set $D_r=b_r+L_{N,r}$. The exact finite binomial identity of batch 39 says

$$
a^{\mathrm{win}}_{N,r}(p_*)
=(-1)^r\sum_{\substack{m\ge r\\b_m\le D_r}}
\binom mr\,(T_{D_r}G_N^{(m)})(p_*).
\tag{20}
$$

For every term in (20), its remaining excess is

$$
D_r-b_m\le L_{N,r}\le L_{N,m},
$$

because $m\ge r$ and $b_m\ge b_r$. Thus (4) applies to each Taylor polynomial in (20). Taking its finite triangle inequality, multiplying by $U^r$, and then summing the resulting nonnegative majorants gives

$$
\begin{aligned}
\sum_{r\ge1}U^r|a^{\mathrm{win}}_{N,r}(p_*)|
&\le\sum_{m\ge1}e^{-m^2/125-mN/120}
\sum_{r=1}^m\binom mr U^r\\
&=\sum_{m\ge1}e^{-m^2/125-mN/120}\bigl[(1+U)^m-1\bigr],
\end{aligned}
$$

which proves (6). This interchange is an interchange of explicit nonnegative convergent bounds, not of the unresolved infinite physical sector expansion.

## Exact reduction of the remaining gap

At the physical nome, define the complementary coefficient

$$
a^{\mathrm{tail}}_{N,r}(p_*)
=a_{N,r}(p_*)-a^{\mathrm{win}}_{N,r}(p_*)
=p_*^{b_r}\sum_{K>L_{N,r}}c_{N,r,K}p_*^K.
\tag{21}
$$

The $K$ sum in (21) converges for each fixed $r$, because each complete marked coefficient is holomorphic on the nome unit disk. Equation (6) implies

$$
\limsup_{r\to\infty}|a^{\mathrm{win}}_{N,r}(p_*)|^{1/r}=0.
$$

Therefore the original marked series and its tail in (21) have exactly the same radius of convergence in $u$, including the possibilities zero or infinity. This is a reduction of the physical mark question to excess beyond $r^2/100+rN/30$, not merely a collection of fixed-excess checks.

The estimate (14) does not settle that tail. At the physical radius its simple scalar majorant is too large to overcome the quadratic prefactor; the positive $W$ contribution alone is $-2\log(1-s)>13/170$. Further progress must retain more cancellation when the pure-vector factors and the residual source are combined, or control the complementary large-excess region by another signed method. No physical mark radius, full-sector summability, confinement statement, or entropy equality follows from the window theorem.

The scalar certificate can be reproduced with

```sh
uv run python research/n4-sym-index-dressed-entropy/work/marked_layer_window_certificate_40.py
```
