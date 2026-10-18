# Scalar chain continuation

Date: 2026-10-18. An exact finite formula expresses the continued interior scalar functional as the actual exterior torus integral plus open scalar strings. A weighted Cauchy determinant couples the string centers. The formula retains the analytic cycle remainders and is applied before any physical cover, so it avoids the restricted-cell continuation issue identified in [scalar-cycle-exterior.md](scalar-cycle-exterior.md). This note proves the identity, its normalization, its singleton-core interface, and a uniform radial estimate for the physical regular source. The final sharp exterior pressure estimate is a separate application of these statements. These new deductions await independent review.

## Functional and domain

For a symmetric analytic test function $F$, set

$$
J_N^{\rm in}(t;F)
=\frac1{N!}\oint_{\mathbb T^N}
\det\left[\frac1{1-tu_i/u_j}\right]F(u)
\prod_{i=1}^N\frac{du_i}{2\pi i u_i},
\qquad |t|<1.
\tag{1}
$$

Write $J_N^{\rm ac}$ for its meromorphic continuation from this domain. Write $J_N^{\rm out}$ for the same real-torus integral evaluated directly at $|t|>1$; these are different functionals. In the index convention of [scalar-cycle.md](scalar-cycle.md),

$$
I_N^U=t^{-b_N}J_N^{\rm ac}(t;e^{R_N}),
\qquad b_N=N(N-1)/2,
$$

$$
R_N(t,u)=\sum_{m\ge1}a_m(t)p_m(u)p_{-m}(u),
\qquad a_m(t)=\frac{(1-t^m)h_m(t)}m.
\tag{2}
$$

Fix a product gauge annulus on which $F$ is holomorphic. The following exterior formula holds whenever that annulus contains all strings $v,tv,\ldots,t^{N-1}v$, with $|v|=1$, together with a fixed open margin. In particular, a fixed annulus suffices for $|t|=e^{c/N}$ with sufficiently small fixed $c>0$. For the physical source, the transverse analytic chamber gives such an annulus uniformly in $N$. The scalar dependence of $F$ is retained throughout.

## Global string identity

For positive integers $\ell_1,\ldots,\ell_k$ with sum $N$, define

$$
\mathcal O_{\boldsymbol\ell}(t,v)
=\bigcup_{a=1}^k\{v_a,tv_a,\ldots,t^{\ell_a-1}v_a\},
\qquad
K^{\boldsymbol\ell}_{ab}(t,v)
=\frac1{1-t^{\ell_a}v_a/v_b}.
\tag{3}
$$

Then

$$
\boxed{
J_N^{\rm ac}(t;F)
=\sum_{k=1}^N\frac{(-1)^{N-k}}{k!}
\sum_{\substack{\ell_1+\cdots+\ell_k=N\\\ell_a\ge1}}
\oint_{\mathbb T^k}
\det K^{\boldsymbol\ell}(t,v)
F\bigl(\mathcal O_{\boldsymbol\ell}(t,v)\bigr)
\prod_{a=1}^k\frac{dv_a}{2\pi i v_a}.
}
\tag{4}
$$

Every integral on the right is an actual common-circle integral at the exterior value of $t$. Its scalar denominators are nonzero because $|t^{\ell_a}v_a/v_b|>1$. The term $k=N$, with every $\ell_a=1$, is exactly $J_N^{\rm out}$. Every other term is an open-string residue term. No closed scalar cycle is contracted completely.

Equivalently, sum over partitions $\lambda\vdash N$, with multiplicities $m_\ell$ and $k=\ell(\lambda)$, replacing the ordered-composition coefficient $1/k!$ by

$$
\frac1{\prod_{\ell\ge1}m_\ell!}.
\tag{5}
$$

This is a finite identity for the full analytic test function. It does not discard its analytic cycle remainder, pass to a maximal root residue, or continue an infinite giant expansion term by term.

There is also an exact physical-pair form of its weighted determinant. Put $S_t(x)=(1-x)(1-x^{-1})/[(1-tx)(1-t/x)]$. For two strings of lengths $A,B$ and center ratio $x$,

