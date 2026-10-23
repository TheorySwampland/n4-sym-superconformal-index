# An exact obstruction to a rank-uniform insertion annulus

Date: 2026-10-23. An explicit family of character insertions shows that the rank dependence in the analytic Macdonald-moment theorem cannot be removed at fixed first nome. Even the actual highest antipodal residue is not a bounded functional on a fixed gauge annulus once the rank is sufficiently large. This is an obstruction to a uniform analytic-insertion estimate, including a simultaneous estimate for both original filtered functionals. It does not show that either prescribed filtered physical source has a large entropy.

The obstruction changes under the scaling \(p_N=e^{-\beta/N}\): the necessary annulus radius becomes fixed, and the exact family satisfies an \(e^{C N^2}\) bound with the natural root-height weight. A general normalized recurrence bound with that behavior remains open.

## Exact physical character moment

Let \(h_r\) denote the complete symmetric polynomial, and set

\[
F_{N,k}(Z)=(\det Z)^{-k}h_{Nk}(Z)
=\chi_{\lambda_{N,k}}(Z),
\qquad
\lambda_{N,k}=((N-1)k,-k,\ldots,-k),
\qquad k\ge0.
\tag{1}
\]

This is a finite symmetric Laurent polynomial of central charge zero. Its weight norm and root height are

\[
\|\lambda_{N,k}\|_1=2k(N-1),
\qquad
H(\lambda_{N,k})=\frac{kN(N-1)}2.
\tag{2}
\]

Use exactly the physical axis moment \(\mathcal M_N^G\) from [the universal-denominator theorem](macdonald-universal-insertion-denominator-34.md). The normalized moment is

\[
\boxed{
\frac{\mathcal M_N^G[F_{N,k}](t;p)}{\mathcal M_N^G[1](t;p)}
=t^{kN(N-1)/2}
\prod_{s=1}^{N-1}
\frac{(pt^{-s};p)_k}{(pt^s;p)_k}.
}
\tag{3}
\]

The same normalized expression holds for \(U(N)\) and \(SU(N)\). The physical \(U(1)\) factor is divided out once, as in the preceding axis calculation.

For completeness, (3) follows without solving the growing Stembridge triangular system. Apply the Macdonald Cauchy identity with the virtual alphabet

\[
A=\frac{1-p}{1-t},\qquad p_n[A]=\frac{1-p^n}{1-t^n}.
\]

Its left side becomes the ordinary complete-symmetric generating function:

\[
\prod_{i=1}^N\frac1{1-wZ_i}
=\sum_\nu w^{|\nu|}P_\nu(Z;p,t)Q_\nu[A;p,t].
\tag{4}
\]

Take the coefficient of \(w^{Nk}\), multiply by \((\det Z)^{-k}\), and integrate. Finite-variable orthogonality selects only \(\nu=(k^N)\), since \(P_{(k^N)}=(\det Z)^k\). Its norm equals the empty norm. Thus the normalized moment is \(Q_{(k^N)}[A]\).

The needed evaluation is the rectangular case of [Schlosser, *Macdonald polynomials and multivariable basic hypergeometric series*, equation (5.4), printed page 16](https://www.mat.univie.ac.at/~schlosse/pdf/mpbhs.pdf#page=16). With his nome renamed \(p\), it gives

\[
Q_{(k^N)}\!\left[\frac{1-v}{1-t};p,t\right]
=t^{kN(N-1)/2}
\prod_{i=1}^{N}\frac{(vt^{1-i};p)_k}{(pt^{N-i};p)_k}.
\tag{5}
\]

Setting \(v=p\) cancels the factor with exponent zero and proves (3). These identities start in the inside domain and are then continued meromorphically; the moment therefore uses the transported physical contour throughout.

## Every pole order in this family

Fix \(0<p<1\), an integer \(a\ge1\), and

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
m=\lfloor N/2\rfloor.
\tag{6}
\]

The numerator of (3) is nonzero at \(t_0\), because \(|pt_0^{-s}|=p^{1+as}<1\). Its denominator has one simple zero for each even \(s\le N-1\) with \(as\le k\), and no others. The empty physical axis moment has a simple pole for even \(N\), and is finite and nonzero for odd \(N\). Hence the exact order is

\[
\boxed{
\operatorname{pole}_{h=0}\mathcal M_N^G[F_{N,k}]
=\mathbf1_{2\mid N}
+\min\!\left\{\left\lfloor\frac{N-1}{2}\right\rfloor,
\left\lfloor\frac{k}{2a}\right\rfloor\right\}.
}
\tag{7}
\]

