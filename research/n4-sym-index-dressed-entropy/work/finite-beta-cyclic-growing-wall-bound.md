# Quantitative wall control for a growing cyclic cusp

Date: 2026-10-22. The fixed-wall regulator argument extends uniformly to two growing-label regions. It also confines the remaining possible cancellations, in every sufficiently deep wall cusp, to a sublinear number of explicitly located characters.

There are absolute positive constants \(c_0,C_0,C_1\), depending only on the fixed physical benchmark, with the following properties. Choose a shortest primitive vector

$$
w=m\tau+r,\qquad r\equiv ms\pmod k,\qquad
m>0,\quad 5\mid m,
$$
$$
R=|w|^2,\qquad H=\frac{k\operatorname{Im}\tau}{R},
\qquad\delta=\frac{\beta}{9k^2}.
\tag{1}
$$

Every actual nonzero Fourier coefficient is nonzero, and

$$
\boxed{
\left|\log|C_{\perp,k}(\delta)|\right|
\le C_1 k\log k,
}
\tag{2}
$$

uniformly in either of these regions:

* \(\log(R+2)\le c_0\sqrt{\log k}\), with no restriction on the direction of \(w\).
* \(\operatorname{Re}w=0\) and \(H\ge C_0\log k\), allowing the purely imaginary cusp label to grow.

In particular, the first region contains every prescribed polylogarithmic growth bound on \(R\), eventually. The second permits \(m\) to grow to order \(\sqrt{k/\log k}\). Combining (2) with [the uniform cyclic source estimate](finite-beta-cyclic-source-height.md) gives zero quadratic rate for the actual restricted reduced coefficient in both regions.

For arbitrary wall direction with \(H\ge C_0\log k\), there is a set \(\mathscr E_{k,s}\) of at most \(4m\) nonprotected characters such that all other coefficients are nonzero and

$$
\boxed{
\left|\log\left|
\prod_{\substack{1\le n<k\\n\notin\mathscr E_{k,s}}}
c_{k,n}(\delta)\right|\right|
\le C_1k\log k.
}
\tag{3}
$$

The exceptional set consists of the nearest discrete characters to a single radial crossing in each dangerous edge interval, and their transpose partners. It is not discarded from the physical determinant. Equation (3) does not bound its factors, exclude their zeros, or finish the general growing-wall problem.

These new deductions await independent review. The arithmetic constant \(c_0\) is effective in principle but has not been numerically optimized. No independent numerical recheck of the fixed-wall result is used here.

## Uniform cusp data

Keep

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
y=\operatorname{Im}\tau,\qquad
\beta=2\pi y.
$$

The shortest-vector reduction gives

$$
\boxed{R\le\frac{2ky}{\sqrt3}=\frac{\beta k}{\pi\sqrt3}.}
\tag{4}
$$

Also \(R\ge m^2y^2\), so \(m\le C\sqrt R\). Define

$$
a_0=\frac{ms-r}{k},\qquad
-aa_0-bm=1,\qquad 0\le a<m,
$$
$$
\omega=\frac wk,\qquad
\rho=\frac am-\frac{k}{mw},\qquad
P=e^{2\pi i\rho},\qquad
|P|=e^{-\beta k/R}=e^{-2\pi H}.
\tag{5}
$$

The physical flavor and character variables, including their phases, are

$$
A_0=e^{-4\pi ia/5},\qquad
\nu=-\frac{\beta}{18kw},\qquad A=A_0e^\nu,
$$
$$
\ell=\left\lfloor\frac{mn}{k}\right\rfloor,
\quad J=mn-k\ell,\quad t=J/k,
$$
$$
\boxed{
B=A_0^{-\ell}e^{t\nu},\qquad
Z=e^{2\pi i(-an/k+t\rho)},\qquad
|Z|=e^{-\beta J/R}.
}
\tag{6}
$$

These are the actual modular variables of [the fixed-wall regulator calculation](finite-beta-cyclic-wall-regulator.md), rather than a flavor frozen while the quotient modulus changes. The four possibilities for \(A_0\) are primitive fifth roots. Uniformly in all labels,

$$
c k^{-3/2}\le |\nu|\le Ck^{-1},\qquad
c k^{3/2}\le |\omega|^{-3}\le Ck^3.
\tag{7}
$$

The upper bounds use the fixed positive shortest length of the original lattice; the lower bounds follow from (4).

For \(J>0\),

$$
|1-Z|\ge1-e^{-\beta J/R}
\ge c\min(J/R,1).
\tag{8}
$$

