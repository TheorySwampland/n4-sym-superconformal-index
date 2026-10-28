# Higher-return asymptotic

Date: 2026-10-28. Eleventh exploration batch, baseline `036ef08`. **Complete higher returns have zero added-one quadratic rate on every sublinear first-mode Gaussian cylinder, with all other fields unrestricted. Additional all-order angular families are negligible; the complete higher-return pressure remains open.** The near-neutral angular family is summed in the actual fieldwise Fredholm expansion and is absolutely integrable before Gaussian averaging. The larger coarse-mismatch family is completed by finite averaged sums and retains a terminal remainder. These two meanings of completion are kept separate.

The full unit entry and tenth continuation were reread. The Markdown style skill remains in use. The work stays inside the unit, with no report edit, commit, numerical scan, or unchanged-proof review. The new derivations await independent review.

## Result

Retain the exact physical family and odd-source marker
\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\qquad p=te^{-i\pi/4},\qquad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
\Omega_*=[0,11/10]+i[-1/20,1/2],\qquad
h_m^{(\lambda)}=
\begin{cases}h_m,&m\text{ even},\\\lambda h_m,&m\text{ odd}.
\end{cases}
\tag{1}
\]
All physical modes remain, and the full original singlet subtraction is unmarked. Use
\[
H_N(\lambda)=\frac{e^GD_N I_N^{(\lambda)}}{Z_\lambda},
\qquad
G=\sum_m\frac{(1-x^m)h_m}{m},\quad
D_N=\prod_{j=2}^N(1-x^j),\quad
Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1}.
\tag{2}
\]
The [tenth-batch theorem](canonical-return-growth.md) is an input:
\[
H_N(\lambda)=1+\mathscr R_{N,J}^{(\lambda)}
+O\left(\delta^{-1}e^{-N\delta/4}\right),
\qquad
J=\left\lfloor\frac{N\delta}{40}\right\rfloor.
\tag{3}
\]
The present calculation does not merely increase \(J\).

The [functional companion](higher-return-functional.md), equations (C2)–(C15), proves a true rate statement for the same complete higher tail: for every \(L_N=o(N)\), its original radial-mask contribution on \(|Z_1|\le L_N\) has added-one quadratic rate zero, uniformly on \(\Omega_*\), with every \(m\ge2\) field unrestricted. Its actual outer tail \(|Z_1|>5N\) is \(O(e^{-N^2})\). One explicit surviving annulus is \(N\sqrt{\delta_N}<|Z_1|\le5N\). The joint assembly below combines these field theorems with a separately proved absolute angular completion; it does not apply a completed gauge bound to an angularly filtered gauge integral.

For each return order \(n>J\), use the original reciprocal contours
\[
z_i=e^{\delta/4+i\theta_i},\qquad
w_i=e^{-\delta/4+i\phi_i},
\]
and define
\[
A_m=\sum_i(z_i^m-w_i^m),\qquad
B_m=\sum_i(z_i^{-m}-w_i^{-m}).
\]
The following nonresonant quadratic size is independent of the marker and Gaussian field:
\[
\mathcal Q_n(z,w)
=64\sum_{4\nmid m}\frac{t^m}{m}
\left(|A_m|^2+|B_m|^2\right).
\tag{4}
\]
Call the complete angular region
\[
\boxed{\mathcal A_n=\{\mathcal Q_n\le\delta n^2/32\}.}
\tag{5}
\]
The entire selected fieldwise Fredholm tail, containing **every** \(n>J\) with mask \(\mathbf1_{\mathcal A_n}\), is absolutely integrable with respect to the Gaussian total variation and canonical charge circle. Let its exact canonically projected current be \(\mathscr A_N(\lambda)\), defined below. For
\[
0<\delta\le1/100,\qquad
N\delta\ge8\log(384/\delta^3),
\tag{6}
\]
it satisfies
\[
\boxed{
\sup_{\lambda\in\Omega_*}|\mathscr A_N(\lambda)|
\le
32e^{792/25}\delta^{-1/2}(J+2)
\exp\left[\frac{2\pi^2}{3\delta}
-\frac{N^2\delta^2}{160}\right].
}
\tag{7}
\]
In particular, on \(\delta_N=1/\log(N+e)\),
\[
\boxed{
\sup_{\lambda\in\Omega_*}|\mathscr A_N(\lambda)|
\le e^{-N^2\delta_N^2/320}
}
\tag{8}
\]
through all sufficiently large integer ranks. There is an honest fieldwise complement \(\mathscr B_N\), with canonical extraction still before averaging, such that
\[
\mathscr R_{N,J}=\mathscr A_N+\mathscr B_N.
\tag{9}
\]

