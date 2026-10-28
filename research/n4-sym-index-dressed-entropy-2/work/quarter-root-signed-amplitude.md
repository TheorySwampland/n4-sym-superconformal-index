# Antipodal signed amplitude and the quarter-root canonical gap

Date: 2026-10-28. Seventh analytic batch. Status: a complete, uniform, nonzero signed amplitude on an antipodal scalar arc, a full-circle polynomial-cost vacuum extraction theorem, and a quantified remaining quarter-root obstruction. All physical modes, transverse phases, and Gaussian rare fields are retained. The new derivations await separately commissioned review; no numerical scan, shared-report edit, or commit was performed.

The full index is now evaluated on a shrinking arc about the nontrivial root \(-1\), for a permitted slow scalar regulator. Its Gaussian integral is controlled before any rank limit, including the macroscopic and rarer source fields. This goes beyond a source-only cycle determinant or a central-field contribution. It does not evaluate the complete quarter-root arc or the full scalar circle.

## Complete antipodal amplitude

Fix \(0<t\le1/4\), let \(\delta_N\to0\), and assume

\[
N\delta_N^2\longrightarrow\infty.
\tag{1}
\]

For example, \(\delta_N=1/\log(N+e)\) or \(\delta_N=N^{-1/3}\) is admissible. Set

\[
c_*=\frac9{1600},\qquad
x=-e^{-\delta_N+i\eta},\quad |\eta|\le c_*\delta_N,
\qquad |u|=|v|=|p|=t,
\qquad q=xuv/p.
\tag{2}
\]

Every transverse phase is free. Define the original full physical source and scalar normalization by

\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\qquad G=\sum_{m\ge1}\frac{g_m}{m},
\]
\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
\mathcal A(x,u,v,p)=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}.
\tag{3}
\]

Then the complete original \(SU(N)\) index satisfies

\[
\boxed{
D_N(x)I_N(x,u,v,p)
=\mathcal A(x,u,v,p)\,[1+o(1)],}
\tag{4}
\]

uniformly on the entire arc (2), in every transverse phase, and through every integer rank. The product in (3) converges uniformly and is bounded above and away from zero. In particular, the original signed index is eventually nonzero everywhere in (2).

The error estimate proved below has the form

\[
O\!\left(\exp\left[-\frac{N\delta_N}{16384}
                         +\frac{C}{\delta_N}\right]\right)
+O\!\left(\frac{e^{-N\delta_N}}{\delta_N}\right),
\tag{5}
\]

with a rank-independent constant. Hypothesis (1) makes both terms tend to zero. The deliberately conservative constants specify a positive arc rather than optimize its width.

Since \(|\log|D_N(x)||=O(1/\delta_N)\), equation (4) proves the actual raw-pressure limit

\[
\boxed{
\sup_{\substack{|\eta|\le c_*\delta_N\\
                 |u|=|v|=|p|=t}}
\left|\frac1{N^2}\log|I_N(x,u,v,p)|\right|
\longrightarrow0.}
\tag{6}
\]

The added-one pressure has the same zero limit. Equation (6) concerns a scalar arc of positive width at every rank. Its width tends to zero, so it is not a full-circle pressure certificate or an entropy counterexample.

The source and comparison facts used in this proof are the full physical half-variance inequality in [the canonical calculation](../tmp/quarter-root-canonical.md), the real negative-scalar Hall–Littlewood evaluation operator in [extensive-trace.md](extensive-trace.md), and its coherent-state consequence also obtained independently in [canonical-cycle-exterior.md](canonical-cycle-exterior.md). The passage to the full arc and its complete relative asymptotic are proved here.

## Positive reference and the directional bound

Put \(y=-r=-e^{-\delta}\), with \(0<r<1\). The scalar measure

\[
d\mu_{N,y}(U)
=(y;y)_N
\exp\left(\sum_{m\ge1}\frac{y^m}{m}|P_m(U)|^2\right)dU,
\qquad P_m(U)=\operatorname{Tr}U^m,
\tag{7}
\]