In particular the complete ceiling \(m\) is attained exactly when

\[
k\ge 2a\left\lfloor\frac{N-1}{2}\right\rfloor.
\tag{8}
\]

This tests the actual highest residue, rather than only a nonresonant continuation or an individual captured component.

For \(U(N)\), let

\[
\mathcal D_N(t;p)=\prod_{j=1}^N(t^j;p)_\infty,
\qquad
d_N(p)=\lim_{h\to0}h^{-m}\mathcal D_N(t(h);p)\ne0.
\]

Multiplying the exact moment by the universal denominator cancels every finite denominator in (3):

\[
\mathcal D_N(t;p)\mathcal M_N^U[F_{N,k}](t;p)
=(p;p)_\infty\,t^{kN(N-1)/2}
\prod_{s=1}^{N-1}(pt^{-s};p)_k
(p^{k+1}t^s;p)_\infty.
\tag{9}
\]

The right side is a Laurent expression with a removable singularity at \(t=0\), consistent with the entire cleared moment. At the nonzero wall (6), it gives the full highest coefficient

\[
\mathscr R_{N,k}^U
:=[h^{-m}]\mathcal M_N^U[F_{N,k}]
=\frac{(p;p)_\infty}{d_N(p)}
t_0^{kN(N-1)/2}
\prod_{s=1}^{N-1}(pt_0^{-s};p)_k
(p^{k+1}t_0^s;p)_\infty.
\tag{10}
\]

Below (8), the tail products in (10) make this coefficient zero. Above (8), every displayed factor is nonzero.

## Necessary annulus width

At fixed \(N,p,a\), sending \(k\to\infty\) in (10) gives

\[
\frac{\mathscr R_{N,k}^U}{t_0^{kN(N-1)/2}}
\longrightarrow
\frac{(p;p)_\infty}{d_N(p)}
\prod_{s=1}^{N-1}(pt_0^{-s};p)_\infty\ne0.
\tag{11}
\]

Therefore

\[
\lim_{k\to\infty}|\mathscr R_{N,k}^G|^{1/k}
=|t_0|^{N(N-1)/2}.
\tag{12}
\]

Consider the individual-eigenvalue polyannulus \(\mathbb A_R^N\) used in [the analytic-insertion theorem](macdonald-analytic-insertion-continuation-34.md). Every monomial of (1) has exponent norm at most \(2k(N-1)\). Since \(h_{Nk}\) has \(\binom{Nk+N-1}{N-1}\) monomials, all with coefficient one,

\[
R^{2k(N-1)}
\le\|F_{N,k}\|_{\mathbb A_R^N}
\le\binom{Nk+N-1}{N-1}R^{2k(N-1)}.
\tag{13}
\]

The lower bound follows by choosing one eigenvalue \(R\) and the remaining eigenvalues \(R^{-1}\); the largest monomial already has the stated magnitude and every term is positive there.

If the highest-residue functional were bounded on this annulus by any finite constant \(C_N\), taking \(k\)-th roots in

\[
|\mathscr R_{N,k}^G|\le C_N\|F_{N,k}\|_{\mathbb A_R^N}
\]

would force

\[
\boxed{R\ge |t_0|^{N/4}=p^{-aN/4}.}
\tag{14}
\]

Thus a fixed \(R\), independent of rank, cannot support a bounded highest-residue functional for all ranks at fixed \(p\). Allowing \(C_N=e^{C N^2}\), or any other finite rank-dependent constant, does not fix this obstruction: for each rank violating (14), the ratio already diverges as \(k\to\infty\).

The original central and diffuse filters satisfy their unchanged identity \(C_N+D_N=1\). If both filtered highest-residue functionals were bounded on the same annulus, their sum would bound the unfiltered functional, contradicting (14). Hence such a fixed-annulus estimate cannot hold simultaneously for both original filtered operators. This argument neither changes a filter nor identifies which filter carries the large moments, and it does not transfer the character test family to the prescribed physical source.

## Cubic-rank growth at fixed nome

There is also an obstruction within character weights of order \(N^2\). Define

\[
S_a(N)=\frac12\sum_{j=1}^N aj(aj+1)
=\frac{a^2N(N+1)(2N+1)}{12}
+\frac{aN(N+1)}4.
\tag{15}
\]

Removing the one zero in each even factor of \(\mathcal D_N\) gives

