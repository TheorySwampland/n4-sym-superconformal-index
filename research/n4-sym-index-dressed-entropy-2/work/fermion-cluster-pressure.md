# Fermion boundary determinant for the complete scalar source

Date: 2026-10-28. Sixth analytic batch. Status: exact source and boundary-determinant identities, with a phase-uniform bounded-field estimate. No complete Gaussian average or uniform signed-index pressure bound is established. The full entry was reread; no numerical search or independent review was performed.

The physical factor \(1-x^m\) can be removed from every positive linear source by one bounded analytic similarity. The resulting change of the scalar free-fermion determinant is trace class and lives at the Hardy-space boundary. Its complete multiplicative-commutator determinant is the usual stable Gaussian factor. The actual finite-rank problem contains a nonnormal resolvent multiplying that commutator, and retaining this resolvent is essential.

This calculation is complementary to the [actual-parameter Macdonald reference](scalar-uniform-projection.md). It does not turn that interacting reference into a free determinant.

## Fixed-rank source identity

Use the original variables \((x,u,v,p)\), \(q=xuv/p\), and

\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

The complete physical \(h_m\) is the one in [extensive-trace.md](extensive-trace.md). On every strict transverse torus it decays geometrically. Initially retain modes \(m\le M\).

Let \(H=\ell^2(\mathbb Z_{\ge0})\), let \(S e_k=e_{k+1}\), and put

\[
L_xe_k=x^ke_k,\qquad
A=\sum_{m=1}^M\frac{a_m}{m}S^m,\qquad
A_x=\sum_{m=1}^M\frac{x^ma_m}{m}S^m,\qquad
B=\sum_{m=1}^M\frac{b_m}{m}(S^*)^m.
\tag{2}
\]

For \(|x|<1\), \(L_x\) is trace class. Define the fixed-field entire Fredholm determinant

\[
\mathcal Z_x(\kappa;a,b)
=\det_H\!\left(1+\kappa L_xe^Be^{A-A_x}\right).
\tag{3}
\]

Its coefficient is the exact Cauchy-determinant integral

\[
[\kappa^N]\mathcal Z_x
=\frac1{N!}\int_{\mathbb T^N}
\det\!\left[\frac1{1-xz_i/z_j}\right]_{i,j=1}^N
\exp\left[
\sum_{m=1}^M
\frac{(1-x^m)a_mP_m+b_mP_{-m}}m
\right]\prod_i\frac{dz_i}{2\pi iz_i},
\tag{4}
\]

where \(P_m=\sum_i z_i^m\). Toeplitz multiplication has the exact order
\(T(e^{V_-+V_+})=e^Be^{A-A_x}\): the positive factor preserves Hardy space before the negative factor is compressed.

Let \(Z_m\) be independent standard complex Gaussian variables, and choose

\[
a_m=\sqrt{mh_m}\,Z_m,\qquad
b_m=\sqrt{mh_m}\,\overline{Z_m}.
\tag{5}
\]

Either square-root choice gives
\(\mathbb E(a_mb_m)=mh_m\). The elementary complex Gaussian identity therefore recovers the original double-trace source. With \(E_N=N(N-1)/2\),

\[
\boxed{
I_N^{(M)}
=(1-x)e^{-G_M}x^{-E_N}
\mathbb E\!\left([\kappa^N]\mathcal Z_x(\kappa;a,b)\right).
}
\tag{6}
\]

The Cauchy identity supplies \(x^{-E_N}\); the prefactor \((1-x)e^{-G_M}\) is the complete original \(SU(N)\) correction. No extra \(U(1)\) observable is introduced.

At each fixed \(N,M\), the Gaussian integral in (6) is absolutely convergent because its integrand before the finite gauge integral has only linear Gaussian-field growth. For the physical geometric \(h_m\), the sums

\[
\sum_m\frac{|a_m|+|b_m|}{m},
\qquad
\sum_m\frac{|a_m|+|b_m|}{\sqrt m}
\tag{7}
\]

are finite almost surely and have the exponential integrability needed at each fixed rank. Thus the \(M\to\infty\) limit of (6) recovers the complete original source by dominated convergence at fixed \(N\). All identities below may equivalently be used at finite \(M\) and then passed to this limit.