$$
\prod_{i=0}^{A-1}\prod_{j=0}^{B-1}S_t(t^{i-j}x)
=t^{-AB}\frac{(1-x)(1-t^{A-B}x)}{(1-t^Ax)(1-t^{-B}x)}.
$$

This follows by telescoping $S_t(t^dx)=t^{-1}(1-t^dx)^2/[(1-t^{d+1}x)(1-t^{d-1}x)]$. The Cauchy product formula then gives

$$
t^{-b_N}\det K^{\boldsymbol\ell}
=\left[\prod_{a=1}^k\frac{t^{-b_{\ell_a}}}{1-t^{\ell_a}}\right]
\prod_{a<b}\prod_{i=0}^{\ell_a-1}\prod_{j=0}^{\ell_b-1}
S_t(t^{i-j}v_a/v_b).
$$

Thus every cross-string physical scalar pair is retained exactly. Apparent intermediate poles in the expanded product are canceled before it is evaluated or estimated; the weighted determinant is regular on the exterior center torus. The within-string source remains in $F$, with the explicit scalar residue factor displayed above.

## Edge contraction proof

Expand the determinant in (1) into permutation cycles. Consider one directed cycle $1\to2\to\cdots\to\ell\to1$ and a Laurent monomial $u^n$. An unbalanced vector, with $\sum_i n_i\ne0$, integrates to zero both before and after the contractions below. For a balanced vector put

$$
s_i=\sum_{j=1}^i n_j,
\qquad E=-\sum_{i=1}^{\ell}s_i.
$$

The interior geometric indices have the form $k_i=C-s_i\ge0$. Therefore its continued cycle functional is

$$
\mathcal C_{\ell,t}^{\rm ac}(u^n)
=\frac{t^{E+\ell\max_i s_i}}{1-t^\ell}.
\tag{6}
$$

Choose a nonempty set $S$ of retained edges and contract every edge outside $S$ by $u_{i+1}=tu_i$. The contracted edges form directed paths. In the remaining exterior integral, each retained denominator is expanded in negative powers. The original edge-flow variables then satisfy $k_i\le-1$ for $i\in S$, so $C\le\min_{i\in S}s_i-1$. Each retained denominator contributes a minus sign. The contracted exterior cycle evaluates to

$$
(-1)^{|S|}\sum_{C\le\min_Ss-1}t^{E+\ell C}
=\frac{(-1)^{|S|+1}t^{E+\ell\min_Ss}}{1-t^\ell}.
\tag{7}
$$

The elementary finite identity

$$
\sum_{\varnothing\ne S\subseteq\{1,\ldots,\ell\}}
(-1)^{|S|+1}x^{\min_{i\in S}s_i}
=x^{\max_i s_i}
\tag{8}
$$

now proves that the original cycle equals the sum of all proper-edge contractions, each with coefficient one. To prove (8), sort the $s_i$, breaking ties by labels. For a fixed smallest selected label, the coefficient is $(1-1)^{\ell-j}$; only the last ordered label survives. This is also a direct proof that the analytic $\mathcal B$ terms in scalar-cycle.md have been retained.

Apply this identity to every permutation cycle. The contracted edges form unordered directed paths of lengths $\ell_a$. A retained edge from the end of path $a$ to the start of path $b$ has denominator $1-t^{\ell_a}v_a/v_b$, producing (3). The retained edges define a permutation $\pi$ of the $k$ paths. The original permutation sign is