\[
\begin{aligned}
|d_N(p)|
={}&p^{-S_a(N)}m!\,2^{N-m}
(p;p)_\infty^m(-p;p)_\infty^{N-m}\\
&\times\prod_{\substack{1\le j\le N\\2\mid j}}(p;p)_{aj}
\prod_{\substack{1\le j\le N\\2\nmid j}}(-p;p)_{aj}.
\end{aligned}
\tag{16}
\]

For fixed \(p,a\), the finite products in the last line have logarithm \(O(N)\). If \(k\ge a(N-1)\), the two collections of products in (10), apart from its explicit power of \(t_0\), are bounded above and away from zero uniformly in \(N,k\). It follows that

\[
\log|\mathscr R_{N,k}^G|
=\left(S_a(N)-\frac{akN(N-1)}2\right)\log p
-\log(m!)+O_{p,a}(N).
\tag{17}
\]

In particular, for \(k/N\to c>a\),

\[
\boxed{
\lim_{N\to\infty}\frac1{N^3}\log|\mathscr R_{N,k}^G|
=|\log p|\left(\frac{ac}{2}-\frac{a^2}{6}\right)>0.
}
\tag{18}
\]

Meanwhile \(\|\lambda_{N,k}\|_1=O(N^2)\), and the logarithm of the fixed-annulus norm in (13) is \(O(N^2)\). Therefore an \(e^{C N^2}\) absolute bound on all such inserted highest residues is impossible at fixed \(p\), even after accounting for their fixed-annulus norms.

## Benchmark for a nome approaching one

Now set

\[
p_N=e^{-\beta/N},\qquad \beta>0,\qquad t_{0,N}=-p_N^{-a}.
\tag{19}
\]

The necessary radius (14) becomes the fixed number

\[
\boxed{R\ge e^{a\beta/4}.}
\tag{20}
\]

For this exact family, there is also a matching natural exponential weight with a controlled quadratic-rank prefactor. For \(k\ge a(N-1)\), every Pochhammer argument in (10), after taking absolute values and removing the explicit \(t_0\) power, has magnitude at most \(p_N\). Use

\[
-\log(p_N;p_N)_\infty\le\frac{\pi^2N}{6\beta},
\qquad
\log(-p_N;p_N)_\infty\le\frac{\pi^2N}{12\beta}.
\tag{21}
\]

These bounds follow by comparing the decreasing positive functions \(-\log(1-e^{-\beta x/N})\) and \(\log(1+e^{-\beta x/N})\) with their integrals on \((0,\infty)\). Applying (21) to (10) and (16), while discarding only factors that decrease the upper bound, yields

\[
\boxed{
|\mathscr R_{N,k}^{U}|
\le\exp\!\left(\frac{\pi^2N^2}{3\beta}\right)
|t_{0,N}|^{H(\lambda_{N,k})}
=\exp\!\left(\frac{\pi^2N^2}{3\beta}
+\frac{a\beta}{4}\|\lambda_{N,k}\|_1\right).
}
\tag{22}
\]

For \(SU(N)\), the one abelian division contributes at most \(e^{O_{a,\beta}(N)}\), which does not change the quadratic scale. This proves an explicit upper bound for the same family that forced (20), rather than merely observing that its necessary radius stops diverging.

## Consequence for the recurrence program

The factor \(|t|^{H(\lambda)}\) is intrinsic: (11)–(12) exhibit it in actual highest residues. A normalized recurrence estimate must retain or compensate for that weight. At fixed \(p\), an argument that bounds all analytic insertions on one rank-independent annulus cannot succeed. Under (19), the intrinsic factor for this family becomes the fixed weight \(e^{a\beta\|\lambda\|_1/4}\), so the exact obstruction is compatible with a useful fixed annulus.

What remains is a general bound for the source-relevant character combination, or a weighted recurrence supersolution, that avoids the \(2^N\) row majorant and the resulting \(K_T^{H(\lambda)}\) loss. The exact family and (22) do not supply that supersolution. They also do not establish a bound for either prescribed filtered source, normal derivatives, or coefficients in the physical chart \((u,z=x_3)\), where \(q=tuz/p\). Those require the physical source's signed character combination and the original coefficient chamber to remain intact.

## Absolute-row obstruction in the near-unit scale

The scale (19) removes the exact annulus obstruction, but it does not make the usual absolute-value induction in the first-minuscule Stembridge recurrence effective. This failure persists after the natural root-height weight and Weyl-dimension normalization.

Write \(T_N=|t_{0,N}|=e^{a\beta/N}\). Consider positive candidate weights of the form

\[
W_{N,\lambda}
=A_N\,\dim(V_\lambda)^{\vartheta_N}
T_N^{H(\lambda)}C^{\|\lambda\|_1},
\tag{23}
\]

