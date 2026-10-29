# Complete scalar-charge conditioning and the occupation wall

Date: 2026-10-28. Fifteenth analytic batch, starting at `e8f2f40`. Status: an exact complete occupation-hole current preserves the original local and fixed-strength Gaussian coefficient pressures. At the actual scalar extraction scale, its unweighted microcanonical probability has a nonzero geometric limit, uniformly over every scalar layer in the target convolution. The signed index rate remains unresolved. The new derivation awaits independent review.

The full [entry](../ENTRY.md) and [coordination](../tmp/fifteenth-coordination.md) were read. The deep inward three-charge asymptotic and the whole unit-root zero-pressure theorem in [scalar-convolution-cancellation.md](scalar-convolution-cancellation.md) are unchanged inputs. The Markdown style skill is applied. No numerical scan, independent review, report edit, commit, old-proof rerun, or delegation was performed.

## Result

Put

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
A/n\longrightarrow1,\qquad L/n\longrightarrow b.
\tag{1}
\]

The complete transverse-first convolution is

\[
c_N(A,L,L,0)
=\int_{U(N)}\sum_{j=0}^{3L+1}
Q_{N,L,j}(U)h_{A-j}[W](U)\,dU,
\qquad W=\mathbb C^N\otimes(\mathbb C^N)^*.
\tag{2}
\]

Here \(Q_{N,L}(U;x)=(1-x)P_{N;L,L,0}(U;x)\) is the **entire** physical regular-source coefficient polynomial. Thus the original SU subtraction and scalar SU factor are included. Set \(h_k=0\) for \(k<0\). All physical modes contributing at these charges, every scalar polynomial layer, and their common gauge correlation occur in (2).

Expand the positive scalar kernel by Cauchy's character identity,

\[
h_K[W](U)
=\sum_{\substack{\lambda\vdash K\\\ell(\lambda)\le N}}
|s_\lambda(U)|^2.
\tag{3}
\]

In the associated \(N\)-fermion occupation set
\(\{\lambda_i+N-i:1\le i\le N\}\), the lowest occupied level is
\(G=\lambda_N\). The event \(G\ge\ell\) means that the first \(\ell\) levels are empty. For every integer \(\ell\ge0\), let \(c_N^{\mathrm{hole},\ell}\) be the current obtained by imposing this event in **every** kernel in (2), before summing its scalar layers. Then

\[
\boxed{
c_N^{\mathrm{hole},\ell}(A,B,C,D)
=c_N(A-N\ell,B,C,D).
}
\tag{4}
\]

This is an identity for the complete original coefficient array, not for one positive source term. In generating-function form it is

\[
\boxed{
I_N^{\mathrm{hole},\ell}(x,u,v,p)
=x^{N\ell}I_N(x,u,v,p).
}
\tag{5}
\]

For every integer sequence \(\ell_N=o(N)\), the shift \(N\ell_N=o(N^2)\) therefore preserves both upper and lower original local-window pressures. It also preserves the full original Gaussian pressures at every fixed strength, including all charge tails. These statements are proved below through every integer rank, with the rank limit before the shrinking window. The probability asymptotic (9) remains a fixed-depth statement.

The complete occupied-bottom current is instead

\[
\boxed{
c_N^{\mathrm{occupied}}(A,B,C,D)
=c_N(A,B,C,D)-c_N(A-N,B,C,D),
\qquad
I_N^{\mathrm{occupied}}=(1-x^N)I_N.
}
\tag{6}
\]

No equality of its pressure with the original pressure is asserted. Its two complete terms can cancel.

There is a separate probability calculation at the actual extraction scale. Let

\[
p_N(K)=\#\{\lambda\vdash K:\ell(\lambda)\le N\},
\qquad
d\nu_{N,K}(U)=\frac{h_K[W](U)}{p_N(K)}\,dU.
\tag{7}
\]

For \(a>0\), let \(s(a)>0\) be the unique solution of