The [coarse-mismatch companion](higher-return-coarse-mismatch.md) evaluates another all-order family. After restricting it to \(\mathcal A_n^c\), let \(\mathscr M_N\) be its finite-completion limit. Uniformly on \(\Omega_*\),
\[
|\mathscr M_N|\le16\delta^{-1/2}e^{-N^2\delta^2/100}.
\tag{10}
\]
Every masked order \(n\ge aN\), for fixed \(a>0\), has complete-sum raw quadratic upper rate at most \(-a^2\). Its definition does not interchange an unrestricted infinite Fredholm sum with the Gaussian integral.

Thus
\[
\boxed{
H_N=1+\mathscr A_N+\mathscr M_N+\mathscr C_N
+O\left(\delta^{-1}e^{-N\delta/4}\right),
\qquad
\mathscr C_N:=\mathscr B_N-\mathscr M_N.
}
\tag{11}
\]
The two evaluated families have zero added-one quadratic pressure, and both vanish uniformly. The complete pressure remains in \(\mathscr C_N\). Its finite completed sections are fourth-moment matched and nonresonantly contrasted, but its exact definition also retains the unsummed terminal tail; a purely pointwise-mask description of \(\mathscr C_N\) is not asserted.

## Exact fieldwise current

Use the [conditional periodic Schur representation](cylindric-periodic-source.md). With independent standard complex Gaussians \(Z_m\), define
\[
\mathcal F_\lambda(z)
=\exp\left[
\sum_{m\ge1}c_m^{(\lambda)}
\left(Z_m z^m-\overline{Z_m}z^{-m}\right)
\right],
\]
\[
c_m^{(\lambda)}
=\frac{(-1)^{m-1}\sqrt{(1-x^m)h_m^{(\lambda)}/m}}{1-x^m}.
\tag{12}
\]
The same square root is used in the two Fourier terms. Define the unchanged thermal factors
\[
S_N(q)=\frac{q^{N+1/2}}{1-q},\qquad
\kappa_c(z,w)
=\sum_{j\in\mathbb Z+1/2}
\frac{(z/w)^j}{1+(cx^j)^{-1}},
\]
\[
\Theta(c;x)=\sum_{j\in\mathbb Z}c^jx^{j^2/2},\qquad |c|=1,
\qquad
C_N(x)=\frac{(x;x)_N}{(x;x)_\infty}.
\tag{13}
\]
For a bounded measurable angle mask \(\chi_n\), let
\[
\begin{split}
d_{N,n}^{\chi}(c,Z)
={}&\frac{(-1)^n}{n!}
\oint\prod_{i=1}^n
\left[
\frac{dz_i}{2\pi iz_i}\frac{dw_i}{2\pi iw_i}
S_N(w_i/z_i)
\right]\\
&\quad\times\chi_n(\theta,\phi)
\det[\kappa_c(z_i,w_j)]_{i,j=1}^n
\prod_i\frac{\mathcal F_\lambda(z_i)}{\mathcal F_\lambda(w_i)}.
\end{split}
\tag{14}
\]
The unmasked \(d_{N,n}\) are the exact Fredholm coefficients. For each fixed field, bounded masks preserve absolute convergence of the series in \(n\): the elementary determinant bound gives a factor \(n^{n/2}/n!\), while every remaining fixed-field factor is at most exponential in \(n\). This assertion is uniform on the charge circle at a fixed field.