where \(A_N\) is any finite positive rank-dependent factor, \(\vartheta_N\) is any finite real exponent, and \(C>0\) is fixed. In particular, \(A_N\) may be \(e^{cN^2}\) or \(e^{O(N\log N)}\). A one-step absolute recurrence induction would require

\[
\sum_{\mu<\lambda}|B_{\lambda\mu}(p_N,t_{0,N})|W_{N,\mu}
\le |B_{\lambda\lambda}(p_N,t_{0,N})|W_{N,\lambda}.
\tag{24}
\]

Choose the deeply interior dominant root-lattice weight

\[
\lambda^{(L)}=L(N-1,N-3,\ldots,1-N),\qquad L>N,
\tag{25}
\]

and let \(L\to\infty\) at fixed \(N\). Every subset \(\Theta\subseteq\{2,\ldots,N\}\) in the first-minuscule row produces a distinct already dominant weight

\[
\mu_\Theta
=\lambda^{(L)}-|\Theta|e_1+\sum_{j\in\Theta}e_j.
\tag{26}
\]

No Weyl straightening or collision occurs. The coefficient in \(A_{\lambda\mu}\) is exactly \((-t)^{|\Theta|}\). The second term of \(B\) has a factor

\[
p_N^{\lambda_1^{(L)}}
=e^{-\beta L(N-1)/N}\longrightarrow0,
\]

and the diagonal tends to one. Thus the absolute coefficient for \(\Theta\) tends to \(T_N^{|\Theta|}\).

The two grading changes are

\[
H(\mu_\Theta)-H(\lambda^{(L)})
=-\sum_{j\in\Theta}(j-1),
\qquad
\|\mu_\Theta\|_1-\|\lambda^{(L)}\|_1
=-2\#\{j\in\Theta:\lambda_j^{(L)}<0\}.
\tag{27}
\]

A transfer to a positive coordinate, or to the zero coordinate at odd rank, has no norm penalty. The Weyl dimension formula also gives

\[
\frac{\dim V_{\mu_\Theta}}{\dim V_{\lambda^{(L)}}}\longrightarrow1
\tag{28}
\]

for every fixed \(N,\Theta\): all gaps in (25) grow linearly with \(L\), while (26) changes them by bounded amounts. The rank factor \(A_N\) cancels from (24).

Consequently the normalized off-diagonal row has the exact limit

\[
\lim_{L\to\infty}
\frac{\sum_{\mu<\lambda^{(L)}}|B_{\lambda^{(L)}\mu}|W_{N,\mu}}
{|B_{\lambda^{(L)}\lambda^{(L)}}|W_{N,\lambda^{(L)}}}
=\prod_{j=2}^{N}
\left(1+T_N^{2-j}C^{-2\mathbf1_{\lambda_j^{(L)}<0}}\right)-1.
\tag{29}
\]

Retain only the targets \(2\le j\le\lfloor N/2\rfloor\), whose coordinates are positive. Since \(T_N^{2-j}\ge e^{-a\beta/2}\) there,

\[
\boxed{
\lim_{L\to\infty}
\frac{\sum_{\mu<\lambda^{(L)}}|B_{\lambda^{(L)}\mu}|W_{N,\mu}}
{|B_{\lambda^{(L)}\lambda^{(L)}}|W_{N,\lambda^{(L)}}}
\ge
\left(1+e^{-a\beta/2}\right)^{\lfloor N/2\rfloor-1}-1.
}
\tag{30}
\]

This exceeds one exponentially with rank, independently of \(C\), \(A_N\), and the dimension exponent. Thus (24) fails for the candidate normalization (23). Replacing \(T_N^{H}\) by \(T_N^{H}e^{\epsilon_N H}\), with \(\epsilon_N\to0\), does not fix the failure: already any fixed number of positive-coordinate targets in (29) has factors tending to two. An absolute comparison that suppresses these targets needs an extra root-height base bounded away from one, which reintroduces a growing annulus.

This is a sharp obstruction to this one-step absolute-row method, not a counterexample to a signed analytic-functional bound of size \(e^{C(\beta,a)N^2}\) on a sufficiently large fixed annulus. It applies at a valid physical phase and therefore also blocks any all-phase argument based on that majorant; no special relation between the phases of \(t\), \(u\), or \(p\) has been imposed. A successful near-unit estimate must preserve cancellations between recurrence terms, combine rows before taking absolute values, or use information specific to the complete physical source. None of those additional steps is proved here.
