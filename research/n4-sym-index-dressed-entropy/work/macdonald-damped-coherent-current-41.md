# Damped coherent representation of the complete filtered current

Date: 2026-10-25. Batch 41, starting from baseline `05dc3aa`. The unchanged original binomial filter has an exact pairing with a Gaussian-damped coherent current. At damping strength \(\alpha_N^2=2K_N/N^2\), the filter vector has bounded Gaussian Hilbert norm, with an exponentially small norm for the central filter. Its complementary diffuse vector has norm tending to one. The current retains the actual normal-ordered moments, including cross paths and contact residues.

A finite Laguerre projection makes this reduction unconditional at the level of meromorphic germs: only the first \(K_N\) complete moments are needed, and every one has the universal scalar pole ceiling. No analytic resummation of infinitely many continued moments is required. The exact complement identity permits a positive quadratic pressure for this current norm, provided it is smaller than the central-symbol decay rate and the unfiltered source is controlled in the same norm. An adequate completed-current estimate remains open. The reduction removes the separate \(K_N\log N\) filter-multiplier loss; it does not establish the physical entropy proposition.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [original filter convention](macdonald-filter-normal-order-obstruction-37.md), [complete moment recursion](macdonald-marked-residue-recursion-40.md), and the companion [Gaussian symbol calculation](macdonald-binomial-gaussian-symbol-41.md). The deductions below are analytic and await independent review; no numerical experiment is used.

## Exact radial insertion

Write

\[
P=p_1(Z),\qquad Q=p_1(Z^{-1}),\qquad X=PQ,
\qquad d\mu(w)=\pi^{-1}e^{-|w|^2}\,d^2w.
\tag{1}
\]

The letters \(P,Q\) here are gauge traces, not the filter statistic \(Q_N=1-X/N^2\). For \(\alpha>0\), angular averaging of the coherent insertion gives the entire radial function

\[
\begin{aligned}
\mathscr E_\alpha(r;X)
&=\frac1{2\pi}\int_0^{2\pi}
\exp\!\left[\alpha\sqrt r(e^{i\theta}P+e^{-i\theta}Q)-\alpha^2X\right]d\theta\\
&=e^{-\alpha^2X}\sum_{j\ge0}\frac{(\alpha^2rX)^j}{(j!)^2}.
\end{aligned}
\tag{2}
\]

The power-series expression avoids choosing a square root of \(X\). The subtraction \(-\alpha^2X\) stays inside the insertion. It is part of the exact Gaussian representation, not an external scalar estimate.

Let \(L_n(r)\) be the ordinary Laguerre polynomial, normalized by

\[
L_n(r)=\sum_{j=0}^n\binom nj\frac{(-r)^j}{j!},
\qquad
\int_0^\infty e^{-r}L_n(r)L_k(r)\,dr=\delta_{nk}.
\tag{3}
\]

The elementary Gaussian contraction gives

\[
\int_{\mathbb C}L_n(|w|^2)e^{\alpha(wP+\bar wQ)}\,d\mu(w)
=\frac{(-\alpha^2X)^n}{n!}e^{\alpha^2X}.
\tag{4}
\]

Equivalently,

\[
\boxed{
\int_0^\infty e^{-r}L_n(r)\mathscr E_\alpha(r;X)\,dr
=\frac{(-\alpha^2X)^n}{n!}.
}
\tag{5}
\]

One proof expands the coherent exponential, performs its angular integral, and uses
\(\int_0^\infty e^{-r}r^jL_n(r)dr=(-1)^n j!\binom jn\).
The sum over \(j\ge n\) is \((-\alpha^2X)^ne^{\alpha^2X}/n!\), which cancels the damping factor in (2). All integrations converge for fixed complex \(P,Q\), since their growth in \(w\) is at most exponential in \(|w|\).

Thus the Laguerre expansion is

\[
\mathscr E_\alpha(r;X)
=\sum_{n\ge0}\frac{(-\alpha^2X)^n}{n!}L_n(r).
\tag{6}
\]

