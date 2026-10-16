# Entropy bound scaling

This note proves the large-charge asymptotics of the gravitational dressing functional and of the unrestricted boson–fermion coefficient majorant used in [the bound scan](entropy-bound-scan.md). Every fixed ray in the interior domain has the same asymptotic ratio between these two quantities: approximately \(1.28366\). Consequently, a counterexample obtained by making that particular upper bound smaller than the gravitational entropy cannot come from the leading asymptotic on a fixed interior ray.

These are asymptotics as an additional charge parameter \(T\to\infty\). The index problem first fixes the intensive charge \(\alpha\) and takes the rank \(N\to\infty\). No interchange of those limits is used or established here. In particular, the result does not determine the exact index-coefficient rate.

## Statement

Fix

\[
u=(u_1,u_2,u_3,v)\in\mathscr D,
\qquad m=\min_i u_i,
\qquad M=m(m+v).
\]

By the domain formula in [the geometry note](geometry.md), \(m>0\) and \(m+v>0\). Then

\[
\boxed{
\widehat s_{\mathrm{dress}}(Tu)
=\pi\sqrt3\left(\frac M2\right)^{1/3}T^{2/3}
+o(T^{2/3}).
}
\tag{1}
\]

For positive chemical potentials \(\beta_i\), define

\[
\omega_1=\beta_4>0,
\qquad
\omega_2=\beta_1+\beta_2+\beta_3-\beta_4>0,
\]

and let \(H_{\mathrm{BF}}\) be the unrestricted boson–fermion logarithmic partition function defined below. Its optimized bound is

\[
U_{\mathrm{BF}}(\alpha)
=\inf_{\substack{\beta_i>0\ (i=1,2,3)\\\omega_1,\omega_2>0}}
\left[H_{\mathrm{BF}}(\beta)+\sum_{i=1}^3\beta_i\alpha_i+\beta_4\alpha_4\right].
\tag{2}
\]

Writing

\[
C=3\zeta(3)+3\eta(3)=\frac{21}{4}\zeta(3),
\]

where \(\eta(3)=\sum_{k\ge1}(-1)^{k+1}k^{-3}\), one has

\[
\boxed{
U_{\mathrm{BF}}(Tu)
=3(CM)^{1/3}T^{2/3}+o(T^{2/3}).
}
\tag{3}
\]

Therefore

\[
\boxed{
\lim_{T\to\infty}
\frac{U_{\mathrm{BF}}(Tu)}{\widehat s_{\mathrm{dress}}(Tu)}
=\left(\frac{18C}{\pi^3\sqrt3}\right)^{1/3}
=1.283656615\ldots.
}
\tag{4}
\]

The coefficients multiplying \(M^{1/3}T^{2/3}\) are \(4.318840528\ldots\) for gravity and \(5.543908215\ldots\) for the bound.

## Gravitational upper bound

For a feasible core, use

\[
Q=q_1+q_2+q_3,
\qquad K=q_1q_2+q_1q_3+q_2q_3,
\qquad J=j_1+j_2,
\]

and set

\[
R=(q_1+q_2)(q_1+q_3)(q_2+q_3)
=QK-q_1q_2q_3.
\]

Pairwise positivity gives \(Q,J,R\ge0\). A positive-entropy core has \(K>0\), because \(A=K-J/2>0\). Such a core satisfies

\[
QK\le\frac98R,
\qquad
K\le\frac34R^{2/3}.
\tag{5}
\]

To prove the first inequality, if all electric charges are nonnegative, expand \(QK\): the six mixed cubic monomials have geometric mean \(q_1q_2q_3\), so \(QK\ge9q_1q_2q_3\). Thus \(R\ge8QK/9\). If an electric charge is negative, pairwise positivity permits at most one such charge, and \(q_1q_2q_3\le0\); then \(R\ge QK\). The second inequality follows from the first and \(Q^2\ge3K\):

\[
\sqrt3K^{3/2}\le QK\le\frac98R.
\]

The sheet equation gives the exact identity

\[
R=\frac{j_1j_2}{2}
+\frac{(Q+1/2)J}{2}-\frac K2.
\tag{6}
\]

Compactness from the geometry note bounds every component of every feasible core at \(Tu\) by \(O(T)\). Equation (6) consequently gives \(R=O(T^2)\), uniformly over feasible cores, and (5) then gives \(K=O(T^{4/3})\).

The construction in the next section supplies entropy of order \(T^{2/3}\). Hence a maximizing core has \(K\ge A\ge cT^{4/3}\) for some \(c>0\) and all sufficiently large \(T\). Combining \(QK\le9R/8\) with \(R=O(T^2)\) shows

\[
Q=O(T^{2/3}),\qquad |q_i|\le Q=O(T^{2/3}).
\]

Here \(|q_i|\le Q\) follows directly from the pairwise electric inequalities, including when one electric charge is negative. Equation (6) therefore simplifies to

\[
R=\frac{j_1j_2}{2}+o(T^2).
\tag{7}
\]

The six feasibility bounds from the geometry note imply