Let
\[
d\nu_\lambda
=Z_\lambda^{-1}e^{\sum_mh_m^{(\lambda)}|Z_m|^2}d\gamma.
\tag{15}
\]
The exact tail in (3) is
\[
\mathscr R_{N,J}^{(\lambda)}
=C_N\int[c^0]\Theta(c;x)
\left(\sum_{n>J}d_{N,n}(c,Z)\right)d\nu_\lambda(Z).
\tag{16}
\]
Its fieldwise Fredholm sum and canonical coefficient precede the Gaussian integral. The original fixed-rank formula makes this ordered quantity integrable, without proving termwise Gaussian averaging of the entire sum.

For the selected region (5), define
\[
\boxed{
\mathscr A_N^{(\lambda)}
=C_N\int[c^0]\Theta(c;x)
\left(\sum_{n>J}d_{N,n}^{\mathbf1_{\mathcal A_n}}(c,Z)\right)d\nu_\lambda(Z).
}
\tag{17}
\]
The proof below establishes absolute integrability of this full selected series. Consequently every indicated rearrangement is valid for (17), while the original order remains available. The complement in (9) is exactly
\[
\boxed{
\mathscr B_N^{(\lambda)}
=C_N\int[c^0]\Theta(c;x)
\left(\sum_{n>J}d_{N,n}^{\mathbf1_{\mathcal A_n^c}}(c,Z)\right)d\nu_\lambda(Z).
}
\tag{18}
\]
Its fieldwise series converges. Its canonically projected Gaussian integrability follows by subtracting (17) from (16). No termwise Gaussian interchange is assumed for (18).

## Fermionic exclusion estimate

The new thermal estimate keeps exclusion between return levels. For \(j\in\mathbb Z+1/2\), put
\[
\beta_j=\frac{e^{-\delta|j|/2}}{1-e^{-\delta|j|}}.
\]
On the reciprocal contours and \(|c|=1\),
\[
\left|\frac1{1+(cx^j)^{-1}}\right|
e^{\delta j/2}\le\beta_j
\le\frac4\delta e^{-\delta|j|/2}.
\tag{19}
\]
Expand the \(n\)-by-\(n\) determinant of \(\kappa_c\) by Cauchy–Binet over distinct half-integer levels. Each of its two phase determinants has modulus at most \(n^{n/2}\). Therefore
\[
|\det[\kappa_c(z_i,w_j)]|
\le n^n e_n(\{\beta_j\}_{j\in\mathbb Z+1/2}).
\tag{20}
\]
Distinctness of the thermal levels is essential here.

Set \(q_0=e^{-\delta/2}\). The elementary symmetric function for one half-line is
\[
e_k(q_0^{1/2},q_0^{3/2},\ldots)
=\frac{q_0^{k^2/2}}{(q_0;q_0)_k}.
\]
Using the two half-lines in (19),
\[
\begin{split}
e_n(\{\beta_j\})
&\le\left(\frac4\delta\right)^n
\sum_{k=0}^n
\frac{e^{-\delta[k^2+(n-k)^2]/4}}
{(q_0;q_0)_k(q_0;q_0)_{n-k}}\\
&\le\left(\frac4\delta\right)^n(n+1)
\exp\left[\frac{2\pi^2}{3\delta}-\frac{\delta n^2}{8}\right].
\end{split}
\tag{21}
\]
The last bound uses \(k^2+(n-k)^2\ge n^2/2\) and the complete Euler-product estimate
\(-\log(q_0;q_0)_\infty\le\pi^2/(3\delta)\). Hence
\[
\boxed{
|\det[\kappa_c(z_i,w_j)]|
\le n^n\left(\frac4\delta\right)^n(n+1)
\exp\left[\frac{2\pi^2}{3\delta}-\frac{\delta n^2}{8}\right].
}
\tag{22}
\]
This bound retains every thermal level and is uniform in all return angles and the canonical charge circle. The gain \(e^{-\delta n^2/8}\) was absent from the earlier entrywise Hadamard comparison. It cannot overcome arbitrary \(e^{5n^2}\) source growth, but it can control an entire family whose complete Gaussian cost is of order \(\delta n^2\).

