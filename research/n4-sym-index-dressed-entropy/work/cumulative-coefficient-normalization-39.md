# Cumulative coefficient normalization

Date: 2026-10-25. Batch 39. Multiplying the exact SU($N$) index by all three scalar denominators preserves its cumulative absolute coefficient entropy, with an explicit $O(N)$ logarithmic loss on every bounded charge downset. The same cumulative entropy is shared by the $U(N)$ and $SU(N)$ indices. A five-cap gap criterion then converts cumulative estimates into the original local coefficient-window statement. This gives a direct signed-coefficient route that does not replace a nonconcave entropy by a canonical Legendre transform. It does not establish the required cumulative asymptotic, and it cannot by itself resolve a scalar plateau.

The [entry](../ENTRY.md), [specified question](../input/81-n4-sym-index-dressed-entropy.md), and current report were consulted before this independent pivot. The charge-conjugation route was closed at the level of a proposed parity transfer in [the companion note](charge-conjugation-fiber-39.md). No charge-conjugation assumption is used below. The new inequalities concern the original signed coefficients after the gauge integral, rather than unsigned cohomology or an isolated saddle.

## Charge order

Use the support cone and physical grading

$$
C=\{a\in\mathbb R^4:a_i\ge0,\ a_i+a_4\ge0\ (i=1,2,3)\},
\qquad h(a)=2(a_1+a_2+a_3)+3a_4.
\tag{1}
$$

Write $a\preceq b$ when $b-a\in C$. The five generators are

$$
v_1=e_1,\quad v_2=e_2,\quad v_3=e_3,
\quad v_4=e_4,\quad v_5=(1,1,1,-1).
\tag{2}
$$

They are the projections of the five nonnegative physical dressing directions. On $C$,

$$
\boxed{h(a)\ge2\|a\|_\infty.}
\tag{3}
$$

If $a_4\ge0$, this follows from $h=2\sum_i a_i+3a_4$. If $a_4=-b<0$, all $a_i\ge b$, so, with $M=\max_i a_i\ge b$, one has $h\ge2M+b\ge2\|a\|_\infty$. Consequently the downset $\{a\in C:a\preceq\alpha\}$ is compact, and its lattice dilation has only $O_\alpha(N^8)$ points.

For any series $F=\sum_{a\in C\cap\mathbb Z^4}f(a)z^a$, define its cumulative norm at rank $N$ by

$$
\mathscr A_N(F;\alpha)
=1+\sum_{\substack{a\in C\cap\mathbb Z^4\\a/N^2\preceq\alpha}}|f(a)|,
\qquad \alpha\in C.
\tag{4}
$$

All coefficients are signed before the absolute value is taken. The downset sum is finite by (3).

## Exact scalar comparison

Set

$$
D_N(x)=\prod_{i=1}^3\prod_{d=2}^{N}(1-x_i^d),
\qquad P_N=D_N\mathcal I_N^{SU}.
\tag{5}
$$

Both series have support in $C$. The coefficient norm of the finite multiplier obeys

$$
\sum_a|[z^a]D_N|\le2^{3(N-1)}.
$$

If $a\preceq N^2\alpha$ and $b\in C$, every nonzero coefficient at $a-b$ in the convolution still belongs to the same downset. Hence the ordinary convolution inequality gives

$$
\mathscr A_N(P_N;\alpha)
\le2^{3(N-1)}\mathscr A_N(\mathcal I_N^{SU};\alpha).
\tag{6}
$$

The inverse multiplier is the product of three scalar partition series. Put $H=N^2h(\alpha)$. Every shift $b$ that can occur inside the downset obeys $h(b)\le H$. Such a shift has scalar degree at most $H/2$. For every $s>0$,

$$
\begin{aligned}
\sum_{h(b)\le H}[z^b]D_N^{-1}
&\le e^{sH/2}\prod_{d\ge1}(1-e^{-sd})^{-3},\\
\log\prod_{d\ge1}(1-e^{-sd})^{-3}
&=3\sum_{m\ge1}\frac1{m(e^{sm}-1)}
\le\frac{\pi^2}{2s}.
\end{aligned}
\tag{7}
$$

For $H>0$, the choice $s=\pi/\sqrt H$ bounds the first line by $e^{\pi\sqrt H}$. At $H=0$ the inverse norm is one. Applying the inverse convolution therefore gives

