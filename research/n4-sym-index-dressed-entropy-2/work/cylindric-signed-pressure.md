# Cylindric signed return

Date: 2026-10-28. Tenth analytic batch. **The complete unstable-family pressure remains open.** This route gives an exact conditional periodic Schur representation and a quantitative deletion of a growing range of its actual signed returns. All return orders through a constant times \(N/\log N\) are exponentially small. One explicitly defined higher-return remainder still carries the unresolved canonical growth. The new derivation awaits independent review.

The full unit entry, problem input, source authority, and ninth continuation were read. The Markdown style skill was applied. The work is exploratory; it does not independently audit earlier proofs, edit the shared report, or make a numerical scan.

## Quantitative result

Use the exact physical family
\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\qquad p=te^{-i\pi/4},\qquad q=rte^{-i\pi/4},
\qquad t\in\{1/4,2/9\}.
\tag{1}
\]
Let \(h_m\), \(g_m=(1-x^m)h_m\), and \(f_m=x^m+g_m\) be the complete physical source. Retain the existing odd marker
\[
h_m^{(\lambda)}=
\begin{cases}
h_m,&m\text{ even},\\
\lambda h_m,&m\text{ odd},
\end{cases}
\qquad
\mathcal R=\{0\le\Re\lambda\le3/2,\ |\Im\lambda|\le1/2\}.
\tag{2}
\]
The full original singlet subtraction remains unmarked. With
\[
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
Z_\lambda=\prod_{m\ge1}(1-h_m^{(\lambda)})^{-1},
\]
the exact canonical return is
\[
H_N(\lambda)=\frac{e^G D_N(x)I_N^{(\lambda)}}{Z_\lambda}.
\tag{3}
\]
In particular, \(\lambda=1\) is the complete original \(SU(N)\) index, not a one-mode model.

Put \(Q=N\delta\). For \(0<\delta\le1/100\) and
\[
Q\ge8\log(384/\delta^3),
\tag{4}
\]
define
\[
M_{N,\delta}=\left\lfloor\frac{N\delta}{1440}\right\rfloor.
\tag{5}
\]
There is an exact higher-return functional \(\mathscr R_{N,M}^{(\lambda)}\), defined in (15) below, such that
\[
\boxed{
\sup_{\lambda\in\mathcal R}
\left|H_N(\lambda)-1-\mathscr R_{N,M_{N,\delta}}^{(\lambda)}\right|
\le\frac{24}{\delta}e^{-N\delta/4}.
}
\tag{6}
\]
At the physical point alone, the larger cutoff
\[
M_{N,\delta}^{\mathrm{phys}}
=\left\lfloor\frac{N\delta}{96}\right\rfloor
\tag{7}
\]
satisfies the same error bound.

The subsequent [canonical-growth refinement](canonical-return-growth.md), using the exact contraction and damping proved below, improves the source constant to five on
\[
\Omega_*=[0,11/10]+i[-1/20,1/2].
\tag{7a}
\]
Thus the identical argument gives (6) uniformly on \(\Omega_*\) with the stronger cutoff
\[
J_{N,\delta}=\left\lfloor\frac{N\delta}{40}\right\rfloor.
\tag{7b}
\]
This domain still contains the physical point \(\lambda=1\) in its interior. Its separate source certificate and completed boundary estimates are retained in the linked route.

For \(\delta_N=1/\log(N+e)\), these assertions hold through every sufficiently large integer rank. The error is exponentially small on the \(N/\log N\) scale, and the deleted range grows as \(N/\log N\). The return order in (5) counts particles beyond a Schur wall; it is not the gauge rank, a source-degree cutoff, or a number of scalar contact strings.

The theorem does not bound \(\mathscr R_{N,M}\). In particular, it gives no full amplitude, zero-pressure theorem, or original four-charge coefficient-window estimate by itself.

## Exact conditional process