## Gaussian total variation before the return sum

Write
\[
a_m^{(\lambda)}=\Re(1-h_m^{(\lambda)}).
\]
The established domain estimate gives
\[
a_m^{(\lambda)}\ge1/10,\qquad
|h_m^{(\lambda)}|\le\frac{64}{5}t^m,\qquad
\|\nu_\lambda\|_{\mathrm{TV}}\le e^{792/25}.
\tag{23}
\]
For a finite set of modes, direct real Gaussian integration yields
\[
\begin{split}
&\int
\left|\prod_i\frac{\mathcal F_\lambda(z_i)}{\mathcal F_\lambda(w_i)}\right|
\,d|\nu_\lambda|\\
&\qquad=\|\nu_\lambda\|_{\mathrm{TV}}
\exp\left[
\sum_m\frac{
|c_m^{(\lambda)}A_m-\overline{c_m^{(\lambda)}}\,\overline{B_m}|^2}
{4a_m^{(\lambda)}}\right].
\end{split}
\tag{24}
\]
The complete-mode extension follows from the geometric physical envelope on the strict contours. This is an estimate with respect to the actual Gaussian total variation, not the signed contraction substituted for an absolute integral.

For \(4\nmid m\), use \(|1-x^m|\ge1\) and (23):
\[
\frac{|c_mA_m-\overline{c_m}\,\overline{B_m}|^2}{4a_m}
\le\frac{|h_m^{(\lambda)}|}{2a_m m|1-x^m|}
(|A_m|^2+|B_m|^2)
\le\frac{64t^m}{m}(|A_m|^2+|B_m|^2).
\tag{25}
\]
Thus their entire contribution is at most \(\mathcal Q_n\).

The resonant modes admit a stronger estimate than this generic inequality. For \(m=4k\), the actual \(h_m\), \(1-x^m\), and chosen coefficient \(c_m\), up to a common sign, are real. Put
\[
\rho_m=e^{m\delta/4},\qquad
U_m=\sum_i e^{im\theta_i},\qquad V_m=\sum_i e^{im\phi_i}.
\]
Then
\[
A_m-\overline{B_m}
=(\rho_m-\rho_m^{-1})(U_m+V_m).
\tag{26}
\]
Consequently the resonant term in (24) is bounded by
\[
\frac{v_m n^2(\rho_m-\rho_m^{-1})^2}{m(1-r^m)},
\qquad v_m=\frac{h_m}{1-h_m}>0.
\]
Using
\[
\frac{(\rho_m-\rho_m^{-1})^2}{1-r^m}
\le\frac{m\delta}{4}e^{m\delta/2},\qquad
\sum_{4\mid m}v_m e^{m\delta/2}\le\frac1{31},
\]
the full resonant cost is at most \(\delta n^2/124\). These are the complete physical modes, including the \(m\equiv0\pmod8\) modes whose activity itself tends to zero.

On the region (5), equations (24)–(26) therefore prove
\[
\boxed{
\int
\left|\prod_i\frac{\mathcal F_\lambda(z_i)}{\mathcal F_\lambda(w_i)}\right|
d|\nu_\lambda|
\le e^{792/25}
\exp\left[\delta n^2\left(\frac1{32}+\frac1{124}\right)\right]
\le e^{792/25}e^{\delta n^2/16}.
}
\tag{27}
\]
The crucial point is that (26) controls the modulus of the linear vertex before summing return orders. The stronger signed fourth-moment damping is unnecessary for this particular integrability theorem.

