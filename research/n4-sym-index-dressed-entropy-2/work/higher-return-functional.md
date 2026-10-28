# Higher-return field localization

Date: 2026-10-28. Eleventh analytic batch, baseline `036ef08`. **The complete higher canonical return has zero added-one quadratic pressure on the actual cylinder \(|Z_1|\le N\sqrt\delta\), with every other Gaussian field unrestricted. Its outer first-mode tail \(|Z_1|>5N\) is exponentially small on the quadratic scale.** A separate, enlarged analytic field core gives an exponentially small entire higher tail and permits bounded angular masks. These statements retain canonical extraction before averaging; none interchanges an uncontrolled unrestricted Fredholm sum with Gaussian integration. The exact bounded first-mode annulus remains unestimated. An inward four-step Schur-complement equation retains the Hardy boundary, and an explicit crossed pole explains why the new linear-source annulus debit cannot be inserted without contact terms. The full unstable pressure remains open. These new derivations await independent review.

The unit entry was reread in full, together with the tenth continuation. This exploration uses the exact [conditional periodic source](cylindric-periodic-source.md), the [ordered return functional](cylindric-signed-pressure.md), the [refined marker domain](canonical-return-growth.md), and the [linear-source annulus debit](toeplitz-annulus-debit.md). It does not audit old proofs or replace the original source by a one-mode model.

## Complete high-tail core

Retain the physical family
\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rte^{-i\pi/4},
\qquad t\in\{1/4,2/9\},
\]
\[
f_m=x^m+(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]
Use the odd marker \(h_m^{(\lambda)}=\lambda h_m\) for odd \(m\), and \(h_m^{(\lambda)}=h_m\) for even \(m\), on
\[
\Omega_*=[0,11/10]+i[-1/20,1/2].
\]
Set
\[
H_m=
\begin{cases}
\frac54|h_m|,&m\text{ odd},\\
|h_m|,&m\text{ even}.
\end{cases}
\]
Then \(|h_m^{(\lambda)}|\le H_m\le10t^m\). The complete tilted Gaussian measure is
\[
d\nu_\lambda(Z)
=Z_\lambda^{-1}e^{\sum_mh_m^{(\lambda)}|Z_m|^2}d\gamma(Z),
\qquad
Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1}.
\tag{2}
\]
The established source margin gives \(\Re(1-h_m^{(\lambda)})\ge1/10\) when \(r\ge99/100\). In particular, \(\sup_{\lambda\in\Omega_*}\|\nu_\lambda\|_{\rm TV}\le C_t\), uniformly in sufficiently small \(\delta\).

The new radial field norm is
\[
\boxed{
\mathcal B_\delta(Z)
=2\sum_{4\nmid m}e^{m\delta/4}
\sqrt{\frac{H_m}{m}}\,|Z_m|
+\frac{\sqrt\delta}{2}
\sum_{4\mid m}e^{m\delta/4}\sqrt{h_m}\,|Z_m|.
}
\tag{3}
\]
Here \(h_m>0\) for \(4\mid m\) on the strict inward physical family. The square root in the second sum is therefore real. The norm is independent of \(\lambda\), and every physical source mode is included.

Put
\[
Q=N\delta,\qquad
J=\lfloor Q/40\rfloor,\qquad
\mathfrak C_{N,\delta}=\{\mathcal B_\delta\le Q/16\}.
\tag{4}
\]
Let \(\mathcal T_{N,>J}^{(\lambda)}(Z)\) be the canonically extracted, fieldwise convergent Fredholm remainder of the existing return theorem. Define
\[
\mathscr R_{N,J}^{\rm core}(\lambda)
=C_N(x)\int\mathbf1_{\mathfrak C_{N,\delta}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z),
\qquad
C_N(x)=\frac{(x;x)_N}{(x;x)_\infty}.
\tag{5}
\]
For \(0<\delta\le1/100\) and
\[
Q\ge8\log(2048\delta^{-4}),
\tag{6}
\]
with \(N\) also large enough that \(|C_N(x)|\le2\), one has
\[
\boxed{
\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{\rm core}(\lambda)|
\le 8C_t\delta^{-1/2}
\exp\!\left[1-\frac{Q^2}{160}\right].
}
\tag{7}
\]
This controls every return order above \(J\) on one actual Gaussian field region. It is not an enlargement of the return cutoff. At \(\delta_N=1/\log(N+e)\), the estimate holds through every sufficiently large integer rank and has exponent \(-cN^2/\log^2N\).