For independent standard complex Gaussian variables \(Z_m\), set
\[
a_m=\sqrt{m(1-x^m)h_m^{(\lambda)}}\,Z_m,
\qquad
b_m=\sqrt{m(1-x^m)h_m^{(\lambda)}}\,\overline{Z_m},
\]
\[
V(z)=\sum_{m\ge1}\frac{a_mz^m+b_mz^{-m}}m.
\]
The two square roots are the same. Let
\[
F_{N,\lambda}(Z)
=\frac{[s^N]\det(1+sD_xT(e^V))}
{x^{N(N-1)/2}/(x;x)_N}.
\tag{8}
\]
This is the original canonical coefficient before Gaussian averaging. The [conditional-process companion](cylindric-periodic-source.md) proves by finite-wedge Cauchy–Binet that
\[
F_{N,\lambda}
=(x;x)_N
\sum_{\substack{\alpha\subset\beta\\\ell(\beta)\le N}}
x^{|\alpha|}s_{\beta/\alpha}(a)s_{\beta/\alpha}(b).
\tag{9}
\]
The outer partition carries the wall. The unrestricted period-one sum equals
\[
\frac1{(x;x)_\infty}
\exp\left[\sum_m h_m^{(\lambda)}|Z_m|^2\right].
\tag{10}
\]
Thus the original problem is a signed periodic Schur gap conditioned on the complete Gaussian field. This use of a conditional process is consistent with the [direct-transfer obstruction](cylindric-fermion-criterion.md): the already-averaged physical source is not one ordinary Gaussian fermion transfer.

Define the normalized complex Gaussian tilt
\[
d\nu_\lambda
=Z_\lambda^{-1}
\exp\left[\sum_mh_m^{(\lambda)}|Z_m|^2\right]d\gamma.
\tag{11}
\]
The existing [odd-marker theorem](../tmp/unstable-clock-return.md) gives
\[
\Re(1-h_m^{(\lambda)})\ge1/10,
\qquad |h_m^{(\lambda)}|\le\frac{64}{5}t^m
\tag{12}
\]
on (2) for \(r\ge99/100\). The tilt is therefore regular throughout the domain used in (6).

After transposition of the partitions in (9), the wall is absence of Maya particles from \(L_N=\{N+1/2,N+3/2,\ldots\}\). Let \(\mathsf K_{c,Z}\) be the conditional periodic Schur kernel of the companion, and put
\[
\Theta(c;x)=\sum_{j\in\mathbb Z}c^jx^{j^2/2},
\qquad
\mathcal D_N(c,Z)=\det(1-\mathsf K_{c,Z})_{\ell^2(L_N)}.
\]
The canonical gap is \([c^0]\Theta(c;x)\mathcal D_N(c,Z)\). Consequently
\[
\boxed{
H_N(\lambda)=C_N(x)
\int[c^0]\,\Theta(c;x)\mathcal D_N(c,Z)\,d\nu_\lambda(Z),
\qquad
C_N(x)=\frac{(x;x)_N}{(x;x)_\infty}.
}
\tag{13}
\]
The charge coefficient in (13) is taken before the Gaussian integral. A fixed value of the charge fugacity does not replace it.

## Ordered remainder

At each fixed field, the kernel on \(L_N\) is trace class and its Fredholm expansion converges. Write its order-\(n\) coefficient as \(d_{N,n}(c,Z)\), with \(d_{N,0}=1\). For a finite \(M\), define the canonical fieldwise tail
\[
\mathcal T_{N,>M}(Z)
=[c^0]\,\Theta(c;x)
\left(\mathcal D_N(c,Z)-\sum_{n=0}^M d_{N,n}(c,Z)\right).
\tag{14}
\]
The exact higher-return functional used in (6) is
\[
\boxed{
\mathscr R_{N,M}^{(\lambda)}
=C_N(x)\int\mathcal T_{N,>M}(Z)\,d\nu_\lambda(Z).
}
\tag{15}
\]
This is a convergent fieldwise Fredholm remainder with the stated order of operations. Its Gaussian integrability follows from the integrable original canonical coefficient and the finite collection of integrable return coefficients subtracted from it. No interchange of the Gaussian integral with the unrestricted infinite return sum is asserted. In particular, (15) is not defined by an unproved absolutely convergent sum of Gaussian-averaged coefficients.