## Complete selected sum

The remaining complete bounds are
\[
|S_N(w/z)|\le\frac4\delta e^{-N\delta/2},\qquad
|\Theta(c;x)|\le\frac4{\sqrt\delta},\qquad |C_N|\le2.
\tag{28}
\]
Combining (22), (27), (28), and \(n^n/n!\le e^n\), the total variation of the selected order-\(n\) contribution is at most
\[
\boxed{
8e^{792/25}\delta^{-1/2}(n+1)
\exp\left[
\frac{2\pi^2}{3\delta}-\frac{nN\delta}{2}
-\frac{\delta n^2}{16}
+n\log(48/\delta^2)\right].
}
\tag{29}
\]
At each strict \(\delta>0\), the negative quadratic term makes the sum over every \(n\) finite. Tonelli's theorem now proves absolute integrability of the selected angular series with the Gaussian total variation and charge-circle measure. This establishes the asserted order of operations in (17), rather than assuming it from a bound on the already-contracted coefficients.

Under (6), the linear terms in (29) are at most \(-nN\delta/4\). Summing \(n>J\), using \(J+1>N\delta/40\), gives
\[
\sum_{n>J}(n+1)e^{-nN\delta/4}
\le4(J+2)e^{-(J+1)N\delta/4}
\le4(J+2)e^{-N^2\delta^2/160}.
\]
This proves (7). At \(\delta=1/\log(N+e)\), the logarithm of every prefactor in (7) is \(O(\log N)\), whereas \(N^2\delta^2\) dominates it. Equation (8) follows.

The masks are independent of \(\lambda\). Uniform convergence and the finite-order Gaussian formulas therefore make \(\mathscr A_N\) holomorphic in the interior of \(\Omega_*\), with the stated uniform boundary control. Equation (18) inherits the same holomorphy by subtraction from the original normalized return. The two-segment Cauchy current in [the canonical route](canonical-return-growth.md) may consequently delete (17) with the same vanishing scale, up to a fixed contour constant.

## Nonempty angular family

The region (5) contains an open tube around coincident angle collections. Suppose a pairing satisfies
\[
\operatorname{dist}_{\mathbb T}(\theta_i,\phi_i)\le\eta
\quad(1\le i\le n).
\]
Then
\[
|A_m|,|B_m|
\le nm e^{m\delta/4}(\eta+\delta/2).
\]
For \(\delta\le1/100\), \(te^{\delta/2}\le50/199\), and hence
\[
\mathcal Q_n
\le128n^2(\eta+\delta/2)^2
\sum_{m\ge1}m(te^{\delta/2})^m
<60n^2(\eta+\delta/2)^2.
\tag{30}
\]
Take \(\eta=\sqrt\delta/100\) and \(\delta\le1/10000\). The right side is at most \(27\delta n^2/2000<\delta n^2/32\), so the whole paired tube lies inside (5). Its normalized angular volume is at least \((\eta/\pi)^n\), and all permutations of the pairing are included by the symmetric definition (4). For \(n=O(N)\) on the prescribed slow radius, this volume has only \(O(N\log\log N)\) logarithmic cost.

This volume statement shows that the deletion is a nonempty complete angular family at arbitrarily large return order. It is not an amplitude lower bound; the selected signed current can have additional cancellation.

## Coarse mismatch and the terminal remainder