\[
a=\mathfrak a(s):=\int_0^1\frac{y}{e^{sy}-1}\,dy.
\tag{8}
\]

Uniformly when \(K/N^2\) ranges over a fixed compact subinterval of \((0,\infty)\), and for every fixed integer \(\ell\ge0\),

\[
\boxed{
\mathbb P_{N,K}(G\ge\ell)
=\frac{p_N(K-N\ell)}{p_N(K)}
=e^{-s(K/N^2)\ell}\bigl(1+O(N^{-1/2})\bigr).
}
\tag{9}
\]

In particular,

\[
\mathbb P_{N,K}(\text{level }0\text{ occupied})
=1-e^{-s(K/N^2)}+O(N^{-1/2}).
\tag{10}
\]

The actual indices in (2) satisfy

\[
\frac{A-j}{n}
\in\left[\frac{581}{1125}+o(1),1+o(1)\right],
\qquad0\le j\le3L+1.
\tag{11}
\]

Thus (9)–(10) hold uniformly across **all** scalar layers in the macroscopic target convolution. Both a bottom hole and bottom occupation have probabilities bounded away from zero. The deep normal regime \(x=1-N^{-12}\) has a different occupation-wall limit and cannot be substituted into this energy-conditioned problem.

The probabilities in (9) are not multiplied into the signed observable in (2). The exact coupling with that observable is (4), not a factorization by a scalar probability.

## Full microcanonical and thermal kernel

Schur orthogonality gives

\[
\int_{U(N)}h_K[W](U)\,dU=p_N(K),
\qquad
Z_N^U(r):=\sum_{K\ge0}p_N(K)r^K
=\prod_{j=1}^N(1-r^j)^{-1}.
\tag{12}
\]

A useful joint probability measure retains the occupation label itself:

\[
d\widehat\nu_{N,K}(U,\lambda)
=\frac{|s_\lambda(U)|^2}{p_N(K)}\,dU,
\qquad \lambda\vdash K,\quad\ell(\lambda)\le N.
\tag{13}
\]

Its gauge marginal is (7), and its partition marginal is uniform. At a positive radius \(r\), the corresponding joint thermal law is

\[
d\mu_{N,r}(U,\lambda)
=\frac{r^{|\lambda|}|s_\lambda(U)|^2}{Z_N^U(r)}\,dU.
\tag{14}
\]

The complete scalar extraction is exactly

\[
\boxed{
c_N(A,L,L,0)
=Z_N^U(r)r^{-A}
\mathbb E_{\mu_{N,r}}
\left[
r^{A-|\lambda|}Q_{N,L,A-|\lambda|}(U)
\mathbf1_{\{0\le A-|\lambda|\le3L+1\}}
\right].
}
\tag{15}
\]

Equation (15) has extracted the fourth charge. Its expectation is one signed observable of the joint gauge/occupation law. It does not replace that observable by the scalar sum \(Q_{N,L}(U;r)\).

For \(r=e^{-s/N}\) with fixed \(s>0\),
\(\log Z_N^U(r)=O_s(N)\) and \(-A\log r=O_s(N)\) on the target window. The normalizer in (15) therefore has zero quadratic pressure. These facts identify the relevant scale; by themselves they do not estimate the signed expectation.

## Exact source-weighted hole shift

For \(K\ge N\ell\), the map

\[
\mu\longmapsto\lambda=\mu+(\ell^N)
\tag{16}
\]

is a bijection between partitions of \(K-N\ell\) with at most \(N\) rows and partitions of \(K\) whose bottom row is at least \(\ell\). On the unitary group,

\[
s_{\mu+(\ell^N)}(U)
=(\det U)^\ell s_\mu(U),
\qquad
|s_{\mu+(\ell^N)}(U)|^2=|s_\mu(U)|^2.
\tag{17}
\]

Consequently the complete restricted kernel satisfies the **pointwise** identity