For fixed \(X\), the right side converges in \(L^2(e^{-r}dr)\), as follows directly from its factorial coefficients. Identity (6) is also obtained by substituting (3) and summing first over \(n-j\).

## Original filter vector

Keep the original degree \(K=K_N\), original integer threshold \(J\), and \(L=K-J\ge1\). Then

\[
C_K(Q_N)=\sum_{j=0}^J\binom KjQ_N^j(1-Q_N)^{K-j},
\qquad D_K=1-C_K,
\tag{7}
\]

and, without changing any of those data,

\[
C_K(1-x)=\sum_{n=L}^K(-1)^{n-L}\binom Kn\binom{n-1}{L-1}x^n.
\tag{8}
\]

Put \(\Lambda=\alpha^2N^2\) and define

\[
\gamma_n(\Lambda)
=\frac{(K)_n}{\Lambda^n}\binom{n-1}{L-1},
\qquad
\sigma_C(r)=(-1)^L\sum_{n=L}^K\gamma_n(\Lambda)L_n(r),
\qquad
\sigma_D(r)=1-\sigma_C(r).
\tag{9}
\]

Equations (5) and (8) prove the exact identities

\[
\boxed{
F_N(Q_N)=\int_0^\infty e^{-r}\sigma_F(r)\mathscr E_\alpha(r;X)\,dr,
\qquad F\in\{C,D\}.
}
\tag{10}
\]

The companion note proves the total-variation estimate and its sharp exponential rate. For the Hilbert estimate needed here, orthogonality immediately gives

\[
\|\sigma_C\|_2^2=\sum_{n=L}^K\gamma_n^2,
\qquad
\|\sigma_D\|_2^2=1+\sum_{n=L}^K\gamma_n^2.
\tag{11}
\]

The second equality uses \(L\ge1\), so \(\sigma_C\) is orthogonal to the constant polynomial. At the concrete choice

\[
\boxed{\alpha_N^2=\frac{2K_N}{N^2},\qquad\Lambda=2K,}
\tag{12}
\]

use \((K)_n/K^n\le e^{-n(n-1)/(2K)}\) and
\(\sum_{n=L}^\infty2^{-n}\binom{n-1}{L-1}=1\). Therefore

\[
\boxed{
\|\sigma_C\|_2\le e^{-L(L-1)/(2K)},
\qquad
\|\sigma_D\|_2\le\sqrt{1+e^{-L(L-1)/K}}\le\sqrt2.
}
\tag{13}
\]

For \(K/N^2\to\kappa>0\) and \(L/K\to\ell\in(0,1)\), the first upper bound has logarithm \(-\kappa\ell^2N^2/2+o(N^2)\). This gain belongs to the exact filter vector; no bound on the paired physical current has yet been used.

## Complete moment and finite projection

Let \(\mathcal I_N^U[G]\) denote the complete physical source with the gauge insertion \(G\), initially defined in the original inside chamber. All physical source components, including transverse ones, stay inside this functional. At the antipodal wall write \(m=\lfloor N/2\rfloor\), with the original normal coordinate \(h\). Define

\[
\mathcal V_{N,n}=h^m\mathcal I_N^U[X^n],
\qquad
\boxed{
\mathcal D_{N,\alpha}^{[K]}(r)
=\sum_{n=0}^K\frac{(-\alpha^2)^n}{n!}L_n(r)\mathcal V_{N,n}.
}
\tag{14}
\]

Every coefficient of the physical scalar variables in each \(\mathcal V_{N,n}\) is the complete continued polynomial insertion. The [universal insertion denominator](macdonald-universal-insertion-denominator-34.md) makes it holomorphic in \(h\) after multiplication by \(h^m\). Equation (14) is a finite sum, so it has the same property. In particular, it contains all crossed contributions and lower normal derivatives before any norm is taken.

Initially in the inside chamber, (14) is precisely the Laguerre projection through degree \(K\) of

\[
h^m\mathcal I_N^U[\mathscr E_\alpha(r;X)].
\tag{15}
\]