is a positive probability measure on \(U(N)\). The scalar partition function is \((y;y)_N^{-1}\). The original integrand is invariant under common scalar multiplication, so using \(U(N)\) coordinates here preserves the normalized \(SU(N)\) integral and its singlet subtraction.

The positive Hall–Littlewood inner product is

\[
\langle p_\nu,p_\mu\rangle_y
=\delta_{\nu\mu}z_\nu
  \prod_{m\ge1}(1-y^m)^{-\nu_m}.
\tag{8}
\]

Its finite-rank evaluation operator \(C_N(y)\) is diagonal in the normalized Hall–Littlewood basis, with eigenvalue

\[
d_{N,\ell}(y)=
\begin{cases}
\displaystyle\prod_{j=N-\ell+1}^{N}(1-y^j),&\ell\le N,\\
0,&\ell>N.
\end{cases}
\tag{9}
\]

For \(y=-r\), pair each even factor with its following odd factor:

\[
(1-r^j)(1+r^{j+1})\le1\qquad(j\text{ even}).
\]

At most one initial odd factor and one final even factor remain. Consequently

\[
0\le C_N(y)\le(1+r)I<2I,
\qquad \|C_N(y)-I\|\le1.
\tag{10}
\]

For a holomorphic symmetric function \(F\), the exact evaluation identity is

\[
\int|F(U)|^2d\mu_{N,y}
=\langle F,C_N(y)F\rangle_y.
\tag{11}
\]

The coherent vector \(E_a=\exp(\sum_m a_mp_m)\) has norm

\[
\|E_a\|_y^2
=\exp\left(\sum_{m\ge1}\frac{m|a_m|^2}{1-y^m}\right).
\tag{12}
\]

These statements first hold for finite polynomials and extend to the coherent vectors whenever the displayed norm is finite.

Now let \(k_m\) be any summable complex source and put \(\gamma_m=(1-y^m)k_m\). For independent standard circular complex Gaussians \(\xi_m\), define the complete fixed-field response

\[
F_{N,y,k}(\xi)
=\int\exp\left[
\sum_{m\ge1}\sqrt{\frac{\gamma_m}{m}}
\bigl(\xi_mP_m+\overline{\xi_m}P_{-m}\bigr)
\right]d\mu_{N,y}.
\tag{13}
\]

Use the same square root in both Fourier fields. Define

\[
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}
          =(\operatorname{Re}\sqrt z)^2,
\qquad Q_k(\xi)=\sum_m\kappa(k_m)|\xi_m|^2.
\tag{14}
\]

Taking the real part of the exponent in (13) gives the modulus square of the coherent vector with coefficient
\(a_m=\operatorname{Re}\sqrt{\gamma_m/m}\,\xi_m\). Positivity of (7), followed by (10)–(12), therefore proves the actual all-field inequality

\[
\boxed{|F_{N,y,k}(\xi)|\le(1+r)e^{Q_k(\xi)}\le2e^{Q_k(\xi)}.}
\tag{15}
\]

This is a bound on the complete canonical rank integral. No grand-rank Gaussian interchange, boundary truncation, or small-field condition occurs in (15). For negative real \(k_m\), its corresponding quadratic cost vanishes, as required for a characteristic function under the positive scalar measure.

## Rebasing the actual arc

For \(x=ye^{i\eta}\), keep the original physical \(h_m(x)\) and rewrite the entire letter as

\[
f_m=x^m+(1-x^m)h_m
    =y^m+(1-y^m)k_m,
\]
\[
k_m=h_m+d_m(1-h_m),
\qquad d_m=\frac{x^m-y^m}{1-y^m}.
\tag{16}
\]

This is an identity of the original source. In particular, the additional modes in \(k_m\) are retained rather than discarded as a scalar error. Put

\[
G_k=\sum_m\frac{(1-y^m)k_m}{m}.
\]

The exact fixed-rank Gaussian completion is

\[
\boxed{
D_N(y)I_N(x,u,v,p)
=e^{-G_k}\,\mathbb E F_{N,y,k}(\xi).}
\tag{17}
\]