\[
\boxed{
\sum_{\substack{\lambda\vdash K\\\ell(\lambda)\le N\\\lambda_N\ge\ell}}
|s_\lambda(U)|^2=h_{K-N\ell}[W](U).
}
\tag{18}
\]

It follows for every integrable gauge observable \(F(U)\), with arbitrary sign and arbitrary rank dependence, that

\[
\boxed{
p_N(K)\,
\mathbb E_{\widehat\nu_{N,K}}
\left[F(U)\mathbf1_{\{G\ge\ell\}}\right]
=p_N(K-N\ell)\,
\mathbb E_{\nu_{N,K-N\ell}}F(U).
}
\tag{19}
\]

Take \(F=Q_{N,L,j}\), put \(K=A-j\), and sum over the **entire** finite range of \(j\). The right side is exactly (2) with \(A\) replaced by \(A-N\ell\). This proves (4), without an absolute value or a source-order truncation. The same argument applies at every supported transverse charge, using the established bound \(\deg Q\le B+C+D+\min(B,C)+1\).

Equivalently, in the fixed-rank fermion construction, let \(R_N\) shift every occupied level by one. A normal-ordered conditional source has the form
\(O_N=e^{B_N}e^{A_N}\); its one-particle symbol is Toeplitz. Simultaneously shifting its row and column indices preserves every occupation-diagonal matrix element. Thus

\[
\operatorname{Tr}\left[
x^{\mathcal E_N}\mathbf1_{\{G\ge\ell\}}O_N\right]
=x^{N\ell}\operatorname{Tr}
\left[x^{\mathcal E_N}O_N\right].
\tag{20}
\]

The original physical source, its full Gaussian covariance, and the SU factor can remain attached on both sides. Canonical rank is fixed before that average. Formula (20) is the operator form of the same shift, not a replacement by an unweighted occupation probability.

In the thermal law (14), \(G\) is geometric with
\(\mathbb P(G\ge\ell)=r^{N\ell}\), independently of the remaining shifted diagram and gauge variable. Conditioning the total scalar degree destroys this independence. Formula (19) gives the exact resulting correlation.

## Local coefficient pressure

Write \(e_1=(1,0,0,0)\) and, for definiteness, use the original local \(\ell^2\) window

\[
\mathcal W_{N,\varepsilon}(v;\alpha)^2
=\sum_{|a/n-\alpha|\le\varepsilon}|v_N(a)|^2.
\tag{21}
\]

The maximum-coefficient convention has the same pressure, since the number of lattice points in a fixed four-charge window is subexponential on the quadratic scale. For any integer sequence \(\ell_N=o(N)\), equation (4) gives

\[
\mathcal W_{N,\varepsilon}
(c^{\mathrm{hole},\ell_N};\alpha)
=\mathcal W_{N,\varepsilon}
\left(c;\alpha-\frac{\ell_N}N e_1\right).
\tag{22}
\]

For every fixed \(\varepsilon>0\), eventually \(\ell_N/N<\varepsilon/2\), so

\[
\mathcal W_{N,\varepsilon/2}(c;\alpha)
\le\mathcal W_{N,\varepsilon}
(c^{\mathrm{hole},\ell_N};\alpha)
\le\mathcal W_{N,3\varepsilon/2}(c;\alpha).
\tag{23}
\]

Take the all-integer-rank lower or upper limit, then shrink \(\varepsilon\). This proves equality of both local pressures. The argument works with the ordinary logarithm, with its usual zero convention, and with the added-one logarithm. No assumed continuity of the unknown index entropy is needed.

## Full Gaussian pressure

For the original norm

\[
\|v_N\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|v_N(a)|^2
e^{-2\kappa|a-n\alpha|^2/n},
\qquad\kappa>0,
\tag{24}
\]

the exact identity is

\[
\boxed{
\|c_N^{\mathrm{hole},\ell_N}\|_{\kappa,\alpha}
=\|c_N\|_{\kappa,\alpha-(\ell_N/N)e_1}.
}
\tag{25}
\]

