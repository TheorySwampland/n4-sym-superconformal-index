# Endpoint quadrature defect and its inner correction

Date: 2026-10-23. Midpoint quantiles of the exact coarse contour retain a nonzero cotangent quadrature defect at each fixed distance, measured in particle labels, from a seam. The defect has a universal half-lattice profile. A bounded odd correction solves its discrete linear equation exactly and removes the leading defect. Its displacement is smaller than the local gap by one logarithmic factor.

The result is local in particle labels at a fixed coarse stage. It does not solve the optical color equation, prove an inverse for a whole finite array, or construct an exact finite-rank critical point. The complete original modular source is smooth on the relevant strip and contributes only a vanishing quadrature error to this local calculation. The deduction awaits separate independent review.

The coarse contour, its exact logarithmic coefficient, and its source dependence are from [the exact contour construction](finite-beta-exact-coarse-contour-correction-34.md). The different optical matching condition is [the assembly equation](finite-beta-acoustic-microcell-assembly-34.md), equation (27).

## Endpoint normal form

Fix a coarse stage \(M\ge4\). Keep the original regulator \(\delta_N=\beta/N^2\). The logarithmic density coefficient is
\[
c=-\frac{i\gamma}{\pi},\qquad
\gamma=\frac1M+2\sum_{l\ge1}lC_{lM}(\delta_N)A_l,
\qquad
C=-\frac1c=-\frac{i\pi}{\gamma}.
\tag{1}
\]
In particular, \(c\ne0\). The complete-source estimates make \(\gamma\) exponentially close to \(1/M\).

The analytic logarithmic form of the density in the coarse-contour note gives, near \(z=0\),
\[
\rho(z)=c\log z+d_0+O(z^2\log z),
\qquad
X(z)=cz\log z+dz+O(z^3\log z),
\qquad d=d_0-c.
\tag{2}
\]
The stronger remainder follows because the analytic coefficients multiplying the logarithm and the analytic remainder in that note are cosine series. Their first derivatives vanish at zero. The weaker differentiated bounds \(o(1)\) in \(\rho-c\log z-d_0\) would also suffice for the limit below.

Let \(Y(t)=X^{-1}(t)\) on \(0<t<1\). Extend across the seam by
\[
Y(-t)=-Y(t),\qquad
Y(t+1)=Y(t)+1.
\tag{3}
\]
This agrees with \(Y(1-t)=1-Y(t)\). It is convenient to work on the parameter circle \([-1/2,1/2]\).

For \(K\to\infty\), define \(\Lambda_K\) by the exact normalization
\[
Y(1/K)=\frac{C}{K\Lambda_K}.
\tag{4}
\]
The chosen logarithm in (2) yields
\[
\Lambda_K
=\log K+\log\Lambda_K-\log C-\frac dc+o(1)
=\log K+\log\log K+O_M(1).
\tag{5}
\]
The quantity \(\Lambda_K\) can be complex, but its real part tends to \(+\infty\), and its imaginary part stays bounded at a fixed stage.