$$
(-1)^{N-\#\operatorname{cycle}(\pi)}
=(-1)^{N-k}\operatorname{sgn}(\pi).
$$

Summing $\pi$ gives the determinant in (4). For fixed ordered path lengths there are $N!$ assignments of labels to their ordered slots; symmetry of $F$ makes their integrals equal. This cancels the original $1/N!$, and unordered paths contribute $1/k!$. The equivalent partition coefficient is (5).

This proves (4) for Laurent polynomials. Absolutely convergent Laurent approximation on the stated annulus proves it for analytic $F$. It also identifies the continuation with the original interior branch. The formula is consistent with the general nested-contour string expansion in [Corwin, Theorem 7.7](https://www.math.columbia.edu/~corwin/MSRIJuly2014.pdf), but the edge argument above fixes all factors directly in the present convention.

For $N=2$, the identity is particularly transparent:

$$
J_2^{\rm ac}(t;F)-J_2^{\rm out}(t;F)
=-\oint_{\mathbb T}\frac{F(v,tv)}{1-t^2}\frac{dv}{2\pi i v}.
\tag{9}
$$

For the degree-one source $(1-t)z\,p_1p_{-1}$, this gives

$$
[z]I_2^{U,\rm ac}=\frac1{1-t},
\qquad
[z]I_2^{U,\rm out}=\frac1{t^2(1-t)},
\qquad
[z](I_2^{U,\rm ac}-I_2^{U,\rm out})=-\frac{1+t}{t^2}.
\tag{10}
$$

The difference is an analytic Laurent expression. It is part of the global crossing even though it is not an isolated closed-cycle root residue.

## Singleton core and normalization

For one partition term let

$$
r=m_1,\qquad j=\sum_{\ell\ge2}m_\ell,
\qquad D=N-k=\sum_{\ell\ge2}(\ell-1)m_\ell,
\qquad L=\sum_{\ell\ge2}\ell m_\ell=D+j\le2D.
\tag{11}
$$

There are $r$ singleton variables, $j\le D$ nontrivial string centers, and $L$ nontrivial string members. The exact measure factor is

$$
\frac1{r!\prod_{\ell\ge2}m_\ell!}
\prod_{a=1}^{r+j}\frac{dv_a}{2\pi i v_a}.
\tag{12}
$$

In particular, the singleton variables retain their usual Weyl factor $1/r!$. No factor $1/\ell$ or an additional factorial is assigned to an individual string.

Apply a physical cover to the singleton variables after (4), treating every nontrivial string member as external to the chosen singleton core. Suppose $h_s$ singleton variables are external and the singleton core has size $n=r-h_s$. The weighted matrix has a block decomposition whose principal core block is exactly

$$
A_{ab}=\frac1{1-tu_a/u_b},\qquad 1\le a,b\le n.
\tag{13}
$$

Its other rows and columns are indexed by $h_s+j$ centers. The general matrix border expansion in [scalar-border.md](scalar-border.md), equation (3), therefore applies with border count $h_c=h_s+j$. The principal-intersection formula there applies unchanged to the nonprincipal minors of $A$, since every marked row and column still has exponent one. It retains an ordinary principal scalar determinant of rank

$$
m\ge n-2h_c\ge N-2D-3h_s-2j\ge N-4D-3h_s.
\tag{14}
$$

The preceding inequalities are deliberately conservative; the exact identity is $n=N-L-h_s$. The additional marked singleton coordinates remain on their actual core arc, so their Cauchy numerator has the same fixed analytic domain as in scalar-border.md.

On $|t|=e^{c/N}$, every entry in the weighted border obeys

$$
|K^{\boldsymbol\ell}_{ab}|
\le\frac1{e^{c\ell_a/N}-1}
\le\frac N{c\ell_a}\le\frac Nc.
\tag{15}
$$

Consequently a border of order at most $2h_c$ costs at most $\exp[C_c h_c\log(N+1)]$, including its label sums. Its nontrivial string multiplicities do not produce an extensive label factor: at fixed deficit $D$, the allowed multiplicity vectors $(m_\ell)_{\ell\ge2}$ form a subset of the partitions of $D$, and each factor $1/\prod_{\ell\ge2}m_\ell!$ is at most one. The weaker count $e^{O(D\log(D+1))}$ is already sufficient for a later $e^{-cND}$ coercive estimate.

Restoring the index from $J_N$ retains the factor $t^{-b_N}$. Converting a principal core back to its rank-$m$ index convention retains $t^{b_m}$ and the exact additional scalar power from the principal-intersection formula. These powers have logarithmic modulus $O_c(D+h_s)$ because $\log|t|=c/N$ and $N-m=O(D+h_s)$. Scalar normalization contributes $|(t;t)_N|\le(1+e^c)^N$.

The usual singleton-core coarea is unchanged. For real singleton coordinates $x_i=c_0+\xi_i$, $\sum_i\xi_i=0$, one has $d^nx=\sqrt n\,dc_0\,d_{H_n}\xi$. Marking $n-m$ fixed singleton labels gives exactly

$$
\frac1{n!}\int_{H_n(T)\cap\mathcal S^n}G
=\sqrt{\frac nm}\frac{m!}{n!}
\int_{\mathcal S^{n-m}}
\left[\frac1{m!}\int_{H_m(T-\sum X)\cap\mathcal S^m}G(Y,X)\right]dX.
\tag{16}
$$

No coarea is performed in the dependent coordinates inside a string. If $F$ is invariant under common scaling, the common circle of all centers factors out exactly. For the physical index the abelian factor is $I_1^U=(1-t)^{-1}\exp(\sum_m a_m)$, so the scalar-normalized $SU(N)$ numerator equals the $U(N)$ numerator multiplied by $\exp(-\sum_m a_m)$. This analytic scalar factor has bounded logarithm on the fixed transverse chamber; one need not impose a new weighted trace constraint on the string centers.

## Forced angular separation

Let $t=ze^{c/N}$ with $|z|=1$, and suppose $\arg z$ remains in a fixed neighborhood of a nonzero scalar phase. Choose a core arc whose diameter is smaller than the minimum circular distance between adjacent string angles. Adjacent members $v_a z^s$ and $v_a z^{s+1}$ then cannot both lie in that arc. A string of length $\ell\ge2$ has at least $\lfloor\ell/2\rfloor\ge(\ell-1)/2$ members outside it.

Thus the full real string configuration has at least $D/2$ forced external members. More quantitatively, for any core center $c_0$, the triangle inequality gives a positive uniform lower bound for the sum of the squared distances of each adjacent pair from $c_0$. Summing those pair bounds, each node used at most twice, yields

$$
\sum_{\text{nontrivial string members }e}
d_{\mathbb T}(\arg(v_e)-c_0)^2
\ge c_\zeta D.
\tag{17}
$$

This is the geometric reason that nontrivial strings can be charged against the existing mixed-action coercivity. It does not require each chosen first member $v_a$ to be outside the core arc.

## Uniform radial change of the regular source

There is a stronger estimate than summing absolute coordinate shifts. Compare the complex strings $\mathcal O_{\boldsymbol\ell}(t,v)$ with the real strings $\mathcal O_{\boldsymbol\ell}(z,v)$, where $t=ze^{c/N}$ and every $|v_a|=1$. Assume, uniformly in this scalar neighborhood,

$$
|h_m(t)|\le C_\beta e^{-\eta m},
\qquad
|h_m(t)-h_m(z)|\le C_\beta\frac{cm}{N}e^{-\eta m},
\tag{18}
$$

after reducing $\eta>0$ if necessary. These bounds follow from the explicit rational expression for $h_m$ and the fixed transverse margins. Take $c$ smaller than a fixed fraction of $\eta$.

For one mode put $\tau=t^m$, $\tau_0=z^m$, and let $P_\pm(t)$ be the positive and negative power sums of all string members at that mode. Define

$$
Y_+(t)=(1-\tau)P_+(t)
=\sum_a v_a^m(1-\tau^{\ell_a}),
$$

$$
Y_-(t)=(1-\tau^{-1})P_-(t)
=\sum_a v_a^{-m}(1-\tau^{-\ell_a}).
\tag{19}
$$

Since $\sum_a\ell_a=N$, radial differences satisfy

$$
|\Delta Y_\pm|\le cm e^{cm},
\qquad
|\Delta(1-\tau^{-1})|\le\frac{cm}{N},
\qquad
|P_\pm(z)|\le N,\quad |P_-(t)|\le N.
\tag{20}
$$

There is no small divisor in the needed ratio:

$$
\frac{|1-z^m|}{|1-t^{-m}|}
\le e^{cm/(2N)}.
\tag{21}
$$

Indeed, writing $r=e^{-cm/N}$ gives $|1-rz^{-m}|^2=(1-r)^2+r|1-z^m|^2$. Now expand

$$
\Delta\bigl[(1-t^m)P_+(t)P_-(t)\bigr]
=\Delta Y_+\,P_-(t)+Y_+(z)\,\Delta P_-,
$$

$$
\Delta P_-
=\frac{\Delta Y_--\Delta(1-t^{-m})P_-(z)}{1-t^{-m}}.
\tag{22}
$$

Equations (20)–(21) bound (22) by $CcmNe^{2cm}$. Combining with (18) and summing the regular exponent proves

$$
\boxed{
\left|R_N\bigl(t;\mathcal O_{\boldsymbol\ell}(t,v)\bigr)
-R_N\bigl(z;\mathcal O_{\boldsymbol\ell}(z,v)\bigr)\right|
\le C_\beta cN.
}
\tag{23}
$$

The constant is uniform in the scalar phase and every string composition. No resonance condition is required. This bound is directly useful for diffuse and exterior-phase estimates on the actual center tori.

For a signed compact-core estimate, a pointwise multiplier bound cannot be pulled through a cancellation-sensitive integral. The exact decomposition retains the needed source structure. Keep $n$ singleton core variables $U$ and let the other $L=N-n$ members form exterior strings $E_t$. Then

$$
\begin{aligned}
R_N(t;U,E_t)-R_N(z;U,E_z)
={}&\sum_m\delta a_m\,p_m(U)p_{-m}(U)\\
&+\sum_m\left[
p_m(U)\delta(a_mW_{-m})
+p_{-m}(U)\delta(a_mW_m)\right]\\
&+R_L(t,E_t)-R_L(z,E_z).
\end{aligned}
\tag{24}
$$

On a fixed smaller weighted annulus, the respective coefficient norms and scalar bound are

$$
\|\delta a\|\le C_\beta c/N,
\qquad
\|\delta(aW_\pm)\|\le C_\beta cL/N,
\qquad
|R_L(t,E_t)-R_L(z,E_z)|\le C_\beta cL^2/N.
\tag{25}
$$

The first estimate follows from (18). For the second, restrict (19) to the $L$ external members and use $\Delta Y_\pm=O(cmL/N)$; for the negative mode also use $(1-t^m)W_-=-t^mY_-$. The proof of (23) with $N$ members replaced by $L$ and radial scale still $c/N$ gives the last estimate. Thus the change consists of a double-trace source of size $O_\beta(N^{-1})$, analytic one-body fields, and a scalar of size $O_\beta(N)$ on the stated annulus.

Keeping the chemical scalar variable fixed at $t$ removes the double-trace term altogether:

$$
\begin{aligned}
R_N(t;U,E_t)-R_N(t;U,E_z)
={}&\sum_m a_m(t)\left[
p_m(U)(W_{-m}(t)-W_{-m}(z))
+p_{-m}(U)(W_m(t)-W_m(z))\right]\\
&+R_L(t,E_t)-R_L(t,E_z).
\end{aligned}
$$

Its one-body coefficient norm is at most $C_\beta cL/N$ and its scalar is at most $C_\beta cL^2/N$, by subtracting the parameter-only terms already bounded in (25). These estimates do not automatically hold on a larger modular saddle box: higher light-pole layers can lie outside the physical Fourier annulus. Applying a compact source theorem requires its full analytic domain, or the established finite Geronimus clearing with the complex shifted external masses. No pointwise bound is used to compare two signed integrals.

The global identity (4), the surviving ordinary core (13), and the source structure (24) remove the earlier contour-identification obstruction. To obtain the sharp exterior pressure bound, one must still apply the cleared light-weight and compact source estimates, retain the original mixed action, and sum the border and string deficits using (17). Those physical estimates are not consequences of a scalar residue identity alone.

## Fixed-deficit exterior annulus

There is a larger, rank-independent holomorphy domain for each bounded-deficit summand. Fix the transverse variables in a compact subchamber

$$
|z|,|w|,|p|,|zw/p|\le\rho<1,
\qquad p\ne0,
\qquad q=tzw/p,
$$

and fix an integer $H\ge0$. For a partition with $D\le H$, every string has length at most $H+1$. The corresponding physical summand of (4), including $t^{-b_N}$ and the partition coefficient (5), is holomorphic throughout

$$
\boxed{1<|t|<\rho^{-1/(H+2)}.}
\tag{26}
$$

This is a sufficient common annulus, not a claim about the maximal domain. Its width depends on $H$ and the transverse compact subchamber, but not on $N$.

To prove the claim, choose $1<R<\rho^{-1/(H+2)}$. From

$$
h_m(t)=1-\frac{(1-z^m)(1-w^m)}{(1-p^m)(1-(tzw/p)^m)}
$$

one has, uniformly for $1\le|t|\le R$,

$$
|h_m(t)|\le C_{\rho,R}(\rho R)^m,
\qquad
|a_m(t)|\le \frac{2C_{\rho,R}}m(\rho R^2)^m.
\tag{27}
$$

For the string configuration with unit-modulus centers, each member has modulus between $1$ and $R^H$. Consequently

$$
|p_m(\mathcal O_{\boldsymbol\ell})p_{-m}(\mathcal O_{\boldsymbol\ell})|
\le N^2R^{Hm},
$$

and

$$
|R_N(t;\mathcal O_{\boldsymbol\ell})|
\le 2C_{\rho,R}N^2
\sum_{m\ge1}\frac{(\rho R^{H+2})^m}{m}.
\tag{28}
$$

The source series therefore converges normally on compact subsets of (26), uniformly in the center variables. Each weighted Cauchy denominator is nonzero there: for $|v_a|=|v_b|=1$, $|t^{\ell_a}v_a/v_b|=|t|^{\ell_a}>1$. On a compact subannulus they are uniformly separated from zero. The finite determinant and its integral are holomorphic by local dominated convergence, and $t^{-b_N}$ adds no singularity on this annulus. The same assertion holds after multiplication by the finite scalar normalizing product and by the analytic $SU(N)$ center correction $\exp[-\sum_m a_m(t)]$.

In particular, a scalar coefficient contour for an individual term with $D\le H$ can be moved from $|t|=e^{c/N}$ to any fixed $|t|=e^\tau$ satisfying $0<\tau<-\log\rho/(H+2)$, provided the other factors in that coefficient integral are holomorphic on the intervening annulus. Only the original global identity needs all string lengths up to $N$ to fit its initial gauge annulus. After that identity is established near $|t|=1$, a finite collection of bounded-deficit terms can be continued separately by (26). This continuation statement supplies no pressure estimate by itself; the signed singleton-core estimate must still be applied at the chosen fixed exterior radius.

The exponent $H+2$ cannot be improved uniformly for individual physical string terms under only the displayed transverse assumptions. For an explicit example, specialize $z=p\ne0$, $w=a=zw/p$, and $a=\rho>0$. Then

$$
h_m(t)=\frac{a^m(1-t^m)}{1-(ta)^m}.
$$

Take $N=\ell=H+1$ and the one-string partition. Since its power-sum product is $t^{(1-\ell)m}(1-t^{\ell m})^2/(1-t^m)^2$, its complete regular factor is

$$
\begin{aligned}
e^{R_\ell(t;v,tv,\ldots,t^{\ell-1}v)}
&=\exp\sum_{m\ge1}
\frac{a^mt^{(1-\ell)m}(1-t^{\ell m})^2}
{m(1-(ta)^m)}\\
&=\frac{(ta;ta)_\infty^2}
{(t^{1-\ell}a;ta)_\infty(t^{\ell+1}a;ta)_\infty},
\end{aligned}
\tag{29}
$$

where $(x;q)_\infty=\prod_{n\ge0}(1-xq^n)$. At the positive point $t=a^{-1/(\ell+1)}$, the last denominator has a simple zero, while $|ta|<1$, the numerator, and the first denominator are nonzero. The scalar factor $t^{-b_\ell}/(1-t^\ell)$ is also finite and nonzero. This individual physical $U(\ell)$ term therefore has a genuine pole at the boundary in (26). Any enlargement valid beyond that boundary would require additional information, such as cancellations between partition terms.