If \(J=0\), then \(1\le\ell<m\), and
\(Z=e^{-2\pi ia\ell/m}\ne1\). Since \(a\) is prime to \(m\),

$$
|1-Z|\ge c/m.
\tag{9}
$$

Thus all fixed-center Kronecker denominators have polynomial bounds uniformly in \(k\). The flavor denominators at \(A^j\), \(1\le|j|\le4\), have a constant lower bound.

## Uniform analytic estimate

Use the exact all-flavor Kronecker formula (14) of [the fixed-wall note](finite-beta-cyclic-wall-regulator.md). Its rational edge coefficient is

$$
\begin{aligned}
\kappa_{\mathrm e}(A,B,Z)
={}&\frac{(B-A)^2(B-1)^4(AB-1)^2}
{B^6(1-A^2)^3(1+A^2)^2}\\
&\times
\frac{(B-A)^2(B-A^2)^2
-Z(AB-1)^2(A^2B-1)^2}{1-Z},
\end{aligned}
\tag{10}
$$

and its bulk coefficient is

$$
\kappa(A,B)=
\frac{(B-1)^4(B-A)^4(B-A^2)^2(AB-1)^2}
{B^6(1-A^2)^3(1+A^2)^2}.
\tag{11}
$$

Choose a sufficiently large absolute \(L\), and set

$$
J_*=LR\log k.
\tag{12}
$$

By increasing \(C_0\), the condition \(H\ge C_0\log k\) makes \(J_*\le k/3\). On the lower edge \(0\le J\le J_*\), one has \(|Z|^{-1}\le k^{\beta L}\). Equations (8)--(9), the finite number of flavor factors, and the theta product therefore imply

$$
\omega^3c_{k,n}
=\kappa_{\mathrm e}(A,B,Z)+O(k^{a_1}|P||Z|^{-a_2})
\tag{13}
$$

with fixed absolute exponents \(a_1,a_2\). On \(J_*\le J\le k-J_*\), they imply

$$
\omega^3c_{k,n}
=\kappa(A,B)
+O\!\left(k^{a_1}[e^{-\beta J/R}+e^{-\beta(k-J)/R}]\right).
\tag{14}
$$

First choose \(L\) large enough for the bulk error. The edge error is then at most \(Ck^{a_1+a_2\beta L}|P|\). Choose \(C_0\) larger still, so both errors are smaller than every fixed inverse power of \(k\) used below. This order of choices avoids constants depending on \(m,r\).

In the bulk, the same five factor classes as in the fixed-wall calculation apply. The smallest possible nonzero factor has size at least \(c|\nu|/k\ge ck^{-5/2}\), and its largest multiplicity is four. Hence

$$
|\kappa(A,B)|\ge ck^{-10}.
\tag{15}
$$

There is no phase cancellation in this product. Equation (14) therefore controls every bulk coefficient uniformly.

At the lower edge, only the classes \(\ell\equiv3,4\pmod5\) can have a two-term cancellation. In class \(0\), put

$$
\mathcal R(A,B)=
\left[\frac{(B-A)(B-A^2)}{(AB-1)(A^2B-1)}\right]^2.
\tag{16}
$$

Its value at \(B=1\) is exactly one, and
\(|\mathcal R-1|\le C|\nu|t\). For \(J>0\), this is negligible relative to (8), uniformly by (4). Thus
\(|\mathcal R-Z|\ge c|1-Z|\). The exact \(B=1,J=0\) modes are treated separately below. In classes \(1,2\), the first term in the bracket of (10) is separated from zero while a factor in its second term is small. Their bounds are again polynomial and uniform.

Consequently a polynomial angular or radial margin in the two dangerous classes suffices to obtain polynomial bounds for every nonprotected coefficient. Transpose symmetry \(c_{k,n}=c_{k,k-n}\) handles the upper edge.

## Quantitative phase margin

Write \(x=\operatorname{Re}w\), and define

$$
\chi_w=-\frac{\bar w}{w},\qquad
D=75R=75r^2-15mr+2m^2\in\mathbb Z_{>0}.
\tag{17}
$$

Every phase \(Z/|Z|\) belongs to the group of \(2D\)-th roots of unity. Indeed, \(w\rho=a\tau+q\) for an integer \(q\), and direct substitution of the rational real part and squared modulus of \(\tau\) gives

$$
\operatorname{Re}(-n/w-\ell\rho)\in(2D)^{-1}\mathbb Z.
\tag{18}
$$

For \(x\ne0\), \(\chi_w\in\mathbb Q(\sqrt{-15})\) is not a root of unity. Its logarithmic height satisfies