For fixed rank it is absolutely convergent: the Gaussian field is linear and \(|P_m|\le N\). The full original singlet subtraction is exactly \(e^{-G_k}\) after scalar normalization.

The established physical inequalities, uniformly over all phases at \(t\le1/4\), are

\[
\kappa(h_m)\le\frac{31}{32},\qquad
|h_m|\le H_t t^m,\quad H_t=\frac6{(1-t)^2}\le\frac{32}{3},
\qquad |1-h_m|\le\frac{25}{9}.
\tag{18}
\]

For \(|\eta|\le c_*\delta\),

\[
|d_m|\le\frac{m|\eta|}{e^{m\delta}-1}
\le c_*e^{-m\delta/2}.
\tag{19}
\]

The last inequality is \(u\le2\sinh(u/2)\). Also \(\kappa(z+w)\le\kappa(z)+|w|\). Since \((25/9)c_*=1/64\), equations (16)–(19) give

\[
\boxed{
\kappa(k_m)\le\frac{63}{64},\qquad
|k_m|\le H_t t^m+\frac1{64}e^{-m\delta/2}.}
\tag{20}
\]

Thus every effective Gaussian mode remains strictly below its actual integrability threshold. The new modes have a slower summable tail, whose total size is explicit:

\[
A_0(\delta):=\frac{32}{9}+\frac1{32\delta},
\qquad \sum_m|k_m|\le A_0(\delta).
\tag{21}
\]

Already (15), (20), and (17) give a complete zero-pressure upper estimate on the slow arc. The next argument evaluates its nonzero amplitude as well.

## Coherent approximation with the complete rare field

Assume \(0<\delta\le1\), and define

\[
\sigma=\delta/4,\qquad
S(\xi)=\sum_{m\ge1}s_m|\xi_m|^2,
\qquad s_m=e^{m\delta/4}|k_m|.
\tag{22}
\]

Because \(e^{1/4}<4/3\), equation (20) implies the uniform bounds

\[
\sup_m s_m<4,
\qquad \sum_ms_m\le
A_\sigma(\delta):=\frac{16}{3}+\frac1{16\delta}.
\tag{23}
\]

Let \(Q=Q_k\). Each coefficient of \(Q+S/1024\) is at most
\(63/64+4/1024=253/256\). The complete product Gaussian integral therefore gives

\[
\boxed{
\mathbb E\exp(Q+S/1024)
\le\exp\bigl[86A_\sigma(\delta)\bigr].}
\tag{24}
\]

Indeed, for \(0\le a\le253/256\), \(-\log(1-a)\le(256/3)a\), and
\((256/3)(1+1/1024)=1025/12<86\). This estimate includes the entire Gaussian tail, including fields of order \(N\) and larger.

For completeness, the canonical coherent approximation can be made quantitative without an asymptotic theorem for a random Fredholm determinant. Write (13) as a Hall–Littlewood pairing

\[
F_{N,y,k}(\xi)=\langle E_-,C_N(y)E_+\rangle_y.
\]

The two coherent vectors have coefficients \(\sqrt{\gamma_m/m}\,\xi_m\) and \(\overline{\sqrt{\gamma_m/m}}\,\xi_m\), respectively. Both have squared norm \(\exp(\sum_m|k_m||\xi_m|^2)\), while their full pairing is

\[
\langle E_-,E_+\rangle_y
=\exp\left(\sum_mk_m|\xi_m|^2\right).
\tag{25}
\]

Let \(P_D\) project onto homogeneous symmetric-function degree at most \(D\). It commutes with \(C_N(y)\). Every partition in that sector has length at most \(D\), so (9) gives

\[
\|(C_N(y)-I)P_D\|
\le\exp\bigl(D r^{N-D+1}\bigr)-1
\qquad(D\le N).
\tag{26}
\]

Degree weighting in the power-sum norm, with (22), gives

\[
\|(I-P_D)E_\pm\|_y^2
\le\exp[-\sigma(D+1)+S(\xi)].
\tag{27}
\]