## Conditional kernel bound

For fixed \(Z\), write
\[
a_m=\sqrt{m(1-x^m)h_m^{(\lambda)}}Z_m,
\qquad
b_m=\sqrt{m(1-x^m)h_m^{(\lambda)}}\overline{Z_m},
\]
and use the conditional periodic-Schur multiplier
\[
\mathcal F_Z(z)=
\exp\!\left[
\sum_{m\ge1}\frac{(-1)^{m-1}(a_mz^m-b_mz^{-m})}
{m(1-x^m)}
\right].
\tag{8}
\]
Its coefficient in mode \(m\), apart from the harmless sign, is
\[
\alpha_m=
\frac{\sqrt{h_m^{(\lambda)}}}{\sqrt{m}\sqrt{1-x^m}}.
\]
For \(4\nmid m\), \(|1-x^m|\ge1\). On both circles \(|z|=e^{\pm\delta/4}\), the absolute real part of that mode in \(\log\mathcal F_Z\) is at most
\[
2e^{m\delta/4}\sqrt{H_m/m}\,|Z_m|.
\tag{9}
\]

For \(4\mid m\), the coefficient \(\alpha_m\) is real because \(h_m>0\) and \(1-x^m=1-r^m>0\). With \(z=\rho e^{i\theta}\), its real part is
\[
\alpha_m(\rho^m-\rho^{-m})
\Re(Z_me^{im\theta}).
\]
The exact elementary identity
\[
\frac{(e^{m\delta/4}-e^{-m\delta/4})^2}
{1-e^{-m\delta}}
=e^{m\delta/2}\tanh(m\delta/4)
\le\frac{m\delta}{4}e^{m\delta/2}
\]
therefore gives the smaller bound
\[
\frac{\sqrt\delta}{2}e^{m\delta/4}\sqrt{h_m}\,|Z_m|.
\tag{10}
\]
This retains the resonant phase cancellation. In particular,
\[
\sup_{|z|=e^{\pm\delta/4}}
|\Re\log\mathcal F_Z(z)|
\le\mathcal B_\delta(Z).
\tag{11}
\]

