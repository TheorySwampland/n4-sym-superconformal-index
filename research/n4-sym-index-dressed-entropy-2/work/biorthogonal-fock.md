# A positive source-weighted Schur trace at complex scalar

Date: 2026-10-28. Status: new analytic bound for the complete physical index; the universal entropy proposition remains unresolved. The derivation awaits independent review.

The complex Hall–Littlewood metric can be avoided by moving the complete letter into a source-weighted Schur projection. The original signed index is exactly a positive trace-class operator paired with a diagonal unitary. A scalar Möbius-map estimate then gives a finite-rank upper bound valid on the entire scalar phase circle. Near a full Schur submanifold, the quadratic-rank pressure cost is quadratic in independent complex transverse perturbations. This produces a fixed positive-volume phase sector whose original coefficient contribution is strictly below the gravitational benchmark.

## Exact weighted trace

Write the original independent variables as \((x,u,v,p)\), with \(q=xuv/p\), and retain

\[
 f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}
                 {(1-p^m)(1-q^m)},\qquad
 Z_N[f]=\int_{U(N)}
       \exp\left(\sum_{m\ge1}\frac{f_m}{m}
                      |\operatorname{Tr}U^m|^2\right)dU.
 \tag{1}
\]

The specified index, including its complete \(SU(N)\) subtraction, is

\[
 I_N=e^{-\sum_m f_m/m}Z_N[f].
 \tag{2}
\]

Use the ordinary Hall Hilbert space of symmetric functions, with orthonormal power-sum vectors \(e_\nu=p_\nu/\sqrt{z_\nu}\) and orthonormal Schur vectors \(s_\lambda\). Let \(\Pi_N\) be the orthogonal projection onto Schur partitions with length at most \(N\). Schur orthogonality in \(U(N)\) gives

\[
 k_{N,\nu}:=\langle e_\nu,\Pi_Ne_\nu\rangle
 =\frac1{z_\nu}\int_{U(N)}|p_\nu(U)|^2dU,
 \qquad 0\le k_{N,\nu}\le1.
 \tag{3}
\]

Thus the complete expansion is

\[
 Z_N[f]=\sum_\nu k_{N,\nu}f_\nu,
 \qquad f_\nu=\prod_m f_m^{\nu_m}.
 \tag{4}
\]

This follows directly by expanding the exponential in (1); it does not assume a common positive metric for the complex Hall–Littlewood rank operator.

Define diagonal operators on finite power-sum vectors by

\[
 S_fe_\nu=|f_\nu|^{1/2}e_\nu,\qquad
 U_fe_\nu=\frac{f_\nu}{|f_\nu|}e_\nu,
 \qquad K_{N,f}=S_f\Pi_NS_f.
 \tag{5}
\]

The phase at \(f_\nu=0\) can be set to one. The unitary \(U_f\) is bounded, while \(S_f\) need not be bounded. Nevertheless \(K_{N,f}\) has a positive trace-class extension. To see this without manipulating an unbounded product, define its finite matrix sections by (5). They are positive, and their diagonal trace is bounded by

\[
 \sum_\nu k_{N,\nu}|f_\nu|
 =Z_N[|f|]
 \le\exp\left(N^2\sum_{m\ge1}\frac{|f_m|}{m}\right)<\infty
 \tag{6}
\]

at every original strict fugacity point. More explicitly, the columns
\(V_{N,f}e_\nu=|f_\nu|^{1/2}\Pi_Ne_\nu\) have square-summable norms by (6), so \(V_{N,f}\) extends to a Hilbert–Schmidt operator and \(K_{N,f}=V_{N,f}^*V_{N,f}\) is positive trace class. Equations (4)–(6) therefore prove the exact identity

\[
 \boxed{
 Z_N[f]=\operatorname{Tr}(K_{N,f}U_f),\qquad
 \operatorname{Tr}K_{N,f}=Z_N[|f|],\qquad
 |Z_N[f]|\le Z_N[|f|].}
 \tag{7}
\]

Every source mode and the full rank projection remain. The positive trace is an upper estimator, not a lower bound on the signed trace. In particular, replacing the unitary by the identity is not asserted to preserve the entropy. This is also distinct from setting two gauge replicas equal.

The bridge to the complex Hall–Littlewood expression in the preceding notes is
\[
 \operatorname{Tr}(C_N(x)T_h)
       =(x;x)_N\operatorname{Tr}(K_{N,f}U_f),
 \qquad h_m=\frac{f_m-x^m}{1-x^m}.
\]
The left side is understood through its exact finite-rank assembly. The right side has the convergent trace-class realization just proved at every strict physical point; no common positive metric for \(C_N(x)\) and \(T_h\) is introduced.

## Complete Möbius comparison

Set