The complete finite projection is then continued, rather than asserting convergence of the infinitely many continued Laguerre coefficients. The degree-independent pole ceiling for polynomial insertions alone would not justify that latter assertion.

Since \(\sigma_C,\sigma_D\) have degree at most \(K\), orthogonality yields the finite exact reduction

\[
\boxed{
h^m\mathcal I_N^U[F_N]
=\int_0^\infty e^{-r}\sigma_F(r)\mathcal D_{N,\alpha}^{[K]}(r)\,dr,
\qquad F\in\{C,D\}.
}
\tag{16}
\]

The integral in (16) is a finite polynomial integral. Thus (16) holds as an identity of the complete continued germs with no new convergence hypothesis. Every retained physical coefficient and every normal Laurent coefficient may be extracted on both sides. No independent estimate of a Macdonald eigenvalue, occupation multiplier, or contact residue is involved.

At transverse degree zero, the actual thermal formula of batch 40 makes (14) fully explicit:

\[
\mathcal D_{N,\alpha}^{[K]}(r)
=h^mH_N\operatorname{Tr}\left[
u^{\mathsf L}\mathsf R
\sum_{n=0}^K\frac{(-\alpha^2)^n}{n!}L_n(r)
\mathsf A^n\mathsf M^n\right].
\tag{17}
\]

The factor \(\mathsf A^n\mathsf M^n\) is essential. Replacing it by \((\mathsf A\mathsf M)^n\), or interpreting the damping in (2) as \(e^{-\alpha^2\mathsf A\mathsf M}\), loses the cross paths already present at the second moment. Formula (17) resums the actual normal-ordered moments without modifying their residue prescription.

## Sufficient completed-current bound

Let \(\mathcal B_N\) be any coefficient Banach space obtained from the prescribed original scalar window and inherited nome weights. It can also include a supremum on the normal disk \(|h|\le\epsilon_N\). Whenever the current belongs to this space, (16) and Cauchy–Schwarz give

\[
\boxed{
\|h^m\mathcal I_N^U[F_N]\|_{\mathcal B_N}
\le\|\sigma_F\|_2
\left(\int_0^\infty e^{-r}
\|\mathcal D_{N,\alpha}^{[K]}(r)\|_{\mathcal B_N}^2dr\right)^{1/2}.
}
\tag{18}
\]

There is also an exact coefficientwise Hilbert formulation that requires no Banach-valued projection theorem. Write \(v_{n,\mu}(h)\) for a complete scalar coefficient of \(\mathcal V_{N,n}\), and let \(w_\mu\ge0\) be its original coefficient-norm weight. Then

\[
\begin{aligned}
\mathfrak H_N(\alpha,K)
&=\sup_{|h|\le\epsilon_N}
\sum_{\mu\text{ in the original window}}w_\mu
\left(\sum_{n=0}^K\frac{\alpha^{4n}}{(n!)^2}
|v_{n,\mu}(h)|^2\right)^{1/2},\\
\|h^m\mathcal I_N^U[F_N]\|_{\mathcal B_N}
&\le\|\sigma_F\|_2\,\mathfrak H_N(\alpha,K).
\end{aligned}
\tag{19}
\]

Here the coefficient norm in the second line is the corresponding weighted sum and normal supremum. Identity (3) proves the first line is exactly the sum of the scalar Laguerre Hilbert norms of (14). Set \(\mathfrak H_N=\infty\) if the coefficient completion does not exist. This condition sums only actual completed marked coefficients; it does not postulate positivity of their continuation.

Consequently, at (12), a bound

\[
\log(1+\mathfrak H_N(\alpha_N,K_N))=o(N^2)
\tag{20}
\]

would give subquadratic growth for both unchanged filtered currents in that window. The central current would additionally receive the negative quadratic factor in (13). This is a sufficient condition, not a necessary one: taking a Hilbert norm across different marked moments can discard cancellations still available in the single filtered scalar quantity.

