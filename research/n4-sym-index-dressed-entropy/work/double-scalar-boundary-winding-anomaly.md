# Boundary winding anomaly

Date: 2026-10-23. The paired gamma function has an exact radial quadratic term after two nome folds. For a complete Young boundary character, its zeroth and first moments vanish, so this term reduces to an extensive scalar contribution independent of the heights and anchor positions. The remaining winding count is bounded by the diagram area and its boundary size, rather than by area times maximum height.

This gives a conditional bound for the **full** captured-alphabet/continuing-variable multiplication operator at arbitrary height. It also gives an unconditional averaged logarithmic estimate. Neither is yet a norm for the completed Abel current: the conditional bound requires a common folded pole guard, while an averaged logarithm does not bound a signed period or an absolute integral. The theta contact current, internal transition weights, original marked trace, and remaining Abel operation still have to be estimated together. The deduction awaits independent review.

The exact source and boundary state are those of [boundary-state renewal](double-scalar-boundary-state-renewal.md). The individual-row specializations and their remaining contact problem are [successive nome layer](double-scalar-nome-layer-row.md). The gamma shift equation used below is also equation (2.19) of [Spiridonov, *Essays on the theory of elliptic hypergeometric functions*](https://archive.mpim-bonn.mpg.de/633/1/preprint_2008_56.pdf).

## Paired radial fold

Keep generic nomes \(p,q\) with \(0<|p|,|q|<1\), and set

$$
a=tu,\qquad w=pq/a,\qquad
\beta_p=-\log|p|,\quad \beta_q=-\log|q|,\quad
\beta_w=-\log|w|=\beta_p+\beta_q+\log|a|.
\tag{1}
$$

The physical source has \(\beta_w>0\). Put

$$
H_a(z)=\Gamma_e(z;p,q)\Gamma_e(a/z;p,q),\qquad
Q(R)=-\frac{\beta_w}{2\beta_p\beta_q}R^2.
\tag{2}
$$

For \(R=\log|z|\), choose

$$
m=\left\lfloor\frac R{\beta_p}\right\rfloor,\qquad
x=p^m z,\qquad r=\log|x|=R-m\beta_p\in[0,\beta_p).
\tag{3}
$$

For every integer \(j\), define

$$
y_j=p^j/x,\qquad
n_j=\left\lfloor\frac{-j\beta_p-r}{\beta_q}\right\rfloor,\qquad
f_j=\frac{-j\beta_p-r}{\beta_q}-n_j\in[0,1),\qquad
\xi_j=q^{n_j}y_j.
\tag{4}
$$

Thus \(1\le|\xi_j|<|q|^{-1}\), independently of \(j\). An oriented sum means

$$
\sum_{j=0}^{m-1}{}^{\!*}g_j=
\begin{cases}
\sum_{j=0}^{m-1}g_j,&m>0,\\
0,&m=0,\\
-\sum_{j=m}^{-1}g_j,&m<0.
\end{cases}
\tag{5}
$$

The exact real logarithmic normal form is

$$
\boxed{
\log|H_a(z)|
=Q(R)+d(x)+\sum_{j=0}^{m-1}{}^{\!*}\epsilon_j,
}
\tag{6}
$$

where

$$
d(x)=\log|H_a(x)|-Q(r),
\tag{7}
$$

$$
\epsilon_j=
\beta_p\!\left(\frac{\beta_w}{2\beta_q}-1\right)
-(\log|a|+\beta_p)f_j
+\log\left|\frac{\theta(a\xi_j;q)}{\theta(p\xi_j;q)}\right|.
\tag{8}
$$

Equations (6)–(8) apply away from zero and pole divisors; their multiplicative antecedent is a meromorphic identity. They do not perform a contour deformation.

To verify the formula, write

$$
H_a(p^{-j}x)=H_a(x)\Theta_j(x,a/x).
$$

The gamma functional equation and theta inversion give

$$
\frac{\Theta_{j+1}}{\Theta_j}
=\frac{\theta(p^ja/x;q)}{\theta(p^{-j-1}x;q)}
=-p^{j+1}x^{-1}
\frac{\theta(ay_j;q)}{\theta(py_j;q)}.
\tag{9}
$$

For integer \(n_j\), theta quasi-periodicity gives exactly

$$
\frac{\theta(ay_j;q)}{\theta(py_j;q)}
=\left(\frac ap\right)^{n_j}
\frac{\theta(a\xi_j;q)}{\theta(p\xi_j;q)}.
\tag{10}
$$

The logarithm of (9) is therefore

$$
-\frac{\beta_w}{\beta_q}(r+j\beta_p)-\beta_p
-(\log|a|+\beta_p)f_j
+\log\left|\frac{\theta(a\xi_j;q)}{\theta(p\xi_j;q)}\right|.
\tag{11}
$$

Subtract \(Q(r+(j+1)\beta_p)-Q(r+j\beta_p)\) to obtain (8), and telescope in either direction. In particular, the apparent quadratic winding growth of each paired gamma is explicit; no estimate of separate gamma factors is needed.

## Uniform guarded estimate

Suppose the folded arguments used in (3)–(4) obey

$$
M_0^{-1}\le |H_a(x)|\le M_0,\qquad
\eta\le |\theta(a\xi_j;q)|,|\theta(p\xi_j;q)|\le M_1
\tag{12}
$$

with common \(M_0,M_1<\infty\) and \(\eta>0\). The upper theta bound is automatic on the fixed annulus for parameters in a compact set. The lower bound and the two-sided compact gamma bound are substantive pole/zero guards.

It follows directly from (6)–(8) that

$$
\boxed{
\left|\log|H_a(z)|-Q(\log|z|)\right|
\le C_0+C_1|m|,
}
\tag{13}
$$

where, for example,

$$
C_0=\log M_0+\frac{|\beta_w|\beta_p}{2\beta_q},\qquad
C_1=\left|\beta_p\!\left(\frac{\beta_w}{2\beta_q}-1\right)\right|
+|\log|a|+\beta_p|+\log(M_1/\eta).
\tag{14}
$$

The constants do not depend on \(m\) or \(z\). The guard must hold for every actual intermediate theta argument; guarding only the endpoint gamma argument is insufficient.

## Complete Young boundary

Let \(S\) consist of positive Young diagrams at original anchors \(v_c\). Let \(n=|S|\), let \(s\) be the number of nonempty diagrams, and retain the complete signed character

$$
\mathcal E_S=(1-t)(1-u)\sum_{x\in S}x
=\sum_\nu e_\nu\nu,\qquad
b=\sum_\nu|e_\nu|.
\tag{15}
$$

At a generic specialization, \(b\) counts the signed reduced boundary terms; combining coincident monomials only decreases the estimates below. The actual interaction with one continuing physical slot \(z\) is

$$
\mathfrak S_{\mathcal E_S}(z)
=\prod_\nu H_a(\nu/z)^{-e_\nu}.
\tag{16}
$$

This is the complete elliptic interaction, including the regular source already absorbed into the physical kernel. It contains every old and newly created provider.

Write \(\delta_t=\log|t|\), \(\delta_u=\log|u|\), and \(R_\nu=\log|\nu/z|\). Each box contributes the four signed radial logs \(R,R+\delta_t,R+\delta_u,R+\delta_t+\delta_u\). Consequently

$$
\sum_\nu e_\nu=0,\qquad
\sum_\nu e_\nu R_\nu=0,\qquad
\boxed{\sum_\nu e_\nu R_\nu^2=2n\delta_t\delta_u.}
\tag{17}
$$

The identities are independent of \(z\), the anchor positions, and the diagram heights. Applying (13) only after forming the signed boundary gives

$$
\boxed{
\left|
\log|\mathfrak S_{\mathcal E_S}(z)|
-\frac{\beta_w}{\beta_p\beta_q}n\delta_t\delta_u
\right|
\le C_0b+C_1\sum_\nu|e_\nu||m_\nu|,
}
\tag{18}
$$

where \(m_\nu=\lfloor R_\nu/\beta_p\rfloor\). There is no quadratic-height anomaly left in the complete boundary product. The signed scalar term in (18) is positive in the outer/outer chamber and negative in the outer/inner chamber when \(\beta_w>0\).

## Weighted boundary size

At one anchor, let the distinct row lengths be \(L_1>\cdots>L_k>0\), with plateau endpoints \(0=h_0<h_1<\cdots<h_k=h\). The boundary consists of \(1-u^h\) and the \(k\) differences

$$
-t^{L_i}u^{h_{i-1}}+t^{L_i}u^{h_i}.
\tag{19}
$$

Its absolute \(t\)-coordinate sum is \(2\sum_iL_i\le2|\lambda|\). Its absolute \(u\)-coordinate sum is \(2\sum_i h_i\le2|\lambda|\), because

$$
\sum_i h_i
=\sum_i(h_i-h_{i-1})(k-i+1)
\le\sum_i(h_i-h_{i-1})L_i=|\lambda|.
\tag{20}
$$

Thus, if \(R_*\) bounds \(|\log|v_c/z||\) for the actual anchors and continuing slot,

$$
\sum_\nu|e_\nu||R_\nu|
\le bR_*+2n(|\delta_t|+|\delta_u|),
\tag{21}
$$

and hence

$$
\boxed{
\sum_\nu|e_\nu||m_\nu|
\le b\left(1+\frac{R_*}{\beta_p}\right)
+\frac{2n(|\delta_t|+|\delta_u|)}{\beta_p}.
}
\tag{22}
$$

The familiar boundary count also gives

$$
b\le2s+2\sqrt{2sn}.
\tag{23}
$$

A single long axis has \(b=4\), and a dense staircase has \(b=O(\sqrt n)\); both obey (22). Maximum height never enters separately. If only nontrivial active diagrams are included, their total added deficit \(d\) satisfies \(s\le d\), \(n=s+d\le2d\), and \(b\le6d\).

For \(M\) continuing slots on the actual common domain, (18)–(22) prove the conditional multiplication estimate

$$
\boxed{
\begin{aligned}
\log\left|\prod_{j=1}^M\mathfrak S_{\mathcal E_S}(z_j)\right|
\le{}&\frac{\beta_w}{\beta_p\beta_q}nM\delta_t\delta_u\\
&+CM\left[
b\left(1+\frac{R_*}{\beta_p}\right)
+\frac{n(|\delta_t|+|\delta_u|)}{\beta_p}
\right].
\end{aligned}
}
\tag{24}
$$

Here \(C\) depends only on the fixed physical parameter set and the guards (12). If the original multiplier is holomorphic on a supplied source domain and those guards hold uniformly there, (24) is also its sup-norm multiplication bound. It does not require a bounded slab of physical heights.

For \(n=O(N)\), \(M=O(N)\), and \(s=o(N)\), the boundary contribution is \(o(N^2)\) at fixed \(R_*,\beta_p\). The remaining allowance is \(O(CN^2(|\delta_t|+|\delta_u|)/\beta_p)\), plus the displayed scalar quadratic term. This is conditional on a common guard with the same \(C\); an \(N\)-dependent shrinking guard cannot silently be substituted.

## Unconditional logarithmic average

There is a weaker all-height consequence that does not require (12). For fixed generic physical parameters, the angular \(L^1\) norm of \(\log|\theta(\rho e^{i\varphi};q)|\) is uniformly finite for \(\rho\) in a compact positive interval. The same is true of \(\log|H_a(\rho e^{i\varphi})|\): only finitely many gamma zeros and poles meet a compact annulus, and their logarithmic singularities are integrable.

For a spectator circle \(z=e^{h+i\varphi}\), the radial folds in (3)–(4) are constant in \(\varphi\), and their phase shifts preserve angular measure. Integrate (6) term by term and use the triangle inequality. Equations (17), (21), and (22) then imply

$$
\boxed{
\int_0^{2\pi}
\left|
\log|\mathfrak S_{\mathcal E_S}(e^{h+i\varphi})|
-\frac{\beta_w}{\beta_p\beta_q}n\delta_t\delta_u
\right|\frac{d\varphi}{2\pi}
\le C_{p,q,a}
\left[
b\left(1+\frac{R_*}{\beta_p}\right)
+\frac{n(|\delta_t|+|\delta_u|)}{\beta_p}
\right].
}
\tag{25}
$$

Zeros or poles at isolated angular points are allowed in (25). The statement controls the logarithmic geometric mean and the mean absolute deviation of the logarithm. It gives no upper bound on \(\int|\mathfrak S|\); exponentiation cannot be moved through the integral in the needed direction. In particular, (25) does not choose a contour prescription at a theta contact or discard the resulting polar current.

## Internal one-diagram consequence

The full hook activity of one diagram can be written using the same paired function:

$$
\mathfrak A_\lambda
=\frac{\kappa}{\Gamma(a)}
\frac{\displaystyle\prod_{c\in\lambda}
H_a(t^{\operatorname{arm}(c)+1}u^{-\operatorname{leg}(c)})}
{\displaystyle\prod_{(i,j)\in\lambda\setminus\{(0,0)\}}
H_a(t^{-i}u^{-j})}.
\tag{26}
$$

Let \(n=|\lambda|\) and \(R_2=\sum_j\lambda_j^2\le n^2\). The difference of the squared radial sums in the numerator and denominator is exactly

$$
\delta_t(\delta_t+\delta_u)R_2-\delta_t\delta_u n^2.
\tag{27}
$$

Indeed, \(\sum\operatorname{arm}=\sum i\), \(\sum\operatorname{leg}^2=\sum j^2\), and

$$
\sum_{c\in\lambda}(\operatorname{arm}(c)+1)\operatorname{leg}(c)
+\sum_{(i,j)\in\lambda}ij
=\sum_{j<k}\lambda_j\lambda_k
=\frac{n^2-R_2}{2}.
\tag{28}
$$

For each pair of rows \(j<k\), the first sum in (28) contributes

$$
\sum_{i=0}^{\lambda_k-1}(\lambda_j-i)
=\lambda_j\lambda_k-\frac{\lambda_k(\lambda_k-1)}2,
$$

while the \(ij\) sum supplies the subtracted triangular number once for each earlier row. This proves (28) without a rectangular-shape assumption.

The sum of the absolute radial arguments in (26) is at most

$$
|\delta_t|R_2+2|\delta_u|\sum_{(i,j)\in\lambda}j
\le(|\delta_t|+|\delta_u|)n^2.
\tag{29}
$$

Subject to the corresponding common folded guards, (13) therefore gives

$$
\boxed{
\begin{aligned}
\log|\mathfrak A_\lambda|
={}&\log|\kappa/\Gamma(a)|
-\frac{\beta_w}{2\beta_p\beta_q}
\left[\delta_t(\delta_t+\delta_u)R_2-\delta_t\delta_u n^2\right]\\
&+O\!\left(
C n+\frac{C(|\delta_t|+|\delta_u|)}{\beta_p}n^2
\right).
\end{aligned}
}
\tag{30}
$$

This controls the entire internal activity of one positive diagram, including its nonadjacent pairs. It does not multiply into a multiple-diagram theorem: all interactions between distinct active diagrams and all collision grouping remain in the actual physical current. At a nome wall, (30) applies only after a supplied regularization satisfies the guards; it does not estimate the missing Laurent principal part.

## Remaining current obligation

The result strengthens the finite-slab bound of the renewal note in a precise way: arbitrary physical heights are allowed, the explicit quadratic winding term cancels to the extensive anomaly (18), and the retained theta count is controlled by (22). It does not assert that the physical renewal visits a uniformly guarded domain. Long orbits can approach theta zeros, and the earlier first-nome and even-depth calculations exhibit genuine polar currents.

The insertion \(B_N\) must still use the original monomials \(\nu\), not \(p^{m_\nu}\nu\) or their \(q\)-folded representatives. The original roots keep their Fourier marks, real trace, coarea, chart restriction, and faces. The exact remaining–remaining kernel and the updated Abel factor from the renewal are unchanged. The paired central/diffuse filter can be recombined only on its common physical stratum, as in [nome filter recombination](double-scalar-nome-filter-recombination.md).

A useful next target is a bound for the **completed** theta contact operation with the area/boundary allowance in (24), or a summable replacement for its accumulated small-divisor cost in (8). The algebraic height dependence is now quadratic or lower, but no full tail pressure estimate follows until that current bound, the internal and cross-diagram operations, and the actual marked core are controlled jointly.

The companion calculation [boundary_winding_anomaly.py](boundary_winding_anomaly.py) checks the exact finite-shape identities through area 14 and the paired radial recurrence at positive and negative windings. Its retained output is [boundary-winding-anomaly.json](boundary-winding-anomaly.json). These computations support the displayed algebra and do not test the missing current norm.