The full mode tail enters \(S\); it is not replaced by finitely many physical modes. Combining (10), (25)–(27), and \(D=\lfloor N/2\rfloor\), for all sufficiently large ranks with \(N\delta\gg\log N\), yields on \(S\le N\delta/16\)

\[
\left|F_{N,y,k}(\xi)
      -e^{\sum_mk_m|\xi_m|^2}\right|
\le N e^{-7N\delta/16}+e^{-N\delta/16}.
\tag{28}
\]

Outside that region, the actual canonical bound (15) and
\(\operatorname{Re}k_m\le\kappa(k_m)\) give

\[
\left|F_{N,y,k}(\xi)
      -e^{\sum_mk_m|\xi_m|^2}\right|\le3e^Q.
\]

Markov's inequality applied to the complete moment (24) now proves

\[
\boxed{
\mathbb E\left[
\left|F_{N,y,k}-e^{\sum_mk_m|\xi_m|^2}\right|
\mathbf1_{S>N\delta/16}\right]
\le3\exp\left[-\frac{N\delta}{16384}
                     +86A_\sigma(\delta)\right].}
\tag{29}
\]

In particular, the macroscopic Gaussian field and every rarer field have been controlled in the original integral, not omitted by a convergence-in-probability argument.

The full stable Gaussian expectation is

\[
Z_k=\mathbb E e^{\sum_mk_m|\xi_m|^2}
=\prod_m(1-k_m)^{-1}.
\tag{30}
\]

It obeys \(|Z_k|\ge e^{-A_0(\delta)}\), because
\(\log|1-k_m|\le\log(1+|k_m|)\le|k_m|\). Combining (28)–(30) gives the explicit relative estimate

\[
\boxed{
\left|\frac{\mathbb EF_{N,y,k}}{Z_k}-1\right|
\le e^{A_0(\delta)}
\left[
N e^{-7N\delta/16}+e^{-N\delta/16}
+3e^{-N\delta/16384+86A_\sigma(\delta)}
\right].}
\tag{31}
\]

The coefficient of \(1/\delta\) in the exponent of the last term is only the fixed number \(173/32\); its other constant is \(4160/9\). Thus (1) makes the right side vanish uniformly. It also implies the rank condition used in (28).

## Return to the physical scalar normalization

The product cancellation is exact. Equation (16) implies

\[
1-k_m=\frac{1-x^m}{1-y^m}(1-h_m),
\qquad
Z_k=\frac{(y;y)_\infty}{(x;x)_\infty}
      \prod_m(1-h_m)^{-1},
\]
\[
e^{-G_k}=e^{-G}\frac{1-x}{1-y}.
\tag{32}
\]

Using \(D_N(z)=(z;z)_N/(1-z)\), equations (17), (31), and (32) give

\[
D_N(x)I_N
=\mathcal A(x,u,v,p)
\frac{(y^{N+1};y)_\infty}{(x^{N+1};x)_\infty}
[1+o(1)].
\tag{33}
\]

Since \(|x|=|y|=r\), the logarithm of the last ratio has modulus at most

\[
\frac{2r^{N+1}}{(1-r)(1-r^{N+1})}
=O(e^{-N\delta}/\delta).
\tag{34}
\]

This proves (4)–(5). No replacement of the original physical \(q=xuv/p\) was made in this return to the original scalar.

Uniform nonvanishing of \(\mathcal A\) is quantitative. The physical source satisfies
\(\sum_m|h_m|\le32/9\) and \(|G|\le64/9\), so

\[
|\mathcal A|\ge e^{-32/3}>0.
\tag{35}
\]

Its upper bound follows from (18) and the summable physical tail; the sharper bound in the canonical helper is
\(\prod_m(1-\kappa(h_m))^{-1}\le32e^{128/129}\).
Finally,

\[
|\log|D_N(x)||
\le\sum_{j\ge1}-\log(1-e^{-j\delta})
\le\frac{\pi^2}{6\delta}.
\tag{36}
\]

The last step compares the decreasing positive summand with its integral. Equations (4), (35), and (36) prove the raw, uniform conclusion (6).

## Canonical vacuum on the full scalar circle