The established complete coefficient estimate on any fixed strict physical torus has the form
\(|c_N(a)|\le\exp(Cn+\Lambda\cdot a)\), with fixed \(C,\Lambda\). It supplies uniform Gaussian tail bounds for centers in a compact set. Choose a fixed sufficiently large \(R\). Outside \(|a/n-\alpha|\le R\), those tails have an arbitrarily negative quadratic upper rate. On the retained region, shifting the center by \(\ell_N/N\) changes the logarithm of the weight by at most

\[
4\kappa R N\ell_N+2\kappa\ell_N^2=o(n).
\tag{26}
\]

This proves that the two normalized added-one logarithms in (25) differ by \(o(1)\). It retains all charge tails; none is removed without the global coefficient estimate. The same conclusion holds for ordinary Gaussian logarithms: the vacuum coefficient \(c_N(0)=1\) gives a fixed exponential lower bound for the norm on every compact center set, so \(R\) can be chosen to make the tail negligible relative to that lower bound.

Therefore, for every fixed \(\kappa>0\), every fixed target, and every integer sequence \(\ell_N=o(N)\), the upper and lower complete Gaussian pressures of \(c^{\mathrm{hole},\ell_N}\) equal those of \(c\). This is an equality of the actual complete coefficient carriers. It does not evaluate their common rate.

## Uniform microcanonical wall probability

Integrating (18) proves the exact first equality in (9). Only a local partition ratio is needed for its asymptotic; no full partition prefactor is used.

Under the thermal partition marginal with \(r=e^{-s/N}\), the energy has the same law as

\[
K_r=\sum_{j=1}^N jY_j,
\qquad
\mathbb P(Y_j=k)=(1-r^j)r^{jk},\quad k\ge0,
\tag{27}
\]

with independent geometric variables. Uniformly for \(s\) in a fixed compact subset of \((0,\infty)\), elementary Riemann sums give

\[
\mathbb E K_r=N^2\mathfrak a(s)+O(N),
\qquad
\operatorname{Var}K_r=N^3\mathfrak v(s)+O(N^2),
\]
\[
\mathfrak v(s)
=\int_0^1\frac{y^2e^{sy}}{(e^{sy}-1)^2}\,dy>0,
\tag{28}
\]

and the sum of third absolute centered moments is \(O(N^4)\). The function \(\mathfrak a\) decreases continuously from infinity to zero, which proves existence and uniqueness in (8).

For a specified \(K\asymp N^2\), choose \(s_N\) so that the mean in (28) is exactly \(K\). Then

\[
s_N=s(K/N^2)+O(N^{-1})
\tag{29}
\]

uniformly on compact positive energy intervals. A local central estimate for (27), uniformly at shifts \(d=O(N)\), is

\[
\mathbb P_{r_N}(K_r=K-d)
=\frac1{\sqrt{2\pi\operatorname{Var}K_r}}
\left(1+O(N^{-1/2})\right),
\qquad r_N=e^{-s_N/N}.
\tag{30}
\]

Here is the needed full-circle justification. The characteristic function is

\[
\Phi_N(\theta)
=\prod_{j=1}^N\frac{1-r_N^j}{1-r_N^je^{ij\theta}}.
\tag{31}
\]

On the scale \(\theta=O(N^{-3/2})\), its logarithm has the centered quadratic term from (28) and cubic error \(O(N^4|\theta|^3)\). Fourier integration gives the relative error \(O(N^{-1/2})\) in (30); the displacement \(d=O(N)\) contributes only \(O(N^{-1})\) to the Gaussian exponent. On \(|\theta|\le c/N\), the modulus is bounded by \(e^{-c_1N^3\theta^2}\). On the remaining circle, use the factors \(N/2\le j\le N\): their radii are bounded away from zero and one, and

\[
\sum_{N/2\le j\le N}\sin^2(j\theta/2)\ge c_2N
\qquad(c/N\le|\theta|\le\pi).
\tag{32}
\]