Let
\[
\Delta_4=|U_4-V_4|,\qquad
c_*=\frac{26244}{42837025}>\frac3{5000},
\qquad
\chi_n^{\mathrm M}
=\mathbf1\left\{\Delta_4\ge\sqrt{6\delta/c_*}\,n\right\}.
\tag{31}
\]
The companion proves
\[
|\mathcal E_n^{(\lambda)}|
\le\exp\left[5n^2-\frac{c_*}{\delta}\Delta_4^2\right].
\tag{32}
\]
After finite-order canonical extraction and signed Gaussian integration, (32) makes all masked orders absolutely summable. Its proof is unchanged after multiplication by \(\mathbf1_{\mathcal A_n^c}\). We use this restricted version, so the families (17) and (10) are disjoint at every finite return order.

For clarity, write \(\mathscr R_{N,K}\) for the original canonically projected fieldwise tail beyond \(K\), and let \(T_{N,n}^{\chi}\) denote the completed finite-order coefficient without the factor \(C_N\). At every finite \(K>J\),
\[
\begin{split}
\mathscr B_N
={}&C_N\sum_{J<n\le K}
T_{N,n}^{\mathbf1_{\mathcal A_n^c}\chi_n^{\mathrm M}}
+C_N\sum_{J<n\le K}
T_{N,n}^{\mathbf1_{\mathcal A_n^c}(1-\chi_n^{\mathrm M})}\\
&+\mathscr R_{N,K}
-C_N\int[c^0]\Theta\sum_{n>K}
d_{N,n}^{\mathbf1_{\mathcal A_n}}\,d\nu_\lambda.
\end{split}
\tag{33}
\]
The last selected tail tends to zero in Gaussian total variation by (29). The first sum converges to \(\mathscr M_N\) by the companion. Thus the exact residual in (11) can equivalently be written
\[
\boxed{
\mathscr C_N
=\lim_{K\to\infty}
\left[
C_N\sum_{J<n\le K}
T_{N,n}^{\mathbf1_{\mathcal A_n^c}(1-\chi_n^{\mathrm M})}
+\mathscr R_{N,K}
\right].
}
\tag{34}
\]
The limit exists because of the exact finite identity and convergence of the two deleted families. It does not assert separate convergence of the two quantities inside the brackets. In particular, \(\mathscr R_{N,K}\) has not been shown to tend to zero after its Gaussian integral. The retained terminal current is part of the original observable.

The fourth-mode test in (31) is not equality of the full fourth-power pushforward. The physical \(m\equiv0\pmod8\) modes have no singular \(1/\delta\) damping, while \(m\equiv4\pmod8\) do. Neutral redistribution among four sheets remains possible even when the fourth moments agree. No identification with the constructive hierarchy's extensive short-string defect is made.

## Joint first-mode and angular carrier

The functional companion first integrates every Gaussian mode \(m\ge2\) in the original gauge representation. On \(\Omega_*\), its complete higher bath obeys
\[
\max\{0,\Re f_m^{(\lambda)}\}\le r^{m/2},\qquad m\ge2.
\]
Positive character orthogonality bounds the resulting entire bath integral by \(e^{\pi^2/(3\delta)}\). On the actual radial cylinder \(|Z_1|\le L\), the first remaining linear source costs at most \(2\sqrt5 NL\). Thus the original cylinder contribution to \(H_N\) is at most
\[
C_t\exp[2\sqrt5 NL+C_t/\delta].
\tag{35}
\]
The finite orders \(n\le J\), restricted to the same radial cylinder, have total logarithmic cost \(O_t(JL+J^2+J\log(1/\delta)+1/\delta)\). Subtracting them from (35) proves, for the actual complete higher tail,
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{\{|Z_1|\le L_N\}}(\lambda)|\right)=0
\qquad(L_N=o(N)).
}
\tag{36}
\]
All other Gaussian coordinates remain unbounded. This is not a total-variation estimate of the full high-return series: the complete higher bath was integrated with its original signs before the gauge modulus was taken.