For the normal disk \(\epsilon_N=c/(N+1)^2\) and scalar charges of order \(N^2\), extracting every scalar Laurent order costs \(e^{O(N\log N)}\), as in the [completed-source estimate](macdonald-source-operator-regrouping-37.md). Thus the conditional consequence of (20) also covers the complete scalar residue, including its lower normal orders. The original near-face scalar window and all transverse modes must be included in \(\mathfrak H_N\); a bound at transverse degree zero alone would not establish that consequence for the physical neighborhood.

If an analytically resummed complete version of (15) is available with a coefficientwise bound \(A_Ne^{\theta r}\), \(\theta<1/2\), its Gaussian Hilbert norm is at most \(A_N/\sqrt{1-2\theta}\). Scalar orthogonal projection cannot increase that Hilbert norm, so the same coefficientwise criterion follows. Establishing such a bound on the complete damped current, or directly establishing (20) for its finite projection, is the remaining analytic task.

## Complement estimate with positive current pressure

The requirement (20) is stronger than needed when the complete unfiltered source is already controlled. Define, in exactly the same original coefficient window and normal supremum as (19),

\[
\mathfrak U_N=\|h^m\mathcal I_N^U[1]\|_{\mathcal B_N},
\qquad
\epsilon_N=\|\sigma_C\|_2
=\left(\sum_{n=L}^K\gamma_n^2\right)^{1/2}.
\tag{20a}
\]

The pointwise identity \(\sigma_D=1-\sigma_C\), or equivalently the original identity \(D_K=1-C_K\), gives the stronger pair of estimates

\[
\boxed{
\begin{aligned}
\|h^m\mathcal I_N^U[C_K]\|_{\mathcal B_N}
&\le\epsilon_N\mathfrak H_N,\\
\|h^m\mathcal I_N^U[D_K]\|_{\mathcal B_N}
&\le\mathfrak U_N+\epsilon_N\mathfrak H_N.
\end{aligned}
}
\tag{20b}
\]

The constant Laguerre mode in (16) is precisely \(\mathcal V_{N,0}=h^m\mathcal I_N^U[1]\), so the first term in the diffuse bound retains the already-completed unfiltered current. Its size is not estimated through the norm of the other marked modes.

Suppose \(K_N/N^2\to\kappa>0\), \(L/K\to\ell\in(0,1)\), and use (12). If

\[
\log(1+\mathfrak U_N)=o(N^2),
\qquad
\limsup_{N\to\infty}\frac1{N^2}\log\mathfrak H_N
<\frac{\kappa\ell^2}{2},
\tag{20c}
\]

then (13) and (20b) make the central current exponentially small at quadratic rank and the diffuse current subquadratic. Thus \(\mathfrak H_N\) itself need not be subquadratic. More generally, its pressure may be any value strictly below \(\liminf_N[-N^{-2}\log\epsilon_N]\), provided the same unfiltered estimate holds.

The exact sharp symbol rate can replace the coarse threshold in (20c). If \(\Lambda/K\to c>0\), the companion note gives, with \(H(q)=-q\log q-(1-q)\log(1-q)\),

\[
\frac1K\log\epsilon_N\longrightarrow
\max_{\ell\le\rho\le1}\Phi_c(\rho),
\qquad
\Phi_c(\rho)
=-\rho-(1-\rho)\log(1-\rho)-\rho\log c
+\rho H(\ell/\rho).
\tag{20d}
\]

Indeed the positive coefficient sum \(A_K=\sum\gamma_n\) obeys \(A_K/\sqrt{K+1}\le\epsilon_N\le A_K\), so its already-proved exponential rate is unchanged. Whenever this maximum is negative, the sharper sufficient current-pressure threshold is \(-\kappa\max\Phi_c\). In particular \(c=2\) can be used without changing the damping in (12).

All premises in (20c) concern the complete physical source in the same window. A one-flavor unfiltered trace bound cannot be substituted for an unfiltered bound on a window containing macroscopic transverse coefficients. The original normal supremum and the scalar residue extraction remain as stated after (20); their \(e^{O(N\log N)}\) cost does not affect a strict quadratic gap in (20c). The corresponding \(SU(N)\) conclusion requires the complete abelian conversion described below. These estimates improve the sufficient hypothesis; they do not supply either missing physical norm bound.