$$
h(\chi_w)\le C\log(R+2).
$$

Apply the two-logarithm lower bound to

$$
\Lambda=D\log\chi_w-q\log(-1),\qquad |q|\le C D,
\tag{19}
$$

choosing \(q\) to measure the desired angular difference. The number field has degree two, independent of \(D\); the root of unity has been represented by an integer coefficient of \(\log(-1)\), rather than by enlarging the number field. The standard bound
\(\log|\Lambda|\ge-C h^*(\chi_w)h^*(-1)\log(3+D)\)
is the specialization of [Matveev's logarithmic-form theorem](https://www.mathnet.ru/eng/im314), in the form explicitly stated in [Bugeaud, Theorem 1.1, equation (1.2)](https://arxiv.org/pdf/2209.00275). A zero coefficient in (19) can be omitted. The linear form is nonzero because \(\chi_w\) is not a root of unity.

Dividing by \(D\) and comparing angle with chord length proves the uniform arithmetic estimate

$$
\boxed{
\min_{\zeta^{2D}=1}|\chi_w-\zeta|
\ge \exp[-C_2\log^2(R+2)]
\qquad(x\ne0).
}
\tag{20}
$$

A second estimate is needed before this can be used at the physical regulator. For \(\ell\equiv3,4\pmod5\), \(0\le t\le1/3\), the exact rational expression satisfies

$$
\mathcal R(A,B)
=-\rho_\ell(t)\nu^2e^{F_\ell(\nu,t)},
\qquad 0<c\le\rho_\ell(t)\le C,
\tag{21}
$$

where \(F_\ell\) is analytic on a fixed neighborhood of \(\nu=0\), uniformly over the four roots \(A_0\). Simultaneous inversion of \(A,B\) leaves \(\mathcal R\) unchanged. Since the limiting phases are on the unit circle, this gives

$$
F_\ell(-\bar\nu,t)=\overline{F_\ell(\nu,t)}.
$$

In particular \(F_\ell\) is real on the imaginary axis. A uniform derivative bound gives the sharper physical phase error

$$
\boxed{
\left|\frac{\mathcal R}{|\mathcal R|}-\chi_w\right|
\le C|\operatorname{Re}\nu|
=C\frac{|x|}{kR}.
}
\tag{22}
$$

Thus (20) cannot be used without comparison to (22). This is the point that prevents the following theorem from being asserted for all growing anisotropic labels.

Choose \(c_0>0\) small enough that

$$
C_2\log^2(R+2)\le\tfrac14\log k
$$

whenever \(\log(R+2)\le c_0\sqrt{\log k}\). The arithmetic margin in (20) is then at least \(k^{-1/4}\), whereas (22) is \(O(k^{-1})\). Hence, uniformly in this region,

$$
\boxed{
|\mathcal R-Z|
\ge ck^{-1/4}(|\mathcal R|+|Z|).
}
\tag{23}
$$

The height condition needed for (13)--(14) holds automatically for sufficiently large \(k\), because \(R\le\exp(c_0\sqrt{\log k})\). Equations (10), (13), (15), and (23) give polynomial lower and upper bounds for all nonprotected modes, with absolute exponents.

## Purely imaginary direction

If \(x=0\), then \(m\) is divisible by ten and \(r=m/10\). Now \(\nu\) is purely imaginary, so both \(A\) and \(B\) in (6) lie exactly on the unit circle. The ratio in (16) is real before squaring: its four unit-circle phase factors cancel. Consequently

$$
\boxed{\mathcal R(A,B)\in\mathbb R_{\ge0}}
\tag{24}
$$

at every actual value where it is defined. There is no phase perturbation to estimate.

Equations (5)--(6) also give the exact spectral phase

$$
\frac Z{|Z|}=e^{-2\pi ia\ell/m}.
\tag{25}
$$

In either dangerous class \(\ell\equiv3,4\pmod5\), one has \(0<\ell<m\). Since \(a\) is prime to \(m\), this phase is separated from the positive real ray by at least \(c/m\). Therefore

$$
\boxed{
|\mathcal R-Z|\ge\frac c m(|\mathcal R|+|Z|).
}
\tag{26}
$$

By (4), \(m\le C\sqrt k\), so this is again a polynomial margin. The uniform analytic estimates now prove all nonprotected-mode bounds whenever \(H\ge C_0\log k\), without an upper restriction of subpolynomial size on \(R\).

## Protected mode and complete product

In either region, the protected set remains exactly

$$
\mathscr P_k
=\{1\le n<k:k\mid(m/5)n\},\qquad
|\mathscr P_k|=\gcd(k,m/5)-1\le m/5.
\tag{27}
$$

The exact series (20)--(23) of [the fixed-wall proof](finite-beta-cyclic-wall-regulator.md) has the common factor \((Z-1)^4\) in its determinant, before the remainder is estimated. Since \(|Z|=1\) on this set, all other series denominators are bounded uniformly for sufficiently small \(|P|\). Its first term remains the nonzero \((i,j)=(1,2)\) term. Consequently that proof strengthens uniformly to

$$
c_{k,n}=\omega^{-3}P^3T(A,Z)[1+O(P)],
\qquad
c|Z-1|^4\le|T(A,Z)|\le C|Z-1|^4.
\tag{28}
$$

Here the constants are independent of the order of the root of unity \(Z\). Equation (9) supplies \(|Z-1|\ge c/m\), so

$$
\left|\log|c_{k,n}|\right|
\le C\left(\frac{k}{R}+\log k\right)
\qquad(n\in\mathscr P_k).
\tag{29}
$$

This controls all protected modes together because

$$
|\mathscr P_k|\frac{k}{R}
\le C\frac{km}{R}
\le Ck.
\tag{30}
$$

The last bound uses \(R\ge m^2y^2\) and \(m\ge5\). Every other mode has polynomial bounds in \(k\), with absolute exponents, by the preceding sections. Summing their logarithms and then adding (29)--(30) proves (2). This proof retains the protected nome factors even when their number grows.

## Localization for an arbitrary deep wall

The phase restriction can be avoided for all but at most \(4m\) characters. Assume only \(H\ge C_0\log k\), and work on a dangerous lower-edge interval where \(\ell\) is fixed. Regard \(J\) temporarily as continuous, with \(t=J/k\), and put

$$
\mathcal L_\ell(J)
=\log|\mathcal R(A,B)|+\frac{\beta J}{R}.
\tag{31}
$$

The positive coefficient in (21) is a constant times \((b-t)^2\), with \(b=2\) for \(\ell\equiv3\), and \(b=1\) for \(\ell\equiv4\). Differentiating the analytic remainder gives

$$
\mathcal L_\ell'(J)
=\frac\beta R-\frac{2}{k(b-J/k)}
+O\!\left(\frac{1}{k^2\sqrt R}\right).
\tag{32}
$$

On \(0\le J\le J_*\le k/3\), the second term has magnitude at most \(3/k\). The shortest-vector bound (4) gives

$$
\frac\beta R\ge\frac{\pi\sqrt3}{k},
\qquad
\boxed{\frac cR\le\mathcal L_\ell'(J)\le\frac CR}
\tag{33}
$$

for all sufficiently large \(k\). Thus there is at most one continuous radial crossing in each such interval.

Within an interval of fixed \(\ell\), actual values of \(J\) are spaced by \(m\). Select the nearest actual mode on each side of the crossing; if no crossing lies in the interval, select the endpoint mode nearest to it. There are at most two selected modes per interval. Every other mode satisfies

$$
|\mathcal L_\ell(J)|\ge c m/R.
$$

Comparison of moduli alone then gives

$$
\boxed{
|\mathcal R-Z|
\ge c\min(m/R,1)(|\mathcal R|+|Z|)
\ge\frac c k(|\mathcal R|+|Z|).
}
\tag{34}
$$

The last inequality uses (4) and \(m\ge5\). This is enough for polynomial coefficient bounds, independently of their phases. Include the selected lower-edge modes and their transpose partners in \(\mathscr E_{k,s}\). There are at most \(4m\) of them. They lie only in classes \(3,4\) or their partners, so the protected modes in (27) remain in the retained product. Equations (13)--(15), (28)--(30), and (34) prove (3).

The remaining exceptional characters are therefore explicit radial transition modes, not an uncontrolled positive fraction of the spectrum. Their possible phases and near-zero values still require an argument. A zero or extremely small factor in this set cannot be excluded by a count alone.

## Remaining region

The results establish uniform zero quadratic determinant cost for slowly growing wall length and for all sufficiently deep purely imaginary wall cusps. In the general deep wall, they reduce the missing product estimate to at most \(O(\sqrt k)\) explicitly identified factors.

For larger anisotropic \(R\), the Baker margin (20) may be smaller than the actual phase displacement (22). The present argument neither replaces that displacement by zero nor assumes that a generic phase separation persists. Wall heights below \(C_0\log k\) also require a uniform perturbative or resolved spectral argument beyond the deep-cusp expansion used here. The full growing-wall determinant, its normal source jet, and the physical grouped trace remain open outside the stated regions.