For each finite order, all integrals can be completed. Use
\[
|z_i|=e^{\delta/4},\qquad |w_i|=e^{-\delta/4},\qquad |c|=1,
\]
and put
\[
S_N(q)=\frac{q^{N+1/2}}{1-q},\qquad
\kappa_c(z,w)=\sum_{j\in\mathbb Z+1/2}
\frac{(z/w)^j}{1+(cx^j)^{-1}}.
\]
The integrated order-\(n\) term is
\[
\begin{split}
T_{N,n}^{(\lambda)}
={}&\frac{(-1)^n}{n!}[c^0]\,\Theta(c;x)
\oint\prod_{i=1}^n
\left[\frac{dz_i}{2\pi iz_i}\frac{dw_i}{2\pi iw_i}
S_N(w_i/z_i)\right]\\
&\quad\times
\det[\kappa_c(z_i,w_j)]_{i,j=1}^n\,
\mathcal E_n^{(\lambda)}(z,w),
\end{split}
\tag{16}
\]
where the Gaussian contraction is exactly
\[
\mathcal E_n^{(\lambda)}
=\exp\left[-\sum_{m\ge1}
\frac{v_m^{(\lambda)}A_mB_m}{m(1-x^m)}\right],
\qquad
v_m^{(\lambda)}=\frac{h_m^{(\lambda)}}{1-h_m^{(\lambda)}},
\tag{17}
\]
\[
A_m=\sum_i(z_i^m-w_i^m),\qquad
B_m=\sum_i(z_i^{-m}-w_i^{-m}).
\]
Every scalar and regular mode is present in (16)–(17). The result follows from a linear Gaussian integral for each mode, so completing any finite number of return orders is valid even though the complete averaged return need not be determinantal.

## Resonant sign

The sign in (17) is useful. For \(m=4j\), put \(a=t^{4j}\), \(b=r^{4j}\), and \(\sigma=(-1)^j\). Then
\[
v_{4j}
=\frac{a[2-\sigma(1+b)-(1-b)a]}{(1-a)^2}
=\begin{cases}
\displaystyle\frac{a[(3-a)+b(1+a)]}{(1-a)^2},&j\text{ odd},\\[6pt]
\displaystyle\frac{(1-b)a}{1-a},&j\text{ even}.
\end{cases}
\tag{18}
\]
These are positive real numbers at \(r<1\). They are unmarked in (2), and \(1-x^{4j}=1-r^{4j}>0\).

Write \(z_i=e^{\delta/4}e^{i\theta_i}\), \(w_i=e^{-\delta/4}e^{i\phi_i}\), and for a fixed mode set
\[
\rho_m=e^{m\delta/4},\qquad
U_m=\sum_i e^{im\theta_i},\qquad
V_m=\sum_i e^{im\phi_i}.
\]
Direct multiplication gives
\[
\Re(A_mB_m)
=|U_m-V_m|^2-(\rho_m-\rho_m^{-1})^2\Re(U_m\overline{V_m})
\ge-n^2(\rho_m-\rho_m^{-1})^2.
\tag{19}
\]
Moreover,
\[
\frac{(\rho_m-\rho_m^{-1})^2}{1-e^{-m\delta}}
=e^{m\delta/2}\tanh(m\delta/4)
\le\frac{m\delta}{4}e^{m\delta/2}.
\tag{20}
\]
The apparent resonant \(1/\delta\) loss in a termwise modulus bound is therefore absent. The complete resonant contribution to \(\log|\mathcal E_n|\) is at most
\[
\frac{\delta n^2}{4}\sum_{4\mid m}v_m e^{m\delta/2}
\le\frac{\delta n^2}{124}.
\tag{21}
\]

For nonmultiples of four, \(|1-x^m|\ge1\). The physical envelope is \(|v_m|\le8t^m\); on (2), (12) gives \(|v_m^{(\lambda)}|\le128t^m\). Also \(|A_mB_m|\le4n^2e^{m\delta/2}\). The [complete-mode companion](cylindric-gaussian-bound.md) proves the conservative uniform bounds
\[
\boxed{
|\mathcal E_n^{(1)}|\le e^{11n^2},\qquad
\sup_{\lambda\in\mathcal R}|\mathcal E_n^{(\lambda)}|\le e^{172n^2}.
}
\tag{22}
\]
For the estimates below it is convenient to round these constants up to \(C=12\) and \(C=180\), respectively.

The damping does not extend to every physical mode. At \(r=1\), direct substitution gives
\[
\Re\frac{v_1}{1-i}
=-\frac{t[(1+\sqrt2)(1-t^2)+t(1+t^2)]}{(1+t^2)^2}<0.
\tag{22a}
\]
Thus the nonresonant interaction can amplify a return configuration. Equation (19) cannot be used as an all-mode positive-energy argument.