\[
 A_m=\frac{(1-u^m)(1-v^m)}{1-p^m},\qquad
 B_m=(uv/p)^m,\qquad
 F_m(z)=1-A_m\frac{1-z}{1-B_mz}.
 \tag{8}
\]

The actual physical letter is \(f_m=F_m(x^m)\). Assume

\[
 \max\{|u|,|v|,|p|,|uv/p|\}\le T<1.
 \tag{9}
\]

No scalar phase is restricted. The image under \(F_m\) of the unit disk is a disk with center and radius

\[
 C_m=1-\frac{A_m(1-\overline{B_m})}{1-|B_m|^2},
 \qquad \mathcal R_m=|1-C_m|.
 \tag{10}
\]

Indeed, the circle passes through \(F_m(1)=1\), and direct completion of its Möbius image gives (10). Its exact maximum modulus is

\[
 M_m=|C_m|+|1-C_m|,\qquad
 \Delta_m=M_m-1\ge0.
 \tag{11}
\]

Put

\[
 a_m=\frac{|1-A_m|}{M_m},\qquad
 H_m=\frac{2a_m}{1+a_m}.
 \tag{12}
\]

Each \(F_m\) is nonconstant under (9), so the maximum principle gives \(a_m<1\). Also \(a_m=O(T^m)\), \(\Delta_m=O(T^m)\), and hence

\[
 \sup_m H_m<1,\qquad
 \sum_m H_m<\infty,\qquad
 \mathcal E(u,v,p):=\sum_m\frac{\Delta_m}{m}<\infty.
 \tag{13}
\]

Apply Schwarz–Pick to \(F_m/M_m\). For \(s=|z|<1\),

\[
 |F_m(z)|
 \le M_m\frac{a_m+s}{1+a_ms}
 \le s+(1-s)H_m+\Delta_m.
 \tag{14}
\]

The second inequality uses
\((a+s)/(1+as)=s+(1-s)a(1+s)/(1+as)\), whose residual factor is at most \(2a/(1+a)\), and whose whole value is at most one.

For \(r=|x|\), compare the positive trace in (7) with the sequence
\(r^m+(1-r^m)H_m+\Delta_m\). Its last term costs at most
\(\exp(N^2\mathcal E)\), since \(|\operatorname{Tr}U^m|^2\le N^2\). The positive-real Hall–Littlewood scalar trace from [extensive-trace.md](extensive-trace.md), equation (26), keeps the remaining scalar gas exact:

\[
 Z_N[|f|]
 \le\frac{\exp(N^2\mathcal E)}{(r;r)_N}
                    \prod_{m\ge1}(1-H_m)^{-1}.
 \tag{15}
\]

The singlet factor is also retained uniformly. Write \(f_m=x^m+g_m\); the complete physical source satisfies

\[
 \sum_m\frac{|g_m|}{m}
 \le E_T:=12\sum_{m\ge1}\frac{T^m}{m(1-T^m)^2}.
 \tag{16}
\]

Since \(e^{-\sum_m x^m/m}=1-x\), (2), (7), and (15) give the finite-rank theorem

\[
 \boxed{
 |I_N(x,u,v,p)|
 \le\frac{2e^{E_T}}{(r;r)_N}
       \left[\prod_m(1-H_m)^{-1}\right]
       \exp\{N^2\mathcal E(u,v,p)\}.}
 \tag{17}
\]

The quantities in (10)–(13) retain the actual physical \(u,v,p\); they do not require independent choices of the original Adams phases. Maximizing each scalar disk is a valid upper comparison only.

For \(r_N=e^{-\tau/N^2}\), \(\log(r_N;r_N)_N^{-1}=O_\tau(N\log(N+1))\). Thus (17) proves raw signed upper pressure at most \(\mathcal E\), uniformly on the entire scalar phase circle. In any compact transverse domain where the products above are uniform, the same statement holds uniformly in those parameters.

## Quadratic cost near a Schur submanifold

Fix \(0<t<1\) and choose

\[
 t<T<\sqrt t,\qquad
 0<\eta_0\le
 \min\left\{\frac t2,\frac{T-t}{8},
              \frac{(1-t)(1-T)^3}{10}\right\}.
 \tag{18}
\]

Let \(s\) range over the entire circle \(|s|=t\). Allow independent complex perturbations

\[
 |u-s|,\ |p-s|,\ |v-t|\le\eta\le\eta_0.
 \tag{19}
\]

Then (9) holds, uniformly in \(\arg s\). In particular

\[
 |uv/p-t|
 \le\frac{3t\eta+\eta^2}{t-\eta}\le7\eta.
 \tag{20}
\]

At the center \(u=p=s,\ v=t\), put \(a=t^m\). The letter data do not depend on \(s\):

