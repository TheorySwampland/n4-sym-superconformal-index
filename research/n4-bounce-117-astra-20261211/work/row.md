# Thermal coefficients and spectral rows of the same heavy states

## Summary

The thermal OPE of [#117](../input/problem.md) and the [positive long-superprimary measure](superprimary.md) admit descriptions on the **same** heavy states. For any one exact exchanged dimension the thermal coefficient is an ordinary Gibbs average of diagonal primary matrix elements. For the physical spectrum a row means the sum over the **second** state with the first fixed. We prove three assertions of different strengths.

* No clustering is needed for the one-point identity and a second-moment upper bound. At a fixed physical exponential tilt below $1/2$, even the omitted positive weight in a typical row tends to zero in mean.
* If the flat separated products cluster along one spatial line, individual rows of almost all the selected heavy states converge weakly to the local thermal spectral measure. Their diagonal matrix elements give the thermal OPE coefficients if the corresponding fields cluster. The probability is canonical on superprimaries in a rotation eigenbasis. This is a weak form of eigenstate thermalization derived from fixed-theory local hypotheses. There is no hypothesis of eigenstate thermalization and no assertion about every basis or every state.
* Under these hypotheses one can use exponentially many individual superprimaries, with count attaining the leading thermodynamic entropy, to evaluate the finite real-frequency test for the continued point. The frequency cutoff and any desired accuracy can be fixed **before** selecting the heavy states, separately at each rank. No complex continuation is performed on any row before the flat limit.

The spatial-averaging idea has precedents in the weak ETH literature, for example [Mori][Mori] for lattice systems. A direct trace variance estimate on the Gibbs space would lose the inverse probability of the superprimary projection, of order $s^{-4}$. Here the [level comparison](primary.md) avoids that loss. For context see also [Lashkari–Dymarsky–Liu][LDL] on CFT subsystem ETH. The argument below is independent of an entropy-density estimate for the **rate** of matrix element variation.

## A one-point transfer

Use the sector $W_s$ of [superprimary (1)](superprimary.md) with a fixed small width, $s=\beta/R$, $\beta=1$. Write $\mathbb E_W$ for expectation with weights $q^{h_a}/Z_W(s)$ on its orthonormal primary components. Let $F_s$ be a physical, even insertion in unit-sphere conventions. The relevant examples are $s^d F$ for an individual field of dimension $d$ at time zero, and
$$
 F_s(t)= e^{stD/2} O_s e^{-stD} O_s e^{stD/2},\qquad
 O_s=s^3 O,\qquad 0<t<1/2 .
 \tag{1}
$$
Only matrix elements or positively sandwiched matrices are meant. Write
$$
 \mathcal Q_s(F_s)=Z(s)^{-1}\|q^{D/4}F_s q^{D/4}\|_{\rm HS}^2.
$$
In (1) this is precisely a four-point correlation at successive gaps $t,1/2-t,t,1/2-t$.

Use the state, concentration and representation input of [the superprimary argument](superprimary.md). For each test $F_s$ assume $\mathcal Q_s$ stays bounded, also for its iterated $s\operatorname{ad}_{K_i}$ and $s\operatorname{ad}_{P_i}$ derivatives through third order, and the same list starting with one $\sqrt{s}\operatorname{ad}_{Q_I}$ or $\sqrt{s}\operatorname{ad}_{S_I}$. Include the adjoints. These are finite lists of fixed-order, separated local correlators. For (1) use the Ward action on both separated fields. Translating a charge through a factor of Euclidean time costs $e^{\pm st}$ or $e^{\pm st/2}$ since it has fixed compact-energy shift. The test can be a finite linear combination at fixed local displacements. All assumptions are used at one rank. For (1) we do not assume a bound on an eight-point function.

We claim
$$
 \boxed{\displaystyle
 \begin{aligned}
  \mathbb E_W\langle a|F_s|a\rangle-\langle F_s\rangle_s&\longrightarrow0 ,\\
  \mathbb E_W|\langle a|F_s|a\rangle|^2
       &\le\mathcal Q_s(F_s)+o(1).
 \end{aligned}}
 \tag{2}
$$
The diagonal square is bounded by the compression of the full positive midpoint sum. The first assertion is a signed identity. Here are details showing why the stronger probability input (4) of the conformal primary argument is unnecessary for this use.

First let the sector shrink slowly as in [superprimary (5)](superprimary.md), with projection $P$ on its modules and $L$ on their conformal primaries. Use $Y_F=Y_{F_s}(1)$ from [primary (6)](primary.md) at $\sigma=1/2$. For any fixed $H\ge2$ the estimates (9)–(10) there give
$$
 \sum_{n\le H/s}\|B_nY_F\|_{\rm HS}^2
    =\left(\sum_{n\le H/s}q^n d_n\right)\|LY_F\|_{\rm HS}^2+o(1).
 \tag{3}
$$
The same holds for the identity and for the polarized cross term with the identity, by using their finite linear combinations. No bound on the tail of the left side for $F_s$ alone is needed. For the squared norm discard the nonnegative tail and then let $H\to\infty$, using $(1-q)^{-4}\|LY_F\|_{\rm HS}^2=O(1)$. For the cross term the omitted tail is bounded by $\sqrt{\mathcal Q_s(F_s)}$ times the square root of the corresponding bare identity probability. This tends to zero in the successive limits by the level law. The rows omitted outside the complete selection have the same Cauchy–Schwarz estimate by their bare probability, since the identity is diagonal. It follows that
$$
 \begin{aligned}
 \|(1-q)^{-2}LY_FL\|_{\rm HS}^2&\le\mathcal Q_s(F_s)+o(1),\\
 (1-q)^{-4}\langle LY_I L, LY_F L\rangle_{\rm HS}&=\langle F_s\rangle_s+o(1).
 \end{aligned}
$$
The top of the first inequality is a compression, so no loss from the second level is possible. Apply the block argument [superprimary (7)](superprimary.md) to both insertions. It uses the first-derivative bounds with a supercharge, (3) here and the uniform Casimir gap. Both matrices are the identity on the exterior factor times their bottom blocks up to $o(1)$ in Hilbert–Schmidt norm. The positive factor $2^{16}$ in their squared norms and pairing cancels by the partition law. This proves (2) on the shrinking selection.

## A fixed spin and R window

The same two claims hold on the fixed selection without an extra factor $2^{16}$ in the variance. There is a simple matrix normalization that makes the anticommutator approximation converge **uniformly** on the selection. It is useful because the omitted tail of the squared norm of $F_s$ need not be known to vanish.

Repeat (3) on the fixed window. Set $A=(1-q)^{-2}LY_FL$ and use the normalized compressed charges $a_I$ of [superprimary (5)](superprimary.md). The proof of (7) there still gives $[a_I,A],[a_I^*,A]=o(1)$ in Hilbert–Schmidt norm. These estimates used no vanishing of the spin ratio inside the window. Form the operator matrix on sixteen copies of the primary space
$$
 B_{IJ}=\{a_I,a_J^*\}.
$$
For a sufficiently small fixed $\eta$ one has $\|B-I\|<1/2$ by the same anticommutator estimate. Moreover,
$$
 \|[B_{IJ},a_K]\|+\|[B_{IJ},a_K^*]\|=O(H_s^{-1}).
$$
Indeed $B_{IJ}$ is a fixed linear combination of $D$, rotation and R generators divided by $H_s$, plus an operator of norm $O(1/H_s)$ by [superprimary (4)](superprimary.md). The even generators preserve the primary projection, and their brackets with a charge are again fixed combinations of charges. Also $[B_{IJ},A]=o(1)$ in Hilbert–Schmidt norm by the product rule.

Write $R=B^{-1/2}$. Both commutator bounds pass to every entry of $R$ by the convergent series in $I-B$. To see this for the Hilbert–Schmidt bound commute the block matrix with the direct sum of sixteen copies of $A$ and sum the derivative majorant at radius $1/2$. Each entry of $R$ commutes exactly with $D$. Put $\widehat a_I=\sum_J R_{IJ} a_J$. Then
$$
 \{\widehat a_I,\widehat a_J^*\}=\delta_{IJ}L+O(H_s^{-1}),\qquad
 \{\widehat a_I,\widehat a_J\}=O(H_s^{-1}).
$$
For the mixed anticommutator, moving each $R$ past a charge gives the matrix $RBR^*=I$ up to the claimed error. Reordering two entries of $R$ also costs $O(H_s^{-1})$, since each $B_{IJ}$ is an anticommutator of charges and the same functional calculus applies. The unmixed relation uses $\{a_I,a_J\}=0$. The new charges still commute up to $o(1)$ in Hilbert–Schmidt norm with $A$, and their lowerings annihilate the bottom.

The ordered exterior monomial map built with $\widehat a_I^*$ now has Gram matrix $1+O(H_s^{-1})$. It is onto by equality of dimensions, already established by the uncorrected fixed-window argument. Its polar normalization has exactly the same bottom block and energy grading, and intertwines creation and annihilation up to $O(H_s^{-1})$ by reordering the finite products. Consequently the identity-factor conclusion of the shrinking calculation holds with $o(1)$ also on the fixed window, proving (2).

## Application to the exact dimension sums

For each fixed $\delta>0$ use the **complete primary contraction**
$$
 F_\delta=\sum_{\Phi:\,\Delta_\Phi=\delta}
                    c_{OO\Phi}^{\rm time}\Phi
$$
in the centered vacuum OPE. Here the tensor directions, basis conventions and unit-distance factors are precisely those in the coefficient of $z^\delta$ of the normalized pair. Only the ordinary primary parts are needed because flat homogeneous means of translation descendants vanish. In each term the cylinder frame is at the fixed point with the time axis mapped to the radial direction. The assumption for the one-point limit is the usual dimension-$\delta$ flat scaling for these fields. Then
$$
 \boxed{\displaystyle
 a_{\delta,N}=\lim_{s\downarrow0}\frac{s^\delta}{Z_W(s)}
        \sum_{a\in W_s}q^{h_a}\langle a|F_\delta|a\rangle .}
 \tag{4}
$$
Every entry on the right is a finite linear combination of products of two vacuum three-point coefficients. If preferred, perform the argument separately on the real and imaginary parts. This formula does not assert any relation between a one-point function of a light superdescendant and that of its own bottom. The shortening of a **heavy external state** and the superconformal structure of the **exchanged** light multiplet play different roles.

A finite dimension cutoff can be inserted in (4) and removed after $s\downarrow0$. In particular multiplying each summand by $u^\delta(e^{i\pi\delta}-1)$ with $u=(1-i)/2$ gives precisely the [branch difference](strip.md) in those limits. There is no uniform-in-$\delta$ family of bounds assumed in (2).

## A comparison of rows before any clustering

Fix a bottom state $a$ and define
$$
 \begin{aligned}
 d\lambda_{a,s}(\omega)&=s^6\sum_{b\in W_s}|C_{ab}|^2
                    \delta_{s(h_b-h_a)}(d\omega),\\
 d\lambda_{a,s}^{\rm all}(\omega)&=s^6\sum_{b\ {\rm all}}|\langle a|O|b\rangle|^2
                    \delta_{s(E_b-h_a)}(d\omega).
 \end{aligned}
$$
The first measure is the full set of transitions to selected bottom states. The second uses the complete intermediate Hilbert space. The spatial point is unchanged. These are positive measures, generally **without** detailed balance for a single row. For $0<t<1/2$ the transform of the second is the diagonal matrix element of (1), while the expectation of the first is exactly $\pi_s^W$. Applying (2) and the [superprimary theorem](superprimary.md) in succession gives
$$
 \boxed{\displaystyle
 \mathbb E_W\int e^{-t\omega}\,|d\lambda_{a,s}^{\rm all}-d\lambda_{a,s}|
        \longrightarrow0 .}
 \tag{5}
$$
Here positivity justifies the absolute value since this particular difference is itself nonnegative. The result is stronger than equality after canceling different rows. It also applies to all tests dominated by the same tilt. No assertion about absolute values after continuation to negative tilt is intended.

## Concentration in a rotation basis

Choose the bottom components to diagonalize the Hopf generator $J_{12}+J_{34}$. Its Killing flow has unit speed everywhere on the unit sphere and follows great circles. Let $F_s$ be any one of the preceding tests, and transport it and its frame along this flow by angles $ks$, $k=1,\ldots,m$. Denote the transported tests by $F_{s,k}$. Each diagonal element on this basis is unchanged, including for a field with spin, because its frame is transported too. At fixed $m$ their centers become a straight line with unit spacing in the local flat limit, with the original frames. Assume the relevant separated flat limits exist and the centered midpoint covariance of the translated test has vanishing Cesàro mean along this line. Ordinary spatial clustering suffices. More explicitly, set $b_F=\lim_{s\to0}\langle F_s\rangle_s$ and let $C_F(\ell)$ be the limiting midpoint pairing of $F_{s,1}-b_F$ with $F_{s,1+\ell}-b_F$. Require
$$
 \frac1{m^2}\left[m C_F(0)+2\sum_{\ell=1}^{m-1}(m-\ell)\Re C_F(\ell)\right]
       \longrightarrow0 .
 \tag{6}
$$
For (1) this involves separated four-point functions with their disconnected product removed. In particular clustering of the original two-point function alone would not be a justification.

Apply the second inequality of (2) to $m^{-1}\sum_{k=1}^m(F_{s,k}-b_F)$. The left side is unchanged by averaging, while the right side in the limit is the expression of (6). First send $s\downarrow0$, then $m\to\infty$. Thus
$$
 \boxed{\displaystyle
 \mathbb E_W|\langle a|F_s|a\rangle-b_F|^2\longrightarrow0 .}
 \tag{7}
$$
This statement is not affected by further choices of orthonormal basis preserving the chosen rotation and energy labels within the selection. It makes no claim about eigenstates in arbitrary bases resolving only $D$.

Apply (7) to (1) at every rational $t\in(0,1/2)$. With (5), the transforms of $d\lambda_{a,s}$ converge in mean absolute difference at those tilts to $g_N(t)$. On every compact frequency interval this implies convergence against continuous compact tests, in probability. For a proof take any sequence $s\to0$ and a further subsequence with almost sure convergence for the countable set of transforms on the product of the row probability spaces. At a fixed rational tilt in that interval the measures are tight by the two neighboring transforms. Every weak limit is determined by the Laplace data in the interval by exponential tails at the interior tilt and Fourier uniqueness. The limit is the tilted physical measure $d\mu_N$ with the same exponential factor. This proves the assertion by the subsequence criterion.

In fact the convergence of each compact test is in $L^1$ by uniform integrability, since its absolute value is bounded by a constant times a single positive transform converging in $L^1$. For any fixed interior tilt $\sigma\in(0,1)$, integrated tails outside a large compact interval are uniformly small in mean by the two nearby tilted bounds for $\pi_s^W$. Hence the individual transforms converge to $g_N(z)$ in mean uniformly on compact physical sets. One can first restrict to a frequency interval with a continuous taper, on which a finite net of time parameters suffices by the bounded derivative of the integrand and bounded mean compact mass. This extends the result beyond $t<1/2$ for the **selected** rows.

For any fixed $L$, [the continuous test](line.md#the-continued-point-as-a-test-on-the-line-data) therefore satisfies
$$
 \lim_{s\downarrow0}\mathbb E_W\left|
        \int J_L\,d\lambda_{a,s}-\mathcal T_{N,L}\right|=0 .
 \tag{8}
$$
It is essential to use the two-sided continuous $J_L$ here. Detailed balance was used on the thermal average to define the target and need not hold on an individual row.

## Number of available states

Under the same fixed-rank hypotheses the scale $\mathcal E_N$ used in the window can itself be recovered from the count $\mathcal N_W(E)$ of **all long bottom components** of energy at most $E$, without the spin cut:
$$
 \boxed{\displaystyle
 \lim_{E\to\infty} E^{-3/4}\log\mathcal N_W(E)
     =\frac43\,\mathcal E_N^{1/4}.}
 \tag{9}
$$
For the upper estimate use $e^{sE} Z(s)$ at $s=(\mathcal E_N/E)^{1/4}$ and [the pressure asymptotic](spin.md). For the lower estimate a set of rows of probability tending to one can be restricted further to $|h_a/H_s-1|\le\xi$ for any sufficiently small fixed $\xi>0$, since the narrower bottom window has the same leading partition ratio by [superprimary (2)](superprimary.md). Its cardinality is at least
$$
 (1-o(1)) Z_W(s)\exp(s(1-\xi)H_s).
$$
Take $s=((1+\xi)\mathcal E_N/E)^{1/4}$ and then let $\xi\downarrow0$. This proves (9) and the same lower exponent for such sets at increasing energy cutoffs. Equivalently one may take a sufficiently slowly shrinking relative energy window with weight tending to one and obtain $\exp[(4\mathcal E_N/3+o(1))s^{-3}]$ states at scale $H_s$.

Thus for any finite list of tested coefficients and any fixed $L$ there are that many heavy components attaining any prescribed accuracy for both (4) as an individual coefficient and (8) as a row, under the respective clustering conditions. One can take an increasing list and decreasing errors sufficiently slowly. Even the cutoff of [frequency (3)](frequency.md) may be fixed first at each rank. This is an existence and concentration statement at the order of limits of the problem. The estimates do not permit taking that length to infinity at a fixed sphere radius, and do not determine the rank growth of the resulting signed tests.

[Mori]: https://arxiv.org/abs/1609.09776
[LDL]: https://arxiv.org/abs/1610.00302