## Growing-order estimate

On the contours in (16), the elementary half-integer series estimate gives
\[
|\kappa_c(z,w)|
\le2\sum_{j\ge0}
\frac{e^{-\delta(j+1/2)/2}}{1-e^{-\delta(j+1/2)}}
\le\frac{32}{\delta^2}.
\tag{23}
\]
Indeed, both denominators and the resulting geometric series are bounded using \(1-e^{-\delta/2}\ge\delta/4\). There is no charge pole on \(|c|=1\), since the thermal levels are half-integers.

Also,
\[
|S_N(w/z)|\le\frac4\delta e^{-N\delta/2},
\qquad
\sup_{|c|=1}|\Theta(c;x)|
\le1+\sqrt{2\pi/\delta}\le\frac4{\sqrt\delta}.
\tag{24}
\]
Hadamard's determinant inequality, followed by \(n!\ge(n/e)^n\), proves
\[
\boxed{
|T_{N,n}^{(\lambda)}|
\le\frac4{\sqrt\delta}
\exp\left[-\frac{nN\delta}{2}+Cn^2
+n\log(384/\delta^3)\right].
}
\tag{25}
\]
Use \(C=180\) for the whole rectangle and \(C=12\) at the physical point. This bound is for each completed signed order after Gaussian contraction; it is not a positive norm of the uncontracted physical kernel.

If \(n\le N\delta/(8C)\) and (4) holds, the second and third terms in the exponent are each at most \(nN\delta/8\). Hence
\[
\sum_{n=1}^{\lfloor N\delta/(8C)\rfloor}|T_{N,n}^{(\lambda)}|
\le\frac8{\sqrt\delta}e^{-N\delta/4}.
\tag{26}
\]
Finally,
\[
|C_N(x)-1|\le\frac8\delta e^{-N\delta},
\qquad |C_N(x)|\le2
\tag{27}
\]
under the same conservative large-\(Q\) condition. For example, expand the logarithm of the tail Euler product and use
\[
\sum_{j>N}\frac{r^j}{1-r^j}
\le\frac{4}{\delta}e^{-N\delta}.
\]
Substituting (26)–(27) into the exact finite decomposition of (13) proves (6)–(7).

## Remaining return

The existing rectangle quantity
\[
b_N=\log\max\{1,\sup_{\lambda\in\mathcal R}|H_N(\lambda)-1|\}
\]
can now be assigned entirely to (15), up to the exponentially small error in (6). In particular, every fixed return sector and the whole range (5) are excluded as a source of quadratic growth. A subquadratic bound for the completed higher-return functional would give the desired zero slice pressure through the existing harmonic continuation theorem. Such a bound is not proved here.

There is an exact alternative form of a fixed return sector. Canonical Frobenius summation combines the thermal coefficient with (17) into a vacuum Cauchy determinant times the interaction with mode
\[
\frac{f_m}{1-f_m}
=\frac{x^m+v_m}{1-x^m}.
\tag{28}
\]
This is the usual dual-mode structure of finite-rank return expansions. It confirms that charge extraction and the scalar bath have not disappeared; it does not provide a convergent modulus bound for the high-return sum. For the quantitative result above, retaining the thermal kernel as in (23) preserves more scalar cancellation than bounding the factors of (28) separately.

The resonant damping in (19) favors equality of the two fourth-power pushforwards of the return angles. It leaves redistribution among the four root sheets. The complete signed sheet sum has not been evaluated. The constructive contact hierarchy controls a different signed grouping; its short-string deficit is not identified with the return order in (16).

The companion also gives an exact four-strip factorization of the native telescope and the all-mode fused bound
\[
\left|\prod_{a=0}^3W_x(x^az)\right|\le e^{38\delta/3},\qquad |z|=1.
\]
There is no uniform inverse near the scalar zero, so this fused modulus cannot replace the finite wall. The direct-source Plücker defect remains bounded below by \(77/5000\), ruling out another shortcut in which the completed Gaussian average is silently treated as one ordinary free-fermion transfer.

The strongest result of this route is therefore the actual signed growing-return deletion (6), with the exact remainder (15). The full unstable amplitude, its quadratic pressure, a full phase neighborhood estimate, and the original shrinking four-charge window remain unresolved.