The conditional kernel on \(L_N=\{N+1/2,N+3/2,\ldots\}\) is
\[
\mathsf K_{c,Z}(k,k')
=\oint\frac{dz}{2\pi iz}\oint\frac{dw}{2\pi iw}
z^{-k}w^{k'}
\frac{\mathcal F_Z(z)}{\mathcal F_Z(w)}
\kappa_c(z,w),
\]
\[
\kappa_c(z,w)=
\sum_{j\in\mathbb Z+1/2}
\frac{(z/w)^j}{1+(cx^j)^{-1}},
\qquad
|z|=e^{\delta/4},\quad |w|=e^{-\delta/4},\quad |c|=1.
\tag{12}
\]
The existing half-integer estimate is \(|\kappa_c|\le32\delta^{-2}\). Thus every matrix entry obeys
\[
|\mathsf K_{c,Z}(k,k')|
\le32\delta^{-2}
e^{2\mathcal B_\delta(Z)}e^{-\delta(k+k')/4}.
\]
Summing the nuclear norms of the matrix units, and using
\(1-e^{-\delta/4}\ge\delta/8\), yields
\[
\boxed{
\|\mathsf K_{c,Z}\|_1
\le2048\delta^{-4}
\exp\!\left[2\mathcal B_\delta(Z)-Q/2\right].
}
\tag{13}
\]
On (4), condition (6) makes this at most \(\epsilon=e^{-Q/4}\).

For any trace-class operator, the complete Fredholm tail satisfies
\[
\left|\det(1-K)-\sum_{n=0}^J(-1)^n\operatorname{Tr}(\wedge^nK)\right|
\le\sum_{n>J}\frac{\|K\|_1^n}{n!}
\le e^{\|K\|_1}\frac{\|K\|_1^{J+1}}{(J+1)!}.
\tag{14}
\]
The right side is bounded by \(\exp[1-Q(J+1)/4]\) on the core. The exact canonical coefficient is taken next. Since
\[
\sup_{|c|=1}|\Theta(c;x)|\le4/\sqrt\delta,
\]
the canonically projected complete tail has the same bound times \(4/\sqrt\delta\). Finally integrate it against (2), and use \(J+1>Q/40\), to obtain (7). Every infinite return sum in this proof remains inside a pointwise trace-class estimate. No Gaussian average of an unrestricted return series is used.

## Bounded angular mask on the core

The core estimate also survives arbitrary measurable angular masks of absolute value at most one in each return order. Keep the exact conditional contour coefficient before its Gaussian integral. Hadamard's inequality and the spatial geometric sum give the absolute bound
\[
\frac4{\sqrt\delta}
\exp\!\left[
n\left\{2\mathcal B_\delta-Q/2
+\log(384/\delta^3)\right\}
\right]
\tag{14a}
\]
for its canonically projected order \(n\), including any such mask. The factor \(n^{n/2}/n!\) has been bounded by \(e^n\); no positivity of the signed source is used. Under (4) and (6), the expression in braces is at most \(-Q/4\). Therefore the masked series over every \(n>J\) is absolutely convergent on the core and is bounded by
\[
\frac8{\sqrt\delta}e^{-Q^2/160}.
\tag{14b}
\]
After Gaussian integration and multiplication by \(C_N\), only the fixed factor \(2C_t\) is added. Consequently angular partitions of unity may be combined with the field-core split inside this same periodic representation. This interchange is justified only on the stated core; it does not justify a masked averaged return series on its field complement.

## Exact field complement

Define
\[
\boxed{
\mathscr R_{N,J}^{\rm field}(\lambda)
=C_N(x)\int\mathbf1_{\{\mathcal B_\delta>Q/16\}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z).
}
\tag{15}
\]
Both integrals exist: the full ordered tail is integrable by the original canonical representation, and (7) controls its core restriction. Equations (5) and (15) are an exact partition of the original higher-return current. Together with the tenth-batch deletion,
\[
\boxed{
H_N(\lambda)
=1+\mathscr R_{N,J}^{\rm field}(\lambda)
+O_t\!\left(
\delta^{-1}e^{-Q/4}
+\delta^{-1/2}e^{1-Q^2/160}
\right),
}
\tag{16}
\]
uniformly on \(\Omega_*\). The complete physical point \(\lambda=1\) is retained.

The mask itself is rare under the tilted Gaussian measure, but that does not bound its weighted return. To state the distinction explicitly, the coefficients in (3) have a uniform geometric envelope and \(\Re(1-h_m^{(\lambda)})\ge1/10\). A sufficiently small fixed \(\eta_t>0\) therefore gives
\[
\sup_{\lambda\in\Omega_*}
\int e^{\eta_t\mathcal B_\delta^2}|d\nu_\lambda|\le C_t,
\]
\[
\sup_{\lambda\in\Omega_*}
|\nu_\lambda|(\mathcal B_\delta>L)
\le C_t e^{-\eta_tL^2}.
\tag{17}
\]
For instance, write \(\mathcal B_\delta=\sum b_m|Z_m|\), use
\(\mathcal B_\delta^2\le(\sum b_m)\sum b_m|Z_m|^2\), and choose the exponential moment below half the smallest Gaussian quadratic coefficient. The geometric envelope controls the infinite product. The factor \(\mathcal T_{N,>J}\) in (15) has no corresponding bound on this exterior.

The full conditional gap on the core is \(1+O(\delta^{-1/2}e^{-Q/4})\), by the same argument with \(J=0\). Thus the original canonical core also has the stable signed amplitude, with the omitted stable Gaussian mass controlled by (17). For the SU normalization,
\[
D_N(x)I_N^{\rm core}
=e^{-G}Z_1\left[
1+O_t\!\left(e^{-c_tQ}+e^{-\eta_tQ^2/256}\right)
\right],
\tag{18}
\]
after harmless polynomial factors are absorbed for sufficiently large \(N\), where
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
G=\sum_m\frac{(1-x^m)h_m}{m}.
\]
Equation (18) is an actual part of the original Gaussian integral. Its exact complement remains in the original index.

## Comparison with the inherited core

The seventh-batch [central Gaussian theorem](gaussian-fermion-bound.md) uses
\[
W(Z)=\sum_m(e^{sm}+1)\sqrt{|h_m|}\,|Z_m|,
\qquad s=\tfrac12\log2,
\]
and the radius \(W\le N\delta^2/64\), uniformly over every physical phase. On the present quarter-root family, for \(\delta\le1/100\), the termwise bounds in (3) imply
\[
\mathcal B_\delta(Z)\le W(Z).
\tag{19}
\]
For the nonresonant terms, use
\(e^{sm}+1\ge2e^{sm/2}\), \(H_m\le(5/4)|h_m|\), and \(2e^{m\delta/4}\sqrt{5/(4m)}\le2e^{sm/2}\). Resonant terms are smaller by (10). Thus the old field ball is contained in the new one. Along the first Gaussian coordinate, the permitted radius grows by a factor proportional to \(1/\delta\); this is a strict asymptotic enlargement.

The two derivations use differently balanced Hubbard factors, so their conditional determinants need not agree pointwise. On a mask depending only on the \(|Z_m|\), their Gaussian integrals agree mode by mode: angular integration keeps equal powers of the two Hubbard legs, and both factorizations have product \((1-x^m)h_m\). Hence this comparison concerns actual radial-mask contributions, not an identification of distinct fixed-field kernels.

The new theorem has a narrower phase scope than the inherited full-torus theorem. It uses the exact quarter-root sign of every fourth-multiple mode and the specified odd-marker domain. It does not upgrade (18) to all physical phases.

## Unbounded first-mode cylinder

A different estimate removes a much larger portion of the actual higher-return current at the level of quadratic pressure. It completes every Gaussian mode \(m\ge2\) and the whole gauge integral before taking a modulus. It does not impose an analytic-norm bound on those fields.

For a radius \(L>0\), define
\[
H_{N,L}^{\rm cyl}(\lambda)
=C_N(x)\int\mathbf1_{\{|Z_1|\le L\}}
[c^0]\Theta(c;x)\mathcal D_N(c,Z)\,d\nu_\lambda(Z),
\tag{C1}
\]
where \(\mathcal D_N\) is the complete fieldwise Fredholm determinant. This is the original radial Hubbard mask. Gaussian angular integration keeps equal powers of the two first-mode legs, so the masked gauge integrand remains central-phase invariant and has the original SU/U correspondence.

Put \(g_1^{(\lambda)}=(1-x)h_1^{(\lambda)}\). Completing every Gaussian mode \(m\ge2\) in the original fixed-rank integral gives the exact formula
\[
\boxed{
H_{N,L}^{\rm cyl}(\lambda)
=\frac{(x;x)_N}{Z_\lambda}
\int_{|z|\le L}\frac{d^2z}{\pi}e^{-|z|^2}
\mathcal Q_N^{(\lambda)}(z),
}
\tag{C2}
\]
\[
\begin{aligned}
\mathcal Q_N^{(\lambda)}(z)
=\int_{U(N)}\exp\Bigg[&
x|\operatorname{Tr}U|^2
+\sqrt{g_1^{(\lambda)}}
\{z\operatorname{Tr}U+\overline z\operatorname{Tr}U^{-1}\}\\
&+\sum_{m\ge2}\frac{f_m^{(\lambda)}}m
|\operatorname{Tr}U^m|^2
\Bigg]dU.
\end{aligned}
\tag{C3}
\]
The same square root is used in the two linear terms. The original unmarked SU subtraction is already accounted for in the normalization \(H_N=e^G D_N I_N^{(\lambda)}/Z_\lambda\). Formula (C2) follows from a fixed-rank Gaussian integral; it does not expand the higher-return tail.

The complete bath in (C3) is confined in the required real comparison. Define
\[
a_m=\max\{0,\Re f_m^{(\lambda)}\},\qquad m\ge2.
\]
For \(4\nmid m\), \(m\ge2\), one has \(\Re x^m\le0\), and
\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le\frac{352}{75}t^m,
\]
\[
a_m\le|g_m^{(\lambda)}|
\le\frac{176}{15}t^m<12t^m\le r^{m/2}.
\tag{C4}
\]
The final inequality follows from
\(12t^2e^\delta\le(3/4)e^{1/100}<1\).
For \(4\mid m\), the physical source is unmarked and real, with
\[
f_m=r^m+(1-r^m)h_m,\qquad0<h_m\le8t^m.
\]
Since \(16(t e^{\delta/2})^m\le1\) for \(m\ge4\),
\[
h_m\le\frac{r^{m/2}}2
\le\frac{r^{m/2}}{1+r^{m/2}},
\qquad
0<f_m\le r^{m/2}.
\tag{C5}
\]
Thus \(0\le a_m\le e^{-m\delta/2}<1\) for every \(m\ge2\), uniformly on \(\Omega_*\).

For any nonnegative sequence \(a_m<1\) with convergent product, symmetric-group character orthogonality gives
\[
\int_{U(N)}
\exp\left[\sum_{m\ge2}\frac{a_m}{m}
|\operatorname{Tr}U^m|^2\right]dU
\le\prod_{m\ge2}(1-a_m)^{-1}
\le\exp\!\left[\frac{\pi^2}{3\delta}\right].
\tag{C6}
\]
Indeed, in the power-sum expansion the finite-row character sum is bounded by the unrestricted orthogonality sum \(z_\rho\); its remaining partition sum is exactly the product in (C6). This controls the complete bath, including its approach to the fourth-root modes.

Now \(\Re x=0\) and \(|g_1^{(\lambda)}|\le5\). The real part of the linear term in (C3) is therefore at most \(2\sqrt5 N|z|\). Using \(|(x;x)_N|\le e^{1/\delta}\) and the uniform nonzero bath normalization gives
\[
\boxed{
\sup_{\lambda\in\Omega_*}|H_{N,L}^{\rm cyl}(\lambda)|
\le C_t\exp\!\left[
2\sqrt5 NL+\frac{1+\pi^2/3}{\delta}
\right].
}
\tag{C7}
\]
This bound includes the unrestricted Gaussian integral of every higher mode and every gauge configuration.

To identify the same higher-return functional, define
\[
\mathscr R_{N,J}^{\rm cyl}(\lambda;L)
=C_N(x)\int\mathbf1_{\{|Z_1|\le L\}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z).
\tag{C8}
\]
It equals (C1) minus the zeroth and the finitely many first \(J\) conditional Fredholm coefficients, with their canonical extraction retained. Each of these finite orders can be integrated directly. Completing modes \(m\ge2\) produces their exact Gaussian contraction. Its conservative modulus bound is \(e^{180n^2}\), by the same complete-mode envelope and resonant sign used in the existing return theorem. For the first mode left inside the mask, (9) gives
\[
\left|\prod_{i=1}^n
\frac{\mathcal F_{Z_1}(z_i)}{\mathcal F_{Z_1}(w_i)}\right|
\le e^{7nL}.
\]
Consequently the masked integrated order \(n\) obeys
\[
|T_{N,n}^{\rm cyl}(\lambda;L)|
\le C_t\delta^{-1/2}
\exp\!\left[
-nQ/2+180n^2+7nL
+n\log(384/\delta^3)
\right],
\qquad1\le n\le J.
\tag{C9}
\]
Only a finite collection of such coefficients is subtracted; no unrestricted averaged expansion is needed.

Take \(\delta_N=1/\log(N+e)\) and any deterministic \(L_N=o(N)\). Equations (C7)–(C9), \(J=O(N\delta_N)\), and the bounded zeroth-order masked mass imply
\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\!\left(
1+\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{\rm cyl}(\lambda;L_N)|
\right)=0.
}
\tag{C10}
\]
In particular one may take the explicit radius
\[
L_N=N\sqrt{\delta_N}.
\tag{C11}
\]
This is an evaluated added-one pressure of a complete higher-return family, not merely an upper bound for a fixed number of return orders. It does not claim a stable nonzero amplitude for that family.

The complementary current is exactly
\[
\boxed{
\mathscr R_{N,J}^{\rm first\ exterior}(\lambda)
=C_N(x)\int\mathbf1_{\{|Z_1|>N\sqrt{\delta_N}\}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z).
}
\tag{C12}
\]
Its sum with (C8), at (C11), is the original ordered higher return. Therefore (C10) and the tenth-batch low-return deletion identify the original slice's lower and upper added-one quadratic pressures with those of (C12). This equality is obtained by the two triangle inequalities with a subquadratic error; the exterior rate itself is not evaluated.

The cylinder theorem uses completion of all higher Gaussian modes and the whole gauge integral in (C2)–(C6). It must not be intersected with a return-angle mask without a separate mixed estimate. The bounded-mask result (14b) applies to the smaller analytic field core, and has a different scope.

## Complete outer first-mode tail

The same original integral also controls the opposite radial end. Let \(H_{N,>5N}^{\rm cyl}\) denote (C1) with \(|Z_1|>5N\). In (C2), retain the first Gaussian decay instead of discarding it. For \(s\ge5N\),
\[
-s^2+2\sqrt5 Ns
\le-(25-10\sqrt5)N^2
-(10-2\sqrt5)N(s-5N).
\]
The radial Gaussian integral is bounded by a fixed constant times its first exponential. Because \(25-10\sqrt5>5/2\),
\[
\boxed{
\sup_{\lambda\in\Omega_*}
|H_{N,>5N}^{\rm cyl}(\lambda)|
\le C_t\exp\!\left[
-\frac52N^2+\frac{1+\pi^2/3}{\delta}
\right].
}
\tag{C13}
\]
All higher fields and the complete gauge integral remain included.

The same radial tail is negligible in the finitely many coefficients subtracted to define the actual higher return. The first-mode tilted Gaussian has real quadratic coefficient at least \(1/10\). For \(n\le J\), \(s\ge5N\),
\[
7ns\le\frac{7\delta}{200}s^2.
\]
Thus its radial integral is bounded by a fixed constant times
\[
\exp\!\left[-\left(\frac52-\frac{7\delta}{8}\right)N^2\right].
\]
Combining this with the higher-mode completion and the conditional kernel bound used in (C9), the full finite subtraction costs at most
\[
C_t(1+J)\delta^{-1/2}
\exp\!\left[
-\left(\frac52-\frac{7\delta}{8}\right)N^2
+180J^2+J\log(384/\delta^3)
\right].
\]
Consequently, for the exact ordered remainder
\[
\mathscr R_{N,J}^{\rm outer}(\lambda)
=C_N(x)\int\mathbf1_{\{|Z_1|>5N\}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z),
\]
one obtains
\[
\boxed{
\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{\rm outer}(\lambda)|
\le e^{-N^2}
\qquad\text{for all sufficiently large }N,
\quad \delta=\delta_N.
}
\tag{C14}
\]
Indeed, the terms \(180J^2\), \(J\log(384/\delta_N^3)\), and every displayed prefactor have logarithm \(o(N^2)\). This is an estimate of the complete high-return functional on the outer cylinder, obtained through the original integral and finitely many exact subtractions.

The unresolved pressure can therefore be assigned to the bounded first-mode annulus
\[
\boxed{
\mathscr R_{N,J}^{\rm ann}(\lambda)
=C_N(x)\int
\mathbf1_{\{N\sqrt{\delta_N}<|Z_1|\le5N\}}
\mathcal T_{N,>J}^{(\lambda)}(Z)\,d\nu_\lambda(Z).
}
\tag{C15}
\]
The exact partition into the inner cylinder, this annulus, and the outer cylinder, followed by (C10) and (C14), preserves both lower and upper added-one quadratic pressures of the original physical slice. The annular rate remains unestimated. The restriction against inserting an additional return-angle mask without a mixed estimate applies to this outer-tail argument as well.

## Inward four-step sewing

There is an exact functional equation retaining the entire Hardy boundary. At fixed field let
\[
K_Z=D_xT(e^V),\qquad
\Xi_Z(s)=\det(1+sK_Z),
\]
with \(V\) as in the conditional-source construction, before Gaussian integration. If \(S\) is the unilateral shift, Toeplitz translation gives
\[
S^*K_ZS=xK_Z,
\qquad
S^{*4}K_ZS^4=x^4K_Z.
\tag{20}
\]
Decompose the Hardy space into its first four levels and the remaining levels. Under the natural identification of the latter with the whole Hardy space,
\[
K_Z=\begin{pmatrix}
A_Z&B_Z\\ C_Z&x^4K_Z
\end{pmatrix},
\qquad \dim A_Z=4.
\]
Where the inverse exists, the exact Schur-complement equation is
\[
\boxed{
\Xi_Z(s)
=\Xi_Z(x^4s)
\det_{4}\!\left[
1+sA_Z-s^2B_Z(1+sx^4K_Z)^{-1}C_Z
\right].
}
\tag{21}
\]
The product on the right extends through every zero of \(\Xi_Z(x^4s)\); it is an equality of entire Fredholm determinants. It does not assume a zero-free source field. Equivalently, use Fredholm minors rather than the meromorphic inverse. Since \(x^4=r^4\), this is an inward equation at the actual radius, not a boundary substitution \(r=1\).

Writing the four-dimensional determinant formally near \(s=0\) as \(1+\sum_{j\ge1}\beta_j(Z)s^j\), canonical extraction gives the finite identity
\[
(1-x^{4N})e_N(K_Z)
=\sum_{j=1}^N
\beta_j(Z)x^{4(N-j)}e_{N-j}(K_Z).
\tag{22}
\]
Every coefficient in (22) is taken before the Gaussian integral. For a pure scalar source, the boundary determinant is exactly \(\prod_{a=0}^3(1+sx^a)\). For the complete source, the resolvent in (21) retains the higher boundary returns, including the nonzero quadratic Hardy contact evaluated in the prior companion. Gaussian averaging neither factors the product in (21) nor closes (22) into a scalar recursion. No rate is inferred from this functional equation alone.

## Annulus debit and crossed contact

The new [Toeplitz annulus debit](toeplitz-annulus-debit.md) controls a complete Haar integral with a one-body linear potential analytic in a fixed strip. It has no scalar pair denominator. The canonical return gas has cross-species denominators, and its real comparison energy is not the single-density quadratic form used by that theorem.

There is a precise pole obstruction to importing its fixed holomorphic graph unchanged. On the return contours write
\[
z=e^{\delta/4}e^{i\theta},\qquad
w=e^{-\delta/4}e^{i\phi}.
\]
Apply the same real analytic graph \(\vartheta\mapsto\vartheta+is u(\vartheta)\) to both species. At relative angle \(\phi-\theta=\pi/2\),
\[
\frac{w_s}{z_s}
=i\exp\!\left[-\frac\delta2
-s\{u(\theta+\pi/2)-u(\theta)\}\right].
\tag{23}
\]
If \(u\) is not \(\pi/2\)-periodic, the bracket has mean zero and a positive maximum. At any point where it is positive, (23) crosses the actual thermal pole \(w/z=x=ir\) at
\[
s_*=
\frac{\delta}{2\{u(\theta+\pi/2)-u(\theta)\}}.
\tag{24}
\]
Thus a fixed nonresonant graph crosses a contact after a step of order \(\delta\). The pole is not an artifact of a modulus bound.

For one return, retain all Gaussian-contracted source modes and put
\[
v_m^{(\lambda)}=\frac{h_m^{(\lambda)}}{1-h_m^{(\lambda)}},
\qquad
\theta_x(q)=(q;x)_\infty(x/q;x)_\infty.
\]
Before the overall return sign, its canonically projected integrand is
\[
\frac{dq}{2\pi iq}
\frac{q^{N+1}(x;x)_\infty^2}
{(1-q)\theta_x(q)}
\exp\!\left[
-\sum_m\frac{v_m^{(\lambda)}}{m(1-x^m)}
(2-q^m-q^{-m})
\right].
\tag{25}
\]
Since \(\theta_x'(x)=(x;x)_\infty^2/x\), its full-source residue at \(q=x\) is
\[
\boxed{
\frac{x^{N+1}}{1-x}
\exp\!\left[
\sum_m\frac{v_m^{(\lambda)}}m(x^{-m}-1)
\right]\ne0.
}
\tag{26}
\]
The exponential converges on the strict family by the complete geometric mode envelope. This single contact is small on the \(N\delta\) scale, but higher partial matchings and their boundary factors cannot be omitted when deforming a higher-return current.

A \(\pi/2\)-periodic graph avoids the crossing displayed in (24). Such a graph acts equally on root sheets with the same fourth-power base; for one coarse-neutral return it leaves the ratio \(w/z\) unchanged. Therefore this restricted deformation alone has no uniform nonresonant force debit on that family. A signed two-species theorem would need its own comparison energy and complete contact assembly. The one-body annulus theorem does not supply those facts.

## Remaining current

At the level of quadratic pressure, the actual remaining functional is now (C15), on the bounded first-mode annulus \(N\sqrt{\delta_N}<|Z_1|\le5N\), with every other Gaussian field unrestricted and with the canonical coefficient and fieldwise Fredholm tail retained in their original order. Its neutral inter-sheet interaction and Hardy boundary remain present. The four-step equation (21) is an exact additional interface, not an evaluated replacement for this current.

The analytic field complement (15) remains useful when retaining return-angle masks. The complete core deletion (7) and its robustness (14b) apply there without identifying different masks or interchanging an exterior averaged series. Neither result evaluates the remaining full unstable amplitude or an original four-charge coefficient window.