For bounded \(N\theta\), (32) follows from the positive integral of \(\sin^2(yN\theta/2)\) on \([1/2,1]\); for larger \(N\theta\), it follows from the finite geometric sum of \(e^{ij\theta}\). Thus this entire remainder is \(O(e^{-c_3N})\). This completes (30), including the noncentral scalar phases for this **unweighted partition law**. It makes no such assertion for the signed source insertion.

Finally,

\[
\frac{p_N(K-N\ell)}{p_N(K)}
=r_N^{N\ell}
\frac{\mathbb P_{r_N}(K_r=K-N\ell)}
{\mathbb P_{r_N}(K_r=K)}.
\tag{33}
\]

Equations (29)–(30) prove (9). All constants are uniform over (11). In particular, the complete hole event of any fixed depth has a nonzero limiting probability; no tail of that event was cut off.

## Positive scalar coefficient geometry

The new companion [scalar-coefficient-geometry.md](scalar-coefficient-geometry.md) evaluates the complete positive scalar coefficient at every density \(A_N/N^2\to a>0\). For quantile gauge boxes of a bounded probability density \(\rho\) with \(\rho_1\ne0\), it proves

\[
\frac1{N^2}\log h_{A_N}[W]
\longrightarrow
\Phi_a(\rho)
=\inf_{0<r\le1}\left\{-a\log r+
\sum_{m\ge1}\frac{r^m|\rho_m|^2}{m}\right\}.
\tag{34}
\]

The actual microcanonical box has rate \(\Phi_a-\mathcal E(\rho)\), where \(\mathcal E(\rho)=\sum_m|\rho_m|^2/m\). In particular this cost is zero whenever \(a\ge\mathcal A_c(\rho):=\sum_m|\rho_m|^2\).

Its lower bound completes every integer scalar charge using a tilted finite head and an actual finite-rank high harmonic forced by Fejér positivity. The entire unused scalar-mode complement is controlled by its nonnegative coefficients, and the full Cauchy upper bound matches. This positive-kernel theorem supplies a separate input to the assigned neutral Gram block. It does not assign a sign or an evaluated rate to the insertion \(Q_j\) in (2).

## Consequence for the weighted source and remaining target

The joint identity (19), rather than the probability ratio alone, is what applies to \(Q_{N,L,j}\). Its exact resummation is (4). Even the limiting probability factor varies across the actual layer range through \(s((A-j)/n)\). More decisively, its conditional gauge expectation changes from \(\nu_{N,A-j}\) to \(\nu_{N,A-j-N\ell}\); the macroscopic signed source is not independent of that change.

At the deep normal radius \(1-N^{-12}\), the unconditioned thermal bottom occupation is
\(1-r_N^N\sim N^{-11}\). At the scalar coefficient scale (11), (10) instead gives an order-one occupation probability. Thus a wall expansion justified only by the dilute occupied-bottom limit does not control the actual conditioned observable. Conversely, a nonzero unweighted occupation probability does not prevent cancellation in the signed occupied-bottom difference (6).

The strongest new conclusion is the complete canonical obstruction (4)–(5), together with its pressure equality: every hole current with depth \(\ell_N=o(N)\) carries exactly the same unresolved original coefficient pressure. It cannot be deleted as a smaller complementary family. The entire occupied-bottom current remains the exact difference (6), with all source and gauge correlations retained.

Since \(2L<N^2\) at the target, the inherited transverse-first identity identifies (2) with the complete scalar determinant-pole packet before scalar extraction. Thus no repeated scalar pole, nonunit root, polynomial contribution, or auxiliary outer term is missing from this coefficient statement. This canonical occupation selection is not a physical scalar-phase mask, and no intersection with the old transverse-masked phase complement is asserted.

No signed rate for (2), (6), or their pressure-equivalent fixed-depth hole current is evaluated here. A new estimate must control the energy-conditioned source in that complete difference or an equivalent complete correlation. The thermal normalizer, the unweighted wall law, and the previously evaluated three-charge scalar sum do not supply that estimate.