$$
\boxed{
e^{-(N-1)3\log2}\mathscr A_N(P_N;\alpha)
\le\mathscr A_N(\mathcal I_N^{SU};\alpha)
\le e^{\pi N\sqrt{h(\alpha)}}\mathscr A_N(P_N;\alpha).
}
\tag{8}
$$

The added one is harmless because both multiplier bounds are at least one. Thus the two cumulative logarithmic norms, divided by $N^2$, have the same lower and upper limits, uniformly on bounded subsets of $C$. The result holds through every integer rank and uses no sign condition on either series.

The same proof works if only one or two scalar denominators are removed. For $k$ scalar denominators, the constants become $k(N-1)\log2$ and $\pi N\sqrt{k h(\alpha)/3}$. It also works with any fixed collection of transverse coefficient labels and a scalar prefix $0\le a_1\le L$: the scalar convolution does not mix those labels, and the inverse loss is at most $\pi\sqrt{2L/3}$.

This differs from the cumulative rank transform in [the Hall–Littlewood root formula](hl-root.md#exact-bridge-to-the-polynomial-rank-expansion): (8) compares the original fixed-rank index directly with its scalar-normalized coefficients and retains a charge cutoff.

## Abelian comparison

The original group relation is

$$
\mathcal I_N^{U}=Z_1\mathcal I_N^{SU},
\qquad Z_1=\operatorname{PE}[f].
\tag{9}
$$

Both $Z_1$ and $Z_1^{-1}=\operatorname{PE}[-f]$ have support in $C$. Their absolute coefficient sums below physical grading $H$ are bounded by

$$
\exp\{\tau H+\mathcal A(\tau)\},
\tag{10}
$$

where $\mathcal A$ is the all-bosonic letter majorant on the physical radius $(x_i,p,q)=(e^{-2\tau},e^{-3\tau},e^{-3\tau})$. To see this directly, expand the plethystic exponential and replace every signed coefficient in its exponent by its absolute value. This works with either sign of $f$. Weighting by $e^{-\tau h}$ gives $e^{\mathcal A(\tau)}$, and removing that weight through grading $H$ costs at most $e^{\tau H}$.

The elementary bound proved in [the preceding batch](charge-conjugation-window-bound-38.md#fixed-interior-separation) is

$$
\mathcal A(\tau)\le\frac{2\zeta(3)}{3\tau^2}+\frac{\pi^2}{9\tau}.
$$

Taking $\tau=(H+1)^{-1/3}$ in (10) gives a bound $\exp[O((H+1)^{2/3})]$ for both directions of the convolution. Thus, uniformly on bounded charge downsets,

$$
\boxed{
\left|\log\mathscr A_N(\mathcal I_N^U;\alpha)
-\log\mathscr A_N(\mathcal I_N^{SU};\alpha)\right|
=O_\alpha(N^{4/3}).
}
\tag{11}
$$

This is an exact cumulative entropy equivalence. It is not a claim that multiplying by the abelian factor preserves every local coefficient window.

## Five-cap localization

The cone has a simple finite covering property. If $d\in C$ and $\|d\|_\infty\ge\epsilon$, then

$$
\boxed{d-\frac\epsilon2v_j\in C\quad\text{for at least one }j\in\{1,\ldots,5\}.}
\tag{12}
$$

For $d_4\ge0$, use the decomposition $d=\sum_i d_i e_i+d_4e_4$: one coefficient is at least $\epsilon$. For $d_4=-b<0$, write $d=\sum_i(d_i-b)e_i+bv_5$. If $b\ge\epsilon/2$, use $v_5$; otherwise an electric coordinate of size at least $\epsilon$ gives $d_i-b\ge\epsilon/2$.

It follows that the portion of the downset of $\alpha$ outside the local window of radius $\epsilon$ is contained in five smaller downsets:

$$
\left\{u\in C:u\preceq\alpha,\ \|u-\alpha\|_\infty\ge\epsilon\right\}
\subset\bigcup_{j=1}^5
\left\{u\in C:u\preceq\alpha-\frac\epsilon2v_j\right\}.
\tag{13}
$$

This yields the following sufficient condition for the actual SU($N$) local window. Let $S>0$ and $\alpha\in\operatorname{int}C$. Suppose the normalized cumulative norms satisfy

$$
\liminf_N N^{-2}\log\mathscr A_N(P_N;\alpha)\ge S,
\tag{14}
$$

and, for every sufficiently small fixed $\epsilon>0$, there is $\eta_\epsilon>0$ such that

$$
\limsup_NN^{-2}\log\mathscr A_N
\left(P_N;\alpha-\frac\epsilon2v_j\right)
\le S-\eta_\epsilon
\quad(j=1,\ldots,5).
\tag{15}
$$

Then the original local coefficient-window lower rate at $\alpha$ is at least $S$. Indeed, (8) transfers (14) and (15) to the ordinary index. Subtracting the five exterior masses in (13) from the cumulative lower bound leaves a mass with lower exponent at least $S$ inside the required local window. The finite number of added ones and caps does not affect the argument since $S>0$.

For a matching local upper rate, it suffices in addition that, with $u=(1,1,1,0)$,

$$
\limsup_NN^{-2}\log\mathscr A_N(P_N;\alpha+2\epsilon u)
\le S+o_{\epsilon\downarrow0}(1).
\tag{16}
$$

Every coefficient in the $\epsilon$ window belongs to this enlarged downset: if $\|b-\alpha\|_\infty<\epsilon$, then all three electric coordinates of $\alpha+2\epsilon u-b$ exceed $\epsilon$, and adding its fourth coordinate keeps them nonnegative. Equation (8) and (16) therefore give the desired upper rate. This proves the full lower/upper window conclusion from (14)–(16), with the rank limit first and without a coefficient positivity hypothesis.

The same criterion can use cumulative $U(N)$ coefficients by (11). Neither criterion is a canonical saddle criterion; its input is a finite signed coefficient norm on an explicit order ideal.

## Equal-charge gap and plateau limitation

The fixed gravitational entropy is increasing in the order $\preceq$, by its definition as a supremum over nonnegative dressing. For every $a>0$, the equal-charge point $\alpha_a=(a,a,a,0)$ has a strict gap to every proper point of its downset. More quantitatively, [the sharp fixed-grading bound](entropy-bound.md#fixed-physical-grading) gives

$$
\widehat s_{\rm dress}(b)
\le S_{\rm eq}\bigl(h(b)/6\bigr),
\qquad
\widehat s_{\rm dress}(\alpha_a)=S_{\rm eq}(a),
\tag{17}
$$

where $S_{\rm eq}$ is strictly increasing. If $b\preceq\alpha_a$ and $\|b-\alpha_a\|_\infty\ge\epsilon$, (3) gives

$$
\boxed{
\widehat s_{\rm dress}(b)
\le S_{\rm eq}(a-\epsilon/3)
<S_{\rm eq}(a)
}
\tag{18}
$$

whenever the exterior set is nonempty and $0<\epsilon<3a$. In particular, an exact cumulative comparison for the normalized index near $\alpha_a$ would imply the original local comparison there, including small equal-charge points where the gravitational entropy is nonconcave. The missing input is the cumulative estimate itself, not a canonical exposed-point condition.

At the scalar-dressed benchmark $(5,3,3,0)$, the situation is different. For sufficiently small $\delta>0$, the known geometric plateau gives

$$
\widehat s_{\rm dress}(5-\delta,3,3,0)
=\widehat s_{\rm dress}(5,3,3,0).
$$

The cap in the $v_1$ direction therefore has no strict gap. Even a sharp cumulative theorem would not supply (15) in that direction. A signed transport or another local argument is still needed on the plateau. In general, finite multiplication can cancel an entire flat coefficient tail while preserving cumulative entropy, so dropping the gap is unjustified.

## Route decision

The completed direct original-index result is (8), with the abelian extension (11) and the finite localization certificate (14)–(16). Scalar normalization and the $U(1)$ correction can be handled at zero $N^2$ cost for cumulative coefficient questions. This permits a normalized-polynomial or cumulative-character calculation to target the small equal-charge regime without invoking canonical-pressure identifiability. No such cumulative asymptotic is proved in this note, and no new interior equality or counterexample is claimed. The scalar-dressed benchmark is explicitly outside what the cumulative gap alone can settle.