Set \(L_N=N\sqrt{\delta_N}\) and \(\mathfrak E_N=\{|Z_1|>L_N\}\). The angle-family bound (29) survives restriction to any measurable field subset. Hence the exact partition
\[
\mathscr R_{N,J}
=\mathscr R_{N,J}^{\mathfrak E_N^c}
+\mathscr A_N^{\mathfrak E_N}
+\mathscr B_N^{\mathfrak E_N}
\tag{37}
\]
has a zero-rate first term and an exponentially vanishing second term. Here
\[
\boxed{
\mathscr B_N^{\mathfrak E_N}
=C_N\int\mathbf1_{\mathfrak E_N}[c^0]\Theta(c;x)
\sum_{n>J}d_{N,n}^{\mathbf1_{\mathcal A_n^c}}(c,Z)
\,d\nu_\lambda(Z).
}
\tag{38}
\]
The series in (38) is fieldwise convergent and is canonically projected before its Gaussian integral. Its integrability follows by the exact partition (37). This is a legal joint restriction: the full cylinder was deleted first, and only the separately \(L^1\)-controlled angular family was then restricted to the exterior. No inference from two unrelated positive bounds is used.

The coarse-mismatch subtraction can also be completed on this exterior, at a zero quadratic rate. To see this without a truncated-Gaussian substitution, first restrict its finite coefficients to the cylinder and integrate the modes \(m\ge2\) with their signs. The fourth-mode damping remains exact. The retained first factor obeys
\[
\left|\frac{\mathcal F_{\lambda,1}(z_1)\cdots\mathcal F_{\lambda,1}(z_n)}
{\mathcal F_{\lambda,1}(w_1)\cdots\mathcal F_{\lambda,1}(w_n)}\right|
\le e^{7nL}
\qquad(|Z_1|\le L),
\tag{39}
\]
uniformly on the domain. For example, use \(|c_1^{(\lambda)}|\le\sqrt{5/3}\), \(|A_1|+|B_1|\le4ne^{\delta/4}\), and \(\delta\le1/100\). The complete \(m\ge2\) contraction on the mismatch mask is at most \(e^{-n^2}\), by (32) with the first nonresonant allowance discarded. Any additional angle mask bounded by one, in particular \(\mathbf1_{\mathcal A_n^c}\), preserves this estimate.

Consequently the finite-order completed mismatch sum on \(|Z_1|\le L\) has a uniform absolutely convergent majorant
\[
C_t\delta^{-1/2}\sum_{n>J}e^{-n^2+7nL}
\le C_t'\delta^{-1/2}e^{49L^2/4}.
\tag{40}
\]
The wall and thermal linear terms have been discarded only after (6) makes their sum nonpositive. Thus this cylinder mismatch current has zero added-one rate whenever \(L_N=o(N)\).

Let \(\mathscr M_N^{\mathfrak E_N}\) be the finite-completion mismatch current on \(\mathfrak E_N\cap\mathcal A_n^c\). At every finite return cutoff it is the difference between the full \(\mathcal A_n^c\) mismatch current and its cylinder restriction. Equations (10) and (40) prove convergence and zero added-one rate of that difference. Define
\[
\mathscr C_N^{\mathfrak E_N}
=\mathscr B_N^{\mathfrak E_N}-\mathscr M_N^{\mathfrak E_N}.
\tag{41}
\]
For a precise remaining-current formula, let
\[
\mathscr B_{N,>K}^{\mathfrak E_N}
=C_N\int\mathbf1_{\mathfrak E_N}[c^0]\Theta
\sum_{n>K}d_{N,n}^{\mathbf1_{\mathcal A_n^c}}\,d\nu_\lambda.
\]
This ordered terminal tail is integrable for each finite \(K\). Then
\[
\boxed{
\mathscr C_N^{\mathfrak E_N}
=\lim_{K\to\infty}\left[
C_N\sum_{J<n\le K}
\int\mathbf1_{\mathfrak E_N}[c^0]\Theta\,
d_{N,n}^{\mathbf1_{\mathcal A_n^c}(1-\chi_n^{\mathrm M})}\,d\nu_\lambda
+\mathscr B_{N,>K}^{\mathfrak E_N}
\right].
}
\tag{42}
\]
The limit exists by the completed subtractions. The terminal term is not asserted to vanish. Every finite section in (42) lies on the first-mode exterior, has nonresonant quadratic size greater than \(\delta n^2/32\), and has fourth-moment mismatch less than \(\sqrt{6\delta/c_*}\,n\). The terminal current retains the exact original ordering.