Equation (6) takes the rank coefficient before the Gaussian average. It does not assert that \(\mathbb E\mathcal Z_x(\kappa;a,b)\) converges as an analytic grand-rank series. Such an exchange would need a new bound; a fixed-field Fredholm determinant being entire in \(\kappa\) does not supply it. The broader free-fermion organization of unitary matrix integrals is discussed in [Murthy, arXiv:2202.06897v2](https://arxiv.org/abs/2202.06897v2); the ordering and completion in (2)–(6) are kept explicit here.

## Exact boundary conjugation

The unilateral shift satisfies \(L_xS^m=x^mS^mL_x\). Hence

\[
e^{A-A_x}L_x=e^AL_xe^{-A}.
\tag{8}
\]

Cyclicity of a Fredholm determinant followed by bounded similarity gives

\[
\begin{aligned}
\mathcal Z_x
&=\det\left(1+\kappa e^{A-A_x}L_xe^B\right)\\
&=\det\left(1+\kappa L_xe^{-A}e^Be^A\right)\\
&=\det\left(1+\kappa L_xe^B C(A,B)\right),
\end{aligned}
\tag{9}
\]

where

\[
\boxed{C(A,B)=e^{-B}e^{-A}e^Be^A.}
\tag{10}
\]

This removes the whole \(1-x^m\) source factor without dividing by \(1-x^m\). In particular, the similarity does not develop a small denominator near a scalar root of unity.

For the shift commutators,

\[
\|[S^m,(S^*)^n]\|_1=\min(m,n),
\tag{11}
\]

because they are rank-\(\min(m,n)\) partial isometries up to sign. Consequently, with

\[
a_*=\sum_m\frac{|a_m|}{m},\qquad
b_*=\sum_m\frac{|b_m|}{m},\qquad
Q(a,b)=\sum_{m,n}
\frac{|a_mb_n|\min(m,n)}{mn},
\tag{12}
\]

one has

\[
\|[A,B]\|_1\le Q(a,b),\qquad
\boxed{\|C(A,B)-1\|_1
\le e^{2(a_*+b_*)}Q(a,b).}
\tag{13}
\]

The second estimate follows by writing
\(C-1=e^{-B}e^{-A}(e^Be^A-e^Ae^B)\) and applying the double Duhamel formula. The assumptions in (7) ensure \(Q<\infty\), since
\(\min(m,n)/(mn)\le1/\sqrt{mn}\). Thus (10) is an actual trace-class boundary perturbation for the full physical Gaussian field, not only a formal finite-mode commutator.

The triangular background has exactly the free determinant:

\[
\det(1+\kappa L_xe^B)
=\det(1+\kappa L_x)
=\prod_{k\ge0}(1+\kappa x^k)
=:\mathcal Z_x^0(\kappa).
\tag{14}
\]

For small \(\kappa\), this follows by taking traces of powers of the triangular operator \(L_xe^B\), whose diagonal is \(x^k\); equality for every \(\kappa\) follows from entire continuation. Away from the zeros of (14), the exact remaining factor is

\[
\boxed{
\frac{\mathcal Z_x}{\mathcal Z_x^0}
=\det\left(1+\mathcal R_{\kappa,x,B}(C-1)\right),
\qquad
\mathcal R_{\kappa,x,B}
=\kappa L_xe^B(1+\kappa L_xe^B)^{-1}.
}
\tag{15}
\]

The resolvent in (15) depends on the same Gaussian negative source as \(C\). It is not a positive contraction for the physical complex scalar parameter.

## Complete commutator determinant

The unweighted commutator determinant is nevertheless explicit:

\[
\boxed{\det C(A,B)
=\exp\operatorname{Tr}[B,A]
=\exp\left(\sum_{m\ge1}\frac{a_mb_m}{m}\right).}
\tag{16}
\]

Indeed, \(\operatorname{Tr}[(S^*)^n,S^m]=m\delta_{mn}\). For completeness, differentiate the determinant of
\(e^{-B}e^{-sA}e^Be^{sA}\). The trace-class logarithmic derivative has constant trace
\(\operatorname{Tr}[B,A]\), by the Duhamel formula and invariance of the trace under bounded similarity. Integrating from \(s=0\) to \(s=1\) proves (16). This is the multiplicative-commutator formula used in the Toeplitz setting, for example in [Basor–Conrey, arXiv:2306.13635v3, Section 3](https://arxiv.org/abs/2306.13635v3).

Under the physical Gaussian substitution (5), its average is

\[
\mathbb E\det C
=\prod_{m\ge1}(1-h_m)^{-1},
\tag{17}
\]

whenever the complete Gaussian product is integrable, for example if
\(\inf_m\operatorname{Re}(1-h_m)>0\) and \(\sum_m|h_m|<\infty\).

Equation (17) is the stable Gaussian factor. Replacing the determinant in (15) by \(\det C\) would set its nonnormal resolvent to the identity and remove the finite-rank boundary response. Neither (9) nor (16) licenses that replacement. In particular, the physical accretivity of \(1-h_m\) does not by itself prove integrability or a pressure bound for (15).

## Uniform bounded-field estimate and its limit

If \(|\kappa|e^{b_*}<1\), the Neumann bound and (13) give

\[
\|\mathcal R_{\kappa,x,B}\|
\le\frac{|\kappa|e^{b_*}}{1-|\kappa|e^{b_*}},
\]

\[
\boxed{
\log\left|\frac{\mathcal Z_x}{\mathcal Z_x^0}\right|
\le
\frac{|\kappa|e^{b_*}}{1-|\kappa|e^{b_*}}
e^{2(a_*+b_*)}Q(a,b).
}
\tag{18}
\]

There is no \(1/(1-|x|)\) or scalar-resonance denominator in this estimate. For every fixed bounded field set, it is uniform in the entire scalar disk and controls the exact signed determinant ratio.

This does not survive the required Gaussian average by the same argument. The right side in the exponential determinant estimate grows exponentially in field norm. Exponentiating it gives a double-exponential majorant, which is not Gaussian integrable. The condition \(|\kappa|e^{b_*}<1\) also fails on an unbounded field domain for every fixed nonzero \(\kappa\).

Choosing a field-dependent Cauchy radius does not repair the rate for free. For example,
\(\kappa=e^{-b_*}/(2N)\) yields a coefficient factor

\[
|\kappa|^{-N}=(2N)^N e^{Nb_*}.
\tag{19}
\]

Its Gaussian average can have an \(e^{O(N^2)}\) cost. That is precisely the scale which must be bounded below \(0.003056N^2\) at \(t=2/9\), or \(0.027N^2\) at \(t=1/4\), for the improved gravitational tests. No such small constant follows from (18).

Thus a usable constructive theorem must control the signed determinant in (15) on the macroscopic Gaussian field range, or prove an integrable estimate after a justified contour change. The fixed-field trace-class property and the exact stable factor (17) do not control that range.

## First connected Ward cancellation

The same boundary mechanism can be evaluated without auxiliary Gaussian fields at first source order. In the normalized free grand ensemble, let

\[
n_k=\frac{\kappa x^k}{1+\kappa x^k}.
\]

For \(m\ge1\), its exact connected linear-statistic covariance is

\[
\left\langle P_mP_{-m}\right\rangle_0
=\sum_{k\ge0}n_k(1-n_{k+m}).
\]

The elementary identity

\[
(1-x^m)n_k(1-n_{k+m})=n_k-n_{k+m}
\]

telescopes to

\[
\boxed{
(1-x^m)\left\langle P_mP_{-m}\right\rangle_0
=\sum_{k=0}^{m-1}n_k.
}
\tag{20}
\]

For \(|\kappa|<1\), the complete first regular-source insertion therefore obeys

\[
\left|
\sum_{m\ge1}\frac{g_m}{m}
\left\langle P_mP_{-m}\right\rangle_0
\right|
\le\frac{|\kappa|}{1-|\kappa|}
\sum_{m\ge1}|h_m|.
\tag{21}
\]

This is a genuine signed cancellation of the thermal small denominator, uniform over scalar phase and all source modes. The original singlet adds the separate rank-independent term \(-G\). Higher connected insertions cannot be inferred by multiplying (20): they contain the same noncommuting boundary response which appears in (15).

## Scope

The new exact output is (9)–(18), together with the evaluated complete first-source identity (20)–(21). Every physical mode and the \(SU(N)\) factor are retained by (6). No grand-rank/Gaussian exchange is assumed.

The actual-parameter reference \(f_m^{\rm ref}=(x^m-p^m)/(1-p^m)\) is a Macdonald many-body reference. It is not the one-particle operator \(L_x\), so the identities above do not transfer to it by substituting \(h_m\mapsto H_m\). An infinite-layer fermion representation would need its own exact determinant and completion theorem.

No signed pressure bound at either target radius, no interior coefficient counterexample, and no obstruction to the physical pressure test is claimed. The standard exponential trace-class majorant fails to close the Gaussian average; that is a limitation of this estimate, not evidence that the signed index has positive quadratic pressure.