There is a separate new canonical extraction certificate that does not need scalar positivity. The [canonical helper](../tmp/quarter-root-canonical.md), equations (12a)–(12e), proves it for every

\[
x=e^{-\delta+i\vartheta},\qquad -\pi\le\vartheta\le\pi,
\qquad s=x^{-N+1/2}z,\quad |z|=1.
\]

Writing \(V_x(s)=(-s;x)_\infty\) and
\(a_N^0=[s^N]V_x(s)=x^{N(N-1)/2}/(x;x)_N\), the exact identity is

\[
\frac{V_x(s)}{s^Na_N^0}
=\Theta(z;x)U_N(z;x),
\qquad
\Theta(z;x)=\sum_{c\in\mathbb Z}z^cx^{c^2/2},
\]
\[
U_N(z;x)=
\frac1{(x^{N+1};x)_\infty
(-z^{-1}x^{N+1/2};x)_\infty}.
\tag{37}
\]

The half-power is fixed consistently with the displayed logarithm of \(x\). Uniformly on the contour,
\(U_N=1+O(e^{-N\delta}/\delta)\) when that error tends to zero. Complex Poisson summation then gives

\[
\boxed{
\frac1{2\pi|s|^N|a_N^0|}
\int_{-\pi}^{\pi}
|V_x(x^{-N+1/2}e^{i\phi})|\,d\phi
\le[1+o(1)]
\frac{(\delta^2+\vartheta^2)^{1/4}}{\delta^{1/2}}.}
\tag{38}
\]

Thus \(\delta_N=N^{-1/2}\) gives cost \(O(N^{1/4})\) over the entire scalar circle and every rank. At \(\delta_N=1/\log(N+e)\), the cost is \(O(\sqrt{\log N})\). This removes a scalar-vacuum extraction loss. By itself it does not bound a field-dependent canonical factor.

The same helper records the exact complementary interface

\[
D_N(x)I_N=e^{-G}Z_h
\int\left[
\oint\Theta(z;x)U_N(z;x)
\mathcal B_{x^{-N+1/2}z,\xi}\frac{dz}{2\pi iz}
\right]d\nu_h(\xi),
\tag{39}
\]

where \(Z_h=\prod_m(1-h_m)^{-1}\), \(d\nu_h=Z_h^{-1}e^{\sum_mh_m|\xi_m|^2}d\mathbb P\), and \(\mathcal B\) is the complete nonnormal complementary determinant. The entire canonical contour inside brackets precedes the Gaussian expectation. No unproved pointwise Gaussian integrability or Fubini interchange is implicit in (39).

## Quarter-root scope

The antipodal proof uses the positive scalar measure (7) and its finite-rank coherent bound (15). Those statements have not been extended to a general complex scalar or the quarter-root arc. At a nonreal root, the correctly rooted cycle boundary determinant and the directional physical Gaussian budget are available, but a full canonical comparison remains necessary.

The [Gaussian helper](../tmp/quarter-root-gaussian.md) quantifies two distinct facts. First, the prospective directional envelope has the complete rare-field estimate

\[
\mathbb E\left[e^{Q_h}\mathbf1_{Q_h>RN^2}\right]
\le64e^{448/439}e^{-RN^2/62},
\qquad Q_h=\sum_m\kappa(h_m)|\xi_m|^2.
\tag{40}
\]

Second, the existing Wiener/singular-value envelope for the actual Hardy boundary has Gaussian quadratic cost exceeding nine at a physical confined Schur point, even after the favorable fourth-root normalization. Thus that available envelope cannot be inserted into (39) and integrated. Its failure is a failure of the estimate, not positive pressure of the index.

The [complete root-cycle source cover](rational-jet-pressure.md) further supplies a zero-pressure Gaussian source majorant uniformly over the scalar circle using cycles of length \(O((\log N)^{1/3})\). It does not identify that majorant with the single canonical coefficient. The new full-circle scalar estimate (38) also does not provide that identification.

## Common row and phase remainder