For every fixed real \(s\), with \(g(s)=s\log|s|\) and \(g(0)=0\),
\[
\boxed{
Y(s/K)=\frac{C}{K\Lambda_K}
\left[s+\frac{g(s)}{\Lambda_K}+o(\Lambda_K^{-1})\right].
}
\tag{6}
\]
The expansion is locally uniform in \(s\), including zero. On compact subsets avoiding zero, it can be differentiated:
\[
\begin{aligned}
Y'(s/K)
&=\frac{C}{\Lambda_K}
\left[1+\frac{\log|s|+1}{\Lambda_K}+o(\Lambda_K^{-1})\right],\\
\frac{Y''(s/K)}{K\,Y'(s/K)^2}
&\longrightarrow\frac1{Cs}.
\end{aligned}
\tag{7}
\]
For \(s<0\), the second line has the corresponding odd sign.

One way to obtain uniform bounds behind these expansions is to put
\[
\psi(t)=\frac{t}{Y(t)},\qquad t>0.
\]
Equations (2) and \(X(Y(t))=t\) give
\[
\rho(Y(t))-\psi(t)=c+o(1),
\qquad
t\psi'(t)=\psi(t)\frac{\rho(Y(t))-\psi(t)}{\rho(Y(t))}.
\tag{8}
\]
Thus \(t\psi'(t)\) is bounded near zero, and
\[
|\psi(t)-\psi(u)|\le C_M|\log(t/u)|,\qquad
|\psi(t)|\le C_M(1+|\log t|).
\tag{9}
\]
These estimates also follow uniformly for the original regulators at fixed \(M\). The constants here and below may depend on that fixed stage.

## Exact cotangent comparison

Take midpoint quantiles \(t_b=b/K\), where \(b\in\mathbb Z+1/2\) runs over one period. For definiteness, take even \(K\), with
\[
b=-K/2+1/2,\ldots,K/2-1/2.
\]
The odd-\(K\) choice changes only the placement of a point at the opposite end of the period and has the same limit.

Fix \(a\in\mathbb Z+1/2\), independently of \(K\). Define the cotangent sum-minus-integral defect
\[
\begin{aligned}
\Delta_K(a)
={}&\frac1K\sum_{b\ne a}
2\pi\cot\pi\bigl(Y(a/K)-Y(b/K)\bigr)\\
&-\operatorname{PV}\int_{-1/2}^{1/2}
2\pi\cot\pi\bigl(Y(a/K)-Y(t)\bigr)\,dt.
\end{aligned}
\tag{10}
\]
The principal value is taken symmetrically in the parameter at \(t=a/K\). This is a comparison with the coarse contour force; it does not assume that a particlewise force can be inferred from moment cancellation alone.

For a physical \(M\)-fold replica array with \(N=MK\) and folded positions \((p+Y(t_b))/M\), equation (10) is exactly the normalized physical cotangent defect. Indeed,
\[
\sum_{p=0}^{M-1}
\cot\frac{\pi(z+p)}M=M\cot\pi z.
\tag{11}
\]
The replicas with the same quantile label but different period have zero total cotangent contribution. Integer lift colors do not change the cotangent term.

The reference parameter grid provides an exact cancellation:
\[
\frac1K\sum_{b\ne a}2\pi\cot\frac{\pi(a-b)}K=0,
\qquad
\operatorname{PV}\int_{-1/2}^{1/2}
2\pi\cot\pi(a/K-t)\,dt=0.
\tag{12}
\]
Subtract this kernel with its actual singular coefficient. Put \(t_a=a/K\), \(Y_a=Y(t_a)\), and
\[
R_{K,a}(t)
=2\pi\cot\pi(Y_a-Y(t))
-\frac{2\pi}{Y'(t_a)}\cot\pi(t_a-t).
\tag{13}
\]
The singularity at \(t_a\) is removable, with
\[
R_{K,a}(t_a)=\frac{Y''(t_a)}{Y'(t_a)^2}.
\tag{14}
\]
Consequently
\[
\Delta_K(a)
=\frac1K\sum_bR_{K,a}(b/K)
-\int_{-1/2}^{1/2}R_{K,a}(t)\,dt
-\frac1K R_{K,a}(t_a).
\tag{15}
\]
The last term is essential: the discrete physical sum omits the self interaction, while the regularized quadrature sum includes its removable value.

## Universal half-lattice defect

Define
\[
F_a(s)=\frac{g(a)-g(s)}{(a-s)^2},
\qquad
J_a(s)=F_a(s)-\frac{g'(a)}{a-s}.
\tag{16}
\]
The function \(J_a\) extends continuously at \(s=a\), with
\[
J_a(a)=-\frac{1}{2a}.
\]
Equation (6) implies
\[
\frac1K R_{K,a}(s/K)\longrightarrow-\frac2C J_a(s).
\tag{17}
\]

The relevant symmetric integral is elementary:
\[
\boxed{
\operatorname{PV}\int_{\mathbb R}F_a(s)\,ds
=-\frac{\pi^2}{2}\operatorname{sgn}(a).
}
\tag{18}
\]
To check it, differentiate
\[
\frac{g(a)-g(s)}{a-s}
\]
with respect to \(s\), and integrate by parts. The symmetric boundary difference tends to zero, leaving
\[
\operatorname{PV}\int_{\mathbb R}\frac{\log|s|+1}{a-s}\,ds.
\]
The constant integrates to zero. At \(a>0\), scaling and pairing \(s,-s\) reduce the logarithmic integral to
\[
2\operatorname{PV}\int_0^\infty\frac{\log t}{1-t^2}\,dt=-\frac{\pi^2}{2}.
\]
The negative case follows by reflection.

Let
\[
\boxed{
H(a)=
\sum_{\substack{b\in\mathbb Z+1/2\\b\ne a}}
\frac{g(a)-g(b)}{(a-b)^2}
+\frac{\pi^2}{2}\operatorname{sgn}(a).
}
\tag{19}
\]
The sum is understood with symmetric tails. Pairing \(b\) and \(-b\), or pairing \(b=a+n\) and \(a-n\), makes it absolutely convergent. The two conventions have the same limit.

The exact endpoint limit is
\[
\boxed{
\Delta_K(a)\longrightarrow-\frac2C H(a)
=-\frac{2i\gamma}{\pi}H(a).
}
\tag{20}
\]
If the original regulator changes with \(K\), the uniform version is
\[
\Delta_K(a)+\frac{2i\gamma_N}{\pi}H(a)\longrightarrow0
\]
at fixed \(M\).

Here is a tail argument completing the local expansion (17). Pair \(t\) and \(-t\), and write \(t=s/K\), \(t_a=a/K>0\). The rational singular part of the paired kernel in (13), after division by \(K\), equals
\[
4a\left[
\frac{\psi(t)^2/\psi(t_a)}
{a^2\psi(t)^2/\psi(t_a)^2-s^2}
-\frac{\rho(Y_a)}{a^2-s^2}
\right].
\tag{21}
\]
For \(s\) larger than a fixed multiple of \(a\), the ratio
\(U=\psi(t)/\psi(t_a)\) is bounded, and both denominators have size comparable with \(s^2\). The cancellation can be kept exact:
\[
\begin{aligned}
&\frac{\psi(t_a)U^2}{a^2U^2-s^2}
-\frac{\rho(Y_a)}{a^2-s^2}\\
&\quad=
\frac{\psi(t_a)s^2(1-U^2)}
{(a^2U^2-s^2)(a^2-s^2)}
+\frac{\psi(t_a)-\rho(Y_a)}{a^2-s^2}.
\end{aligned}
\tag{22}
\]
By (8)–(9), its modulus is at most
\[
C_a\frac{1+\log s}{s^2},
\tag{23}
\]
uniformly for large \(K\). Expanding the two denominators separately before subtracting would lose this bound by leaving an artificial factor \(\log K\).

The paired regular remainder of \(2\pi\cot\pi z-2/z\), including the parameter reference, is \(O_M(\log K/K^2)\) after division by \(K\). This is also bounded by the right side of (23) for \(s\le K/2\). Away from the seam, compactness of the contour and its avoidance of the integer endpoints give the same estimate. Thus the paired rescaled kernel has an integrable, summable tail independent of \(K\). Its local convergence, its removable value (14), and dominated convergence in (15) prove (20).

This proof uses the actual nonlinear endpoint map. A bound obtained by freezing \(Y'\) at the first quantile would miss the finite limit.

## Nonzero first defect

At the first positive midpoint \(a=1/2\), (19) has the exact convergent representation
\[
\boxed{
\begin{aligned}
H(1/2)
={}&\frac{\pi^2}{2}-(1+\log2)\zeta(2)+\zeta'(2)\\
&+\sum_{r\ge1}\frac{\zeta(2r+2)}{2r(2r+1)4^r}
\approx1.26085312122.
\end{aligned}
}
\tag{24}
\]
To derive it, write the lattice sum as
\[
\sum_{n\ge1}
\frac{2g(1/2)-g(n+1/2)+g(n-1/2)}{n^2}
\]
and use
\[
g(n+1/2)-g(n-1/2)
=\log n+1-\sum_{r\ge1}
\frac{1}{2r(2r+1)4^r n^{2r}}.
\]
The series in (24) has positive terms and a geometric tail.

Nonvanishing does not depend on the decimal evaluation. In fact \(H(1/2)>1\). One elementary bound is \(-\zeta'(2)<1\): for \(f(x)=\log x/x^2\), convexity on \([5/2,\infty)\) gives
\[
\sum_{n\ge2}f(n)
\le f(2)+\int_{5/2}^\infty f(x)\,dx<1.
\]
Together with \(\pi>3.1\), \(\log2<0.7\), and positivity of the last sum in (24), this gives
\[
H(1/2)>\frac{(3.1)^2(2-0.7)}6-1>1.
\]

The profile is odd. Its large-label behavior is
\[
\boxed{
H(a)=\frac1{2a}+O(|a|^{-3}),
\qquad a\in\mathbb Z+1/2,\quad |a|\to\infty.
}
\tag{25}
\]
A Fourier proof is included below. Thus the anomaly is localized in label space in the sense of a decaying force profile, but it is not zero at any fixed distance from the seam.

At a fixed stage, (20) is a nonzero \(K^0\) limit. Across a later slowly increasing stage sequence, \(\gamma\sim1/M\), so its size is \(O(M^{-1})\), not an order-one lower bound independent of \(M\).

## Bounded inverse on the half-lattice

Define the translation-invariant operator
\[
(\mathcal L h)(a)
=\sum_{\substack{b\in\mathbb Z+1/2\\b\ne a}}
\frac{h(a)-h(b)}{(a-b)^2}.
\tag{26}
\]
For bounded \(h\), the sum converges absolutely. Its symbol on \(-\pi\le\theta\le\pi\) is
\[
\ell(\theta)
=\sum_{n\ne0}\frac{1-e^{in\theta}}{n^2}
=\pi|\theta|-\frac{\theta^2}{2}.
\tag{27}
\]

There is a real, bounded, odd profile \(h\) such that
\[
\boxed{
\mathcal Lh=-H,\qquad
h(a)\longrightarrow-\frac14\operatorname{sgn}(a)
\quad\text{as }|a|\to\infty.
}
\tag{28}
\]
The opposite quarter-shifts are limits of the correction profile, not changes of the leading midpoint labels.

An explicit integral supplies the inverse. For \(0<\theta<\pi\), let
\[
\begin{aligned}
G_0(\theta)
&=\frac1{\theta^2}
+\sum_{n\ge1}(-1)^n
\left[
\frac1{(\theta+2\pi n)^2}
-\frac1{(\theta-2\pi n)^2}
\right],\\
R(\theta)
&=\frac{\pi^2}{2\ell(\theta)\sin(\theta/2)}
-\pi G_0(\theta),\\
\boxed{\quad
h(a)&=-\frac1\pi\int_0^\pi R(\theta)\sin(a\theta)\,d\theta.
\quad}
\end{aligned}
\tag{29}
\]
The series for \(G_0\) and its derivatives converge normally away from zero. Its paired tail is \(O(n^{-3})\) on this interval. At the only singular endpoint,
\[
G_0(\theta)=\frac1{\theta^2}+O(\theta),
\qquad
\boxed{R(\theta)=\frac1{2\theta}+O(1).}
\tag{30}
\]
The integral in (29) is therefore ordinary and convergent for every label \(a\).

For completeness, the Fourier identity behind (29) is
\[
\widehat H(\theta)
=\ell(\theta)G(\theta)-\frac{i\pi^2}{2\sin(\theta/2)},
\qquad
G(\theta)=i\pi G_0(\theta)\quad(0<\theta<\pi),
\tag{31}
\]
extended oddly to negative \(\theta\). These transforms use
\(\widehat f(\theta)=\sum_{a\in\mathbb Z+1/2}f(a)e^{-ia\theta}\); hence they are antiperiodic under \(\theta\mapsto\theta+2\pi\).

Here is a way to derive (31) without assuming ordinary summability of \(g(a)=a\log|a|\). The continuous Fourier transform, away from zero, is
\[
\widehat g_{\mathbb R}(\xi)
=\frac{i\pi\,\operatorname{sgn}\xi}{\xi^2}.
\]
It follows either by differentiating the transform of
\(\operatorname{sgn}(x)|x|^z\) at \(z=1\), or by differentiating \(g\) twice and using \(g''=\operatorname{PV}(1/x)\). Half-lattice sampling gives the aliases
\[
G(\theta)=i\pi\sum_{n\in\mathbb Z}
(-1)^n\frac{\operatorname{sgn}(\theta+2\pi n)}
{(\theta+2\pi n)^2}.
\]
The continuous operator in (18) has symbol \(\pi|\xi|\), whereas the discrete operator has symbol \(\ell(\theta)\). Thus their difference has the transform obtained by summing
\[
i\pi(-1)^n
\bigl[\ell(\theta)-\pi|\theta+2\pi n|\bigr]
\frac{\operatorname{sgn}(\theta+2\pi n)}
{(\theta+2\pi n)^2}.
\tag{32}
\]
The \(n=0\) singularity cancels to a bounded one-sided limit; pairing \(n,-n\) makes the other tails convergent. Equivalently, one may insert an exponential regularization, pair the spatial differences in (19), and then remove the regularization. Any affine ambiguity in the transform of \(g\) disappears in this discrete-minus-continuous difference.

Finally,
\[
\sum_{n\in\mathbb Z}\frac{(-1)^n}{\theta+2\pi n}
=\frac1{2\sin(\theta/2)}
\]
reduces (32) to (31). This also proves that the Fourier coefficients of the bounded function in (31) are exactly the convergent real-space values in (19).

Equations (29)–(31) give
\[
\widehat h=-\frac{\widehat H}{\ell}.
\]
The cancellation in (30) is the crucial point: the two terms separately have order \(\theta^{-2}\), while their difference has only the odd principal-value singularity \(1/(2\theta)\). Directly,
\[
h(a)
=-\frac1{2\pi}\operatorname{Si}(\pi a)
-\frac1\pi\int_0^\pi
\left[R(\theta)-\frac1{2\theta}\right]\sin(a\theta)\,d\theta.
\tag{33}
\]
The second integrand is integrable. The sine integral is bounded, and the Riemann–Lebesgue lemma proves the limit in (28). Thus \(h\) is bounded and odd. Multiplication by \(\ell\), or direct substitution in the absolutely convergent sum (26), proves \(\mathcal Lh=-H\).

The same calculation proves (25). Near zero,
\[
\widehat H(\theta)
=-\frac{i\pi}{2}\operatorname{sgn}\theta
-\frac{i\pi^2}{24}\theta+O(\theta|\theta|).
\tag{34}
\]
The first term has half-lattice Fourier coefficient \(1/(2a)\), since \(\cos(\pi a)=0\). After subtracting it, the remaining function and its first derivative match across zero and across the antiperiodic boundary; its second derivative has at most finite jumps. Three integrations by parts give the remainder \(O(|a|^{-3})\).

## Cutoff and nonlinear remainder

The bounded solution gives an actual small change of the quantile coordinates. Let \(\chi\) be an even smooth cutoff equal to one on \([-1,1]\) and zero outside \([-2,2]\). Take, for example,
\[
R_K=(\log K)^{1/4},
\qquad
h_K(a)=h(a)\chi(a/R_K).
\]
Define
\[
\boxed{
\widetilde Y_a
=Y(a/K)+\frac{C}{K\Lambda_K^2}h_K(a).
}
\tag{35}
\]
The correction is odd and preserves the reflection mean. For each fixed \(a\),
\[
\boxed{
\frac1K\sum_{b\ne a}
2\pi\cot\pi(\widetilde Y_a-\widetilde Y_b)
-\operatorname{PV}\int_{-1/2}^{1/2}
2\pi\cot\pi(Y(a/K)-Y(t))\,dt
\longrightarrow0.
}
\tag{36}
\]
The continuum reference in (36) is evaluated at the original quantile. The small change of the nonsingular external force at the target is treated separately below.

To prove (36), first linearize the discrete cotangent sum. For any fixed labels \(a,b\),
\[
Y(a/K)-Y(b/K)
=\frac{C}{K\Lambda_K}(a-b)(1+o(1)).
\]
Hence the linear force change tends to
\[
-\frac2C\sum_{b\ne a}
\frac{h(a)-h(b)}{(a-b)^2}
=-\frac2C\mathcal Lh(a)
=\frac2C H(a),
\tag{37}
\]
which cancels (20).

The cutoff does not affect this limit. For fixed \(a\), its contribution to the limiting discrete operator is at most
\[
C\|h\|_\infty\sum_{|b|>R_K}\frac1{|a-b|^2}
=O(R_K^{-1}).
\tag{38}
\]
For the actual coefficients, the endpoint bounds (8)–(9) give
\[
\operatorname{dist}\bigl(Y(a/K)-Y(b/K),\mathbb Z\bigr)
\ge c_a\frac{|C|}{K|\Lambda_K|}|a-b|
\]
while \(b/K\) stays in a fixed small seam neighborhood. Outside it, compact separation from the integer endpoints gives a stronger bound for this fixed target. These estimates justify passage to the infinite sum in (37).

On the cutoff region, the expansion (6) and its derivative are uniform because
\(\log R_K=o(\log K)\). In particular, for distinct midpoint labels there,
\[
|Y(a/K)-Y(b/K)|
\ge\frac{|C|}{K|\Lambda_K|}|a-b|
\left[1-O_M\!\left(\frac{1+\log R_K}{|\Lambda_K|}\right)\right].
\tag{39}
\]
The points on opposite sides of zero are estimated by oddness and their positive-label expansions. A derivative bound through \(t=0\) is neither used nor valid at the required scale.

The correction changes every such pair difference by at most
\[
\frac{2|C|\|h\|_\infty}{K|\Lambda_K|^2}.
\]
Thus its relative effect on the smallest endpoint gap is \(O_M(|\Lambda_K|^{-1})\). It preserves the local divisor guard for all sufficiently large \(K\).

Finally, the quadratic cotangent remainder at a fixed target is bounded by
\[
\frac{C_a}{K}
\sum_{b\ne a}
\frac{(|C|/(K|\Lambda_K|^2))^2}
{(|C|\,|a-b|/(K|\Lambda_K|))^3}
=O_M(|\Lambda_K|^{-1}).
\tag{40}
\]
The smooth part of the cotangent and the remote compact region contribute smaller terms. This proves (36) with a genuine nonlinear evaluation of the displaced finite sum, rather than only a formal Jacobian response.

For the physical replica coordinates, divide (35) by \(M\) and use \(N=MK\):
\[
\boxed{
\delta r_a=\frac{C}{N\Lambda_K^2}h_K(a),\qquad
\text{local gap}\asymp\frac{|C|}{N|\Lambda_K|}.
}
\tag{41}
\]
This explains the additional inverse logarithm in the correction scale.

## Complete smooth source

The singular comparison above concerns only the cotangent term. The Gaussian and the complete modular source are treated at the original \(\delta_N\), without truncating any harmonic.

At a fixed stage, the coarse contour lies in a fixed smaller source strip. Normal convergence of the physical series gives uniform bounds there for
\[
S_{\delta_N},\qquad S_{\delta_N}',\qquad S_{\delta_N}'',
\]
for every original regulator with \(N\ge2\). The cumulative contour has bounded \(Y'\); indeed \(Y'\to0\) at the seam and is analytic away from it. Consequently a smooth source kernel composed with this contour is uniformly Lipschitz in its parameter.

For ordinary midpoint quadrature on each of finitely many coarse intervals, the source sum-minus-integral error is therefore
\[
O_M(K^{-1}).
\tag{42}
\]
The same conclusion holds for a fixed periodic color word on either side of the seam, with the appropriate coarse fractions: its centered color sequence has bounded partial sums, and summation by parts bounds the weighted smooth-kernel error by \(K^{-1}\) times that primitive bound and the kernel's total variation. A fixed finite change of the joining word also costs \(O_M(K^{-1})\).

The displacement (35) changes the complete smooth source by at most
\[
O_M\!\left(\frac1{K|\Lambda_K|^2}\right).
\tag{43}
\]
For trace-centered reflection arrays, the Gaussian average is exact; in a more general bounded-discrepancy assembly its quadrature error is bounded in the same way. Thus neither the entire modular source nor the Gaussian quadrature can absorb or change the nonzero constant (20). After the inner correction, these smooth errors still vanish.

Equations (42)–(43) concern discretization error relative to the prescribed coarse reference. They do not remove the individual affine optical force
\[
(x_p-\epsilon_a)\,[2\pi i+\omega(Y)]
\]
identified in the assembly note. That force requires its own color-dependent correction. When an optical correction is superposed, its strain and cross remainder must be controlled; this note does not assume that step has already been completed.

## Scope of the local conclusion

The quantile mesh is locally uniform at leading order, but its first logarithmic variation produces the nonzero force (20). A frozen locally uniform cell does not account for that variation. The additional bounded acoustic profile (28) supplies the corresponding inner correction and preserves the leading seam clearance.

The proof is uniform in the original regulators at each fixed \(M\), and applies to every fixed finite set of signed particle labels. It does not supply uniform estimates when both the stage and the observed label range grow arbitrarily. In particular, the endpoint expansion requires \(\log K\) to dominate the stage-dependent constant in (5), which is of order \(M\) in the bare density.

Combining this acoustic correction with a separately justified optical joining model can address pointwise forces near one seam, subject to the far-field and nondivisor assumptions of that model. No conclusion about all particles, an all-rank global inverse, exact finite-rank stationarity, or a physical-cycle contribution follows from the endpoint calculation alone.