Combining (3), (36)–(42) gives the actual pressure-equivalent carrier
\[
\boxed{
H_N(\lambda)=\mathscr C_N^{\mathfrak E_N}(\lambda)
+\mathscr E_N(\lambda),\qquad
\sup_{\lambda\in\Omega_*}\log(1+|\mathscr E_N(\lambda)|)=o(N^2).
}
\tag{43}
\]
The error includes the stable value one and every completed deleted family. Equation (43) preserves both upper and lower added-one slice pressures, and the same transfer applies to the fixed two-segment marker current. It does not evaluate the retained pressure.

There is also a stronger bounded-field statement for the **actual fieldwise** angular complement, before the coarse-mismatch subtraction. The functional companion proves
\[
\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{\{|Z_1|>5N\}}(\lambda)|\le e^{-N^2}
\tag{44}
\]
for all sufficiently large ranks. Its proof retains the original Gaussian density \(e^{-|Z_1|^2}\), the full higher bath, and the finite \(n\le J\) subtractions. The first original radial exponent is \(-s^2+2\sqrt5Ns\), which is below \(-(5/2)N^2\) at \(s=5N\); the finite-return exterior also has a strict negative quadratic cap under the tilted first precision.

Since the near-neutral series is absolutely integrable, its restriction to \(|Z_1|>5N\) still satisfies (7). Subtracting it from (44) proves that the same outer part of \(\mathscr B_N\) is negligible. Therefore, with
\[
\mathfrak A_N^{\mathrm{field}}
=\{N\sqrt{\delta_N}<|Z_1|\le5N\},
\]
the exact current
\[
\boxed{
\mathscr V_N^{(\lambda)}
=C_N\int\mathbf1_{\mathfrak A_N^{\mathrm{field}}}[c^0]\Theta
\sum_{n>J}d_{N,n}^{\mathbf1_{\mathcal A_n^c}}\,d\nu_\lambda
}
\tag{45}
\]
has exactly the original upper and lower added-one slice pressures. Every \(m\ge2\) field is still unrestricted, the entire angularly selected series remains fieldwise, and the canonical coefficient precedes the Gaussian integral.

The further coarse-mismatch current in (42) is a separate pressure-equivalent representation. Its proof uses a full first Gaussian integral minus the sublinear cylinder. It has not been assigned the bounded annular support in (45): a tiny complete outer tail does not bound each of its signed coarse-mismatch pieces. No intersection of those separate conclusions is inferred.

## Remaining pressure

Equations (8), (10), and (11) first isolate the original physical slice pressure in \(\mathscr C_N\). The joint assembly (43) retains it in \(\mathscr C_N^{\mathfrak E_N}\), while (45) gives an actual bounded-annulus fieldwise carrier with nonresonant contrast. All scalar normalizations and the \(SU(N)\) singlet are restored as in (2). The exact deletions pass to the canonical route's two uncontrolled marker segments because their estimates are uniform and holomorphic on the common domain.

The result goes beyond a fixed or growing finite return cutoff: the selected families contain unbounded return orders, the near-neutral family has a proved pre-averaging \(L^1\) completion, and the full sublinear first-mode cylinder has an evaluated rate while every other field remains unrestricted. The retained first-mode exterior, neutral sheet interaction, and terminal term in (42) have not been evaluated. No full unstable amplitude, full transverse phase bound, original coefficient-window rate, or conclusion about the universal entropy equality follows yet.