There is a direct, controlled overlap with the current [row and flavor-phase remainder](multirow-source-pressure.md). This overlap uses the full index theorem (4), without intersecting a row selection with a Gaussian-field truncation.

Fix \(t=1/4\), \(\delta_N=1/\log(N+e)\), \(L_N=\lfloor N/14\rfloor\), and define on that same original torus

\[
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\},
\qquad
\mathcal A_N=\{|\arg x-\pi|_{\mathbb T}\le c_*\delta_N\}.
\tag{41}
\]

Let \(I_N^{\le L_N}\) be the complete actual-\(p\) Macdonald shape contribution of row length at most \(L_N\), as defined in that note. Its pointwise bound extends to this slower regulator directly. The underlying joint estimate is
\(\sum_{\ell(\lambda)\le L}|d_{N,\lambda}a_\lambda|\le N!\mathfrak A_t^N e^{C_tL^2}\) for every \(|x|\le1\); the reference and singlet factors remain bounded, while (36) makes the scalar normalizer subquadratic. Therefore

\[
\limsup_N\frac1{N^2}
\log\left(1+\sup_{\mathbb T^4}|I_N^{\le L_N}|\right)
\le\frac5{196}.
\tag{42}
\]

The complete Herglotz tube estimate also retains its \(12/625\) cap on the same slow radius. To check its regulator-dependent remainder rather than assume pressure equivalence, put \(D(t)=12/(1-t)^2\); its scalar comparison sum satisfies, for any integer \(M\),

\[
\sum_{m\ge1}\frac{\min\{1-r_N^m,D(t)t^m\}}m
\le\delta_NM+\frac{D(t)t^{M+1}}{1-t}.
\tag{43}
\]

Take \(M=O(\log(1/\delta_N))\) with \(t^M\le\delta_N\). The right side is \(O(\delta_N\log(1/\delta_N))=o(1)\). The other normalized scalar costs in the original proof are \(O(\delta_N)+O(|\log\delta_N|/N)=o(1)\). Its signed physical mode inequality is unchanged. Thus the complete index on \(\mathcal U\) still has upper pressure below \(12/625\), and (6) gives zero pressure on \(\mathcal A_N\).

Define the common discarded and retained currents by

\[
\mathcal E'_N
=\mathbf1_{\mathcal U\cup\mathcal A_N}I_N
+\mathbf1_{\mathcal U^c\cap\mathcal A_N^c}I_N^{\le L_N},
\]
\[
\boxed{
\mathcal R'_N
=\mathbf1_{\mathcal U^c\cap\mathcal A_N^c}
\bigl(I_N-I_N^{\le L_N}\bigr),
\qquad I_N=\mathcal E'_N+\mathcal R'_N.}
\tag{44}
\]

Every overlap in (44) is controlled on this one common torus: on the newly removed antipodal arc the high-row part equals the complete index minus its already bounded low-row part. Equations (6), (42), and the tube bound prove

\[
\limsup_N\frac1{N^2}
\log\left(1+\sup_{\mathbb T^4}|\mathcal E'_N|\right)
\le\frac5{196}.
\tag{45}
\]

At \(\alpha_\star=(1,544/3375,544/3375,0)\), the original four-charge Cauchy weight has normalized scalar cost \(\delta_N\alpha_1+o(1)=o(1)\). Hence the discarded coefficient rate remains at most
\((1088/3375)\log4+5/196\), with the same strict gravitational gap greater than \(73/49000\). For the complete four-charge Gaussian norm, the additional scalar term is \(\delta_N^2/(4\kappa)=o(1)\); the transverse cost is the previously controlled \(3\log^2(4)/(4\kappa)\). The same strict gap therefore remains for every \(\kappa\ge1024\). This is an exact additional exclusion from the signed remainder, not an evaluation of \(\mathcal R'_N\).

The evaluated result of this branch is the full signed amplitude (4) on the explicit antipodal arc, the full-angle vacuum certificate (38), and the common-current exclusion (44). The complete quarter-root canonical correction and the complement of the controlled scalar arcs remain open. No full torus pressure bound or decision of the universal entropy proposition follows here.