\[
\frac{j_2}{T}\le m+o(1),
\qquad
\frac{j_1}{T}\le m+v+o(1).
\tag{8}
\]

Take a convergent subsequence of the bounded rescaled spins. Since \(J\ge0\), \(R\ge0\), and (7) holds, their limiting sum and product are nonnegative. Both limiting spins are therefore nonnegative. Equation (8) then bounds their product by \(M\), proving

\[
\limsup_{T\to\infty}\frac R{T^2}\le\frac M2.
\]

Using \(A\le K\le3R^{2/3}/4\) proves the upper bound in (1).

## Matching core

Set all electric charges equal to \(q\), and set

\[
j_2=Tm-q,
\qquad j_1=T(m+v)-q.
\tag{9}
\]

All projected electric charges of this core equal \(Tm\), and its projected spin difference equals \(Tv\). Electric dressing by \(T(u_i-m)\ge0\) therefore reaches \(Tu\).

Write \(n=2m+v\). Substitution into the exact sheet equation gives

\[
16q^3+8q^2+q-2Tnq-\frac{Tn}{2}-T^2M=0.
\tag{10}
\]

After setting \(q=T^{2/3}z\) and dividing by \(T^2\), the left side converges to \(16z^3-M\). Its positive zero is simple, so for sufficiently large \(T\), (10) has a positive solution with

\[
q=\left(\frac M{16}\right)^{1/3}T^{2/3}(1+o(1)).
\]

Both spins in (9) are positive, and every pairwise inequality is strict. Moreover,

\[
A=3q^2-\frac{Tn-2q}{2}
=3\left(\frac M{16}\right)^{2/3}T^{4/3}(1+o(1))>0.
\]

The sheet equation then ensures \(P=(3q+1/2)A>0\), so this is a regular core. Its entropy is the leading expression in (1), completing that proof.

## Positive oscillator representation

Put \(x_i=e^{-\beta_i}\), \(p=e^{-\omega_1}\), and \(q=e^{-\omega_2}\). In this section the symbol \(q\) is the angular fugacity, rather than the electric core charge used above. The positive and negative letters are

\[
g_{\mathrm{bos}}
=\frac{x_1+x_2+x_3}{(1-p)(1-q)},
\qquad
g_{\mathrm{fer}}
=\frac{x_1x_2+x_1x_3+x_2x_3}{(1-p)(1-q)}
+\frac p{1-p}+\frac q{1-q}.
\]

Their unrestricted Fock logarithm is

\[
H_{\mathrm{BF}}
=\sum_{k\ge1}\frac{g_{\mathrm{bos}}(x^k,p^k,q^k)
+(-1)^{k+1}g_{\mathrm{fer}}(x^k,p^k,q^k)}k.
\tag{11}
\]

Its useful positive representation is

\[
\begin{aligned}
H_{\mathrm{BF}}
={}&\sum_{i=1}^3\sum_{r,s\ge0}
-\log\left(1-e^{-\beta_i-r\omega_1-s\omega_2}\right)\\
&+\sum_{i<j}\sum_{r,s\ge0}
\log\left(1+e^{-\beta_i-\beta_j-r\omega_1-s\omega_2}\right)\\
&+\sum_{k\ge1}
\left[\log(1+e^{-k\omega_1})+\log(1+e^{-k\omega_2})\right].
\end{aligned}
\tag{12}
\]

In particular, \(H_{\mathrm{BF}}\ge0\). The derivation that this partition function yields an upper bound on the signed index coefficients is recorded separately in the bound-scan note; the argument below analyzes the variational quantity (2).

Define

\[
D(\beta)
=\sum_i\operatorname{Li}_3(e^{-\beta_i})
-\sum_{i<j}\operatorname{Li}_3(-e^{-\beta_i-\beta_j}).
\]

Each summand in (12) is decreasing in \(r\omega_1\) and \(s\omega_2\). Comparing its sum with its integral over the nonnegative quadrant gives the exact lower bound

\[
H_{\mathrm{BF}}(\beta)
\ge\frac{D(\beta)}{\omega_1\omega_2}.
\tag{13}
\]

For example, the bosonic integral is \(\operatorname{Li}_3(e^{-\beta_i})/(\omega_1\omega_2)\); the fermionic integral is \(-\operatorname{Li}_3(-e^{-\beta_i-\beta_j})/(\omega_1\omega_2)\). Hence \(D(\beta)\to C\) whenever all three \(\beta_i\to0\).

There is a corresponding upper estimate. For a bosonic term, \(1/(1-e^{-x})\le1+1/x\) gives

\[
\sum_{r,s\ge0}-\log(1-e^{-\gamma-r\omega_1-s\omega_2})
\le\frac{\operatorname{Li}_3(e^{-\gamma})}{\omega_1\omega_2}
+\left(\frac1{\omega_1}+\frac1{\omega_2}\right)
\operatorname{Li}_2(e^{-\gamma})
+\operatorname{Li}_1(e^{-\gamma}).
\tag{14}
\]