\[
 A_m^{(0)}=1-a,\qquad B_m^{(0)}=a,\qquad
 C_m^{(0)}=\frac{2a}{1+a}\in(0,1).
 \tag{21}
\]

This is the exact flavored Schur specialization, up to permutation of the electric variables; see [Huang, Section 3.1](https://arxiv.org/html/2610.18452v1#S3.SS1). The independent perturbations (19) need not remain on that specialization.

For the full perturbed activities,

\[
 |A_m-A_m^{(0)}|
 \le\frac{5m\eta T^{m-1}}{1-T},\qquad
 |B_m-a|\le7m\eta T^{m-1}.
 \tag{22}
\]

The first estimate follows by writing
\(A_m-(1-a)=(p^m-u^m)(1-v^m)/(1-p^m)+(a-v^m)\).
For \(L(B)=(1-\bar B)/(1-|B|^2)\), comparison with a real \(a\ge0\) gives
\[
 |L(B)|\le(1-T)^{-1},\qquad
 |L(B)-L(a)|\le\frac{3|B-a|}{1-T^2}.
\]
Consequently

\[
 |C_m-C_m^{(0)}|
 \le K_Tm\eta T^{m-1},\qquad
 K_T=\frac{26}{(1-T)^2}.
 \tag{23}
\]

For any \(c_0\in(0,1)\) and complex \(z\), the elementary square-root inequality gives

\[
 |c_0+z|+|1-c_0-z|-1
 \le\frac{|z|^2}{2c_0(1-c_0)}.
 \tag{24}
\]

There is no linear term: the real parts cancel between the two distances. Since
\[
 \frac1{2C_m^{(0)}(1-C_m^{(0)})}
 =\frac{(1+t^m)^2}{4t^m(1-t^m)}
 \le\frac{(1+t)^2}{4(1-t)t^m},
\]
(23)–(24) prove

\[
 \Delta_m\le\eta^2 b_m,\qquad
 b_m=\frac{K_T^2(1+t)^2}{4(1-t)T^2}\,
       m^2\left(\frac{T^2}{t}\right)^m.
 \tag{25}
\]

The choice \(T^2<t\) makes this complete mode bound summable. Explicitly, with \(\rho=T^2/t<1\),

\[
 \mathcal E(u,v,p)\le\eta^2\mathcal B_{t,T},\qquad
 \mathcal B_{t,T}
 =\frac{K_T^2(1+t)^2}{4(1-t)T^2}
       \frac{\rho}{(1-\rho)^2}<\infty.
 \tag{26}
\]

Uniformity of the prefactor in (17) also follows explicitly. Replace \(a_m\) in (12) by the larger summable sequence

\[
 \bar a_m=t^m+\frac{5\eta_0mT^{m-1}}{1-T},
 \qquad
 \sup_m\bar a_m
 \le t+\frac{5\eta_0}{(1-T)^3}
 \le\frac{1+t}{2}<1,
 \tag{27}
\]

and set \(\bar H_m=2\bar a_m/(1+\bar a_m)\). The fixed product
\(\prod_m(1-\bar H_m)^{-1}\) is finite. We conclude, through all integer ranks,

\[
 \boxed{
 \limsup_{N\to\infty}\,
 \sup_{\substack{|x|=e^{-\tau/N^2}\\
                 |s|=t,\ (u,v,p)\ \mathrm{satisfy}\ (19)}}
 \frac1{N^2}\log(1+|I_N|)
 \le\eta^2\mathcal B_{t,T}.}
 \tag{28}
\]

The scalar phase and the common phase of \(u,p\) are both unrestricted. At \(\eta=0\), the added-one pressure is exactly zero. The raw logarithm has upper rate at most zero; no lower bound away from a separately positive point is asserted.

## Original phase-sector consequence

On the physical coefficient torus

\[
 |x|=e^{-\tau/N^2},\qquad |u|=|v|=|p|=t,
\]

take the fixed phase tube

\[
 |\arg v|_{\mathbb T}\le\delta,\qquad
 |\arg u-\arg p|_{\mathbb T}\le\delta,
 \tag{29}
\]

with the scalar and common \(u,p\) phases unrestricted. It has positive four-dimensional angular measure for every fixed \(\delta>0\). Choose \(s=p\); then (19) holds with \(\eta=t\delta\), provided \(t\delta\le\eta_0\).

Let \(d_N^{\rm tube}(a)\) be the original four-variable Cauchy integral restricted to this tube, after completing the signed gauge integral. For a target \(\alpha\), let
\(H_\alpha=\alpha_2+\alpha_3+\alpha_4\) and \(\beta=-\log t\).
The inverse monomial factor is \(e^{\tau a_1/N^2}t^{-(a_2+a_3+a_4)}\).
A local window has only polynomially many charges. Equation (28) therefore proves

\[
 \lim_{\epsilon\downarrow0}\limsup_N
 \frac1{N^2}\log\left(
 1+\sum_{a\in W_{N,\epsilon}(\alpha)}
                      |d_N^{\rm tube}(a)|\right)
 \le
 \max\{0,\ \beta H_\alpha+t^2\delta^2\mathcal B_{t,T}\}.
 \tag{30}
\]

At \(\alpha_*=(5,3,3,0)\), \(H_{\alpha_*}=6\) and the fixed comparison is
\(s_*=\pi\sqrt{15}/2\). Choose any
\[
 e^{-s_*/6}<t<1.
\]
Then \(6\beta<s_*\), and a sufficiently small fixed \(\delta>0\), also satisfying \(t\delta\le\eta_0\), makes the upper rate in (30) strictly less than \(s_*\). This is a complete original coefficient-sector bound on a positive-volume tube containing every scalar phase. It neither bounds the complementary phase contribution nor proves a lower rate for the full coefficient.

## A larger real zero-cost domain

The exact defect formula also gives zero cost whenever every \(C_m\) belongs to \([0,1]\). One sufficient real physical domain is

\[
 0<u\le p\le v<1
 \quad\text{or}\quad
 0<v\le p\le u<1.
 \tag{31}
\]

Indeed, \(p^m+(uv/p)^m\le u^m+v^m\), so
\[
 0<A_m\le1-B_m<1.
\]
It follows that \(C_m=1-A_m/(1+B_m)\in(0,1)\), hence \(\Delta_m=0\) for every mode. Equation (17) then gives zero added-one pressure on the entire scalar phase circle at the quadratic regulator. This is a three-real-dimensional statement; it does not imply zero pressure throughout a complex neighborhood.

## Uniform normalized insertion

The same bound applies to the complete family of normalized adjoint insertions used by the source-tail reduction. For any cutoff \(M\), retain the exact scalar tail and define

\[
 f_m^{<M}=x^m+\mathbf1_{m<M}g_m,\qquad
 \mathcal A_{N,\lambda}(U)=
 \prod_m\left(
 \frac{|\operatorname{Tr}U^m|^2-1}{N^2-1}\right)^{\nu_m},
\]
\[
 J_{N,M,\lambda}
 =e^{-\sum_m f_m^{<M}/m}
 \int_{U(N)}
  e^{\sum_m f_m^{<M}|\operatorname{Tr}U^m|^2/m}
                 \mathcal A_{N,\lambda}(U)\,dU.
 \tag{32}
\]

There is no restriction on the finite insertion multiindex \(\lambda=(1^{\nu_1}2^{\nu_2}\cdots)\). Since
\(\bigl||\operatorname{Tr}U^m|^2-1\bigr|\le N^2-1\) for \(N\ge2\), its entire insertion obeys \(|\mathcal A_{N,\lambda}|\le1\).
Taking the modulus of the complete integral in (32), then using
\(\operatorname{Re}f_m^{<M}\le|f_m^{<M}|\), proves

\[
 |J_{N,M,\lambda}|
 \le2e^{E_T}Z_N[|f^{<M}|]
 \le\frac{2e^{E_T}}{(r;r)_N}
       \prod_m(1-H_m)^{-1}
       \exp\left(N^2\sum_{m<M}\frac{\Delta_m}{m}\right).
 \tag{33}
\]

For \(m\ge M\), the letter modulus is exactly \(r^m\), so it requires neither a defect nor omission of the scalar tail. The singlet factor was bounded with the same full-source constant \(E_T\).

On the transverse family (19), the fixed product using \(\bar H_m\) from (27) is uniform. Consequently

\[
 \boxed{
 \limsup_N\,
 \sup_{\substack{M,\lambda,\ |x|=e^{-\tau/N^2}\\
                 |s|=t,\ (u,v,p)\ \mathrm{satisfy}\ (19)}}
 \frac1{N^2}\log(1+|J_{N,M,\lambda}|)
 \le\eta^2\mathcal B_{t,T}.}
 \tag{34}
\]

This contains no factorial or degree cost in the inserted family. It gives the upper estimate required for that family on the entire Schur phase tube, including cutoffs and insertions depending on rank. It does not replace the completed source-tail assembly by its bare head, nor give a signed lower bound. The actual insertion and its coefficient weights still have to be retained when invoking the separate source-tail identity.

## Scope

The new representation retains the exact rank projection and separates the actual signed trace from its positive upper estimator. The Möbius comparison evaluates that estimator with a controlled complete source and an exactly retained scalar gas. It avoids a common positive metric for the complex Hall–Littlewood basis without changing the original observable.

No coefficient lower bound, full phase cover, or universal dressed entropy equality follows. No numerical optimization, finite-rank sampling, or independent review was performed.