## Haar benchmark for the sufficient norm

The subquadratic Hilbert requirement (20) can be strictly stronger than the boundedness of both filtered observables, even for a positive compact measure. This can be proved without a large-deviation theorem. It does not by itself rule out the stronger complement criterion (20c). Replace the physical functional by normalized Haar integration on \(U(N)\), and put

\[
M_{N,n}=\int_{U(N)}|\operatorname{Tr}U|^{2n}dU,
\qquad
\mathfrak H_N^{\rm Haar}(\alpha,K)
=\left(\sum_{n=0}^K\alpha^{4n}
\left(\frac{M_{N,n}}{n!}\right)^2\right)^{1/2}.
\tag{21}
\]

The exact identity

\[
\frac{M_{N,n}}{n!}
=\mathbb P\{\operatorname{LIS}(\pi_n)\le N\}
\tag{22}
\]

is [Rains, *Increasing Subsequences and the Classical Groups*, Theorem 1.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r12/pdf), where \(\pi_n\) is uniform in the symmetric group. It follows from Schur orthogonality and the tableau correspondence. In particular \(0\le M_{N,n}/n!\le1\).

For any prescribed set of \(N+1\) positions, the probability that their entries form an increasing subsequence is \(1/(N+1)!\). A union bound consequently gives the elementary estimate

\[
\mathbb P\{\operatorname{LIS}(\pi_n)>N\}
\le\frac{\binom n{N+1}}{(N+1)!}
\le\left(\frac{e^2n}{(N+1)^2}\right)^{N+1}.
\tag{23}
\]

Thus for \(n_N=\lfloor\delta N^2\rfloor\), with any fixed \(0<\delta<e^{-2}\),

\[
\frac{M_{N,n_N}}{n_N!}=1-e^{-\Omega_\delta(N)}.
\tag{24}
\]

Now assume \(K_N/N^2\to\kappa>0\) and \(\alpha_N^2\to A>1\). Taking the single term \(n_N\) in (21), for \(0<\delta<\min(\kappa,e^{-2})\), proves

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\mathfrak H_N^{\rm Haar}(\alpha_N,K_N)
\ge\delta\log A>0.
}
\tag{25}
\]

Conversely, for a fixed \(\alpha^2=A\le1\), (22) gives

\[
\mathfrak H_N^{\rm Haar}(\alpha,K)
\le
\begin{cases}
(1-A^2)^{-1/2},&A<1,\\
\sqrt{K+1},&A=1.
\end{cases}
\tag{26}
\]

The actual Haar filtered observables remain between zero and one, because \(0\le |\operatorname{Tr}U|^2/N^2\le1\) and the two original binomial filters take values in \([0,1]\) there. In particular, at the convenient variance (12), the Hilbert norm has positive quadratic pressure whenever \(\kappa>1/2\), although both actual filtered observables are bounded. The sufficient condition must therefore not be promoted to a necessary one. Its success for the continued physical current would require additional structure, and a direct pairing estimate may retain cancellations that (19) loses.

## Original group and limitation

The radial insertion (2) is common-rotation invariant. Therefore the complete physical abelian factor may be divided out exactly once, initially in the original chamber, to obtain the corresponding \(SU(N)\) identities. Equivalently, define the \(SU(N)\) versions of \(\mathcal V_{N,n}\) directly with the same insertion \(X^n\). The physical source uses \(X_j-1\), while the prescribed filter remains \(1-X/N^2\); these two conventions are not interchanged. Angular averaging before the comparison avoids introducing unmatched central-charge coherent terms into the group conversion.

The bounded filter vector is an unconditional nonperturbative reduction for \(K_N\asymp N^2\). It does not prove the missing bound for the completed damped current. In particular, the damping has order one at (12) and stays coupled to the current; bounding it or its coherent exponential separately on an exterior contour can create a new quadratic-rank loss. The reduction must therefore be used together with cancellations of the actual continued current, precisely as in the original marked-moment problem.