For a fermionic term, comparison with the quadrant integral, its two boundary integrals, and its corner gives the same estimate with \(\operatorname{Li}_k(e^{-\gamma})\) replaced by \(-\operatorname{Li}_k(-e^{-\gamma})\). The one-dimensional vector-fermion terms in (12) are \(O(\omega_1^{-1}+\omega_2^{-1})\). Since the dilogarithms and the fermionic corner terms are bounded, these estimates give

\[
H_{\mathrm{BF}}(\beta)
\le\frac{D(\beta)}{\omega_1\omega_2}
+O(\omega_1^{-1}+\omega_2^{-1}+1)
+\sum_i\operatorname{Li}_1(e^{-\beta_i}).
\tag{15}
\]

The implicit constant can be chosen uniformly for positive \(\beta_i\).

## Variational asymptotic

The chemical-potential cost has the exact decomposition

\[
\sum_i\beta_iTu_i+\omega_1Tv
=T\left[m\omega_2+(m+v)\omega_1
+\sum_i\beta_i(u_i-m)\right].
\tag{16}
\]

Every term on the right is nonnegative. For positive \(a,b,C\), the elementary minimization

\[
\inf_{\omega_1,\omega_2>0}
\left[\frac C{\omega_1\omega_2}+T(a\omega_1+b\omega_2)\right]
=3(Cab)^{1/3}T^{2/3}
\tag{17}
\]

has minimizer

\[
\omega_1=\left(\frac{Cb}{a^2T}\right)^{1/3},
\qquad
\omega_2=\left(\frac{Ca}{b^2T}\right)^{1/3}.
\tag{18}
\]

For an upper bound, use (18) with \(a=m+v\), \(b=m\). Choose an index attaining \(m\), assign \(\beta_i=T^{-1}\) to the other two indices, and assign the remaining positive amount \(\omega_1+\omega_2-2T^{-1}\) to the chosen index. This respects the chemical-potential constraint for all sufficiently large \(T\). The last term of (16) contributes only \(O(1)\). In (15), the boundary error is \(O(T^{1/3})\), the corner error is \(O(\log T)\), and \(D(\beta)=C+O(T^{-1/3})\). Thus

\[
U_{\mathrm{BF}}(Tu)
\le3(CM)^{1/3}T^{2/3}+O(T^{1/3}+\log T).
\tag{19}
\]

For the lower bound, take any sequence of chemical potentials whose objective in (2) is \(O(T^{2/3})\), as is sufficient by (19). Positivity of \(H_{\mathrm{BF}}\) and (16) force \(\omega_1,\omega_2=O(T^{-1/3})\). Since \(\sum_i\beta_i=\omega_1+\omega_2\), all \(\beta_i\to0\), and therefore \(D(\beta)=C-o(1)\). Equations (13), (16), and (17) give

\[
H_{\mathrm{BF}}+\beta\cdot Tu
\ge\frac{C-o(1)}{\omega_1\omega_2}
+T[(m+v)\omega_1+m\omega_2]
\ge3[(C-o(1))M]^{1/3}T^{2/3}.
\]

Together with (19), this proves (3).

## Other limiting probe

At \(v=0\), the three bare bosonic scalar modes in (12) give the elementary lower floor

\[
U_{\mathrm{BF}}(\alpha_1,\alpha_2,\alpha_3,0)
\ge\sum_{i=1}^3 h(\alpha_i),
\qquad
h(a)=(1+a)\log(1+a)-a\log a.
\tag{20}
\]

This follows by retaining only \(-\log(1-e^{-\beta_i})\) in \(H_{\mathrm{BF}}\) and minimizing each \(\beta_i a-\log(1-e^{-\beta_i})\) separately; dropping the angular constraint can only decrease the resulting infimum.

The exact fixed-grading maximum in [entropy-bound.md](entropy-bound.md) proves that the equal-charge core attains the full dressing maximum on the equal-index ray. Hence \(\widehat s_{\mathrm{dress}}(t,t,t,0)=2\pi\sqrt2\,t^{3/2}(1+O(t))\), while the floor (20) is \(3t\log(1/t)+O(t)\). The upper bound therefore also stays parametrically above the exact comparison entropy in this small-charge limit.

For the exact plateau \(\widehat s_{\mathrm{dress}}(a,B,B,0)\) in the geometry note, the limit \(B\downarrow0\) has threshold \(a_*=1/2+3B/2+O(B^2)\) and entropy \(\pi B+O(B^2)\). Its Fock bound is at least \(h(a_*)\), which tends to the positive constant \(h(1/2)\). At fixed \(B\), taking \(a\to\infty\) instead forces the bound to be at least \(h(a)=\log a+1+o(1)\), while the gravitational plateau remains constant. These limits also leave excess room in the majorant.

## Limitation

The all-ray result holds for every fixed direction \(u\in\mathscr D\); no uniform estimate is claimed as the direction itself approaches the outer boundary with \(T\). It leaves finite intensive-charge comparisons and joint boundary scalings available for other arguments. It proves a gap in this particular upper-bound method, not a gap between the actual signed index coefficients and the gravitational prediction. The algebraic and analytic derivations above remain subject to independent review.
