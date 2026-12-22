# The thermal two-point measure from four-dimensional primaries alone

## Result

We can remove **every** conformal descendant from the physical spectral measure at fixed rank. The trace can also be restricted to a narrow relative window in primary energy and to arbitrarily small fixed ratios of spin to energy. This uses more fixed-theory local input than [the reduction on a line](line.md), and includes no assumption that a typical heavy state satisfies ETH. It is a theorem about weighted sums of the actual matrix elements between high-energy states. Replacing all of them by any one representative is unjustified.

Use the notation of [the spin estimate](spin.md) and the [line result](line.md) with $\beta=1$, $q=e^{-s}$, and a sphere of physical radius $s^{-1}$. $O$ is the unit-cylinder Hermitian cubic at a fixed point, so the physical insertion is $s^3 O$. Decompose the vacuum Hilbert space into irreducible positive-energy modules of the **bosonic four-dimensional conformal group**, including both fermion parities. Choose an orthonormal basis of primaries $a$ with all spin components and degeneracies, weights $h_a$ and total spin label $j_a=j_{L,a}+j_{R,a}$. For fixed $0<\delta<\mathcal E_N$, $0<\kappa<1/100$, select
$$
 \mathcal A_s=\{a:\ |s^4 h_a-\mathcal E_N|\le\delta,\quad
                               j_a\le\kappa h_a\}.
$$
The small constant here just facilitates estimates on a spin matrix. Any fixed smaller positive cutoff works. Set
$$
 Z_*(s)=\sum_{a\in\mathcal A_s}q^{h_a},\qquad
 C_{ab}=\langle a|O|b\rangle,\qquad
 d\pi_s^*(\omega)=\frac{s^6}{Z_*(s)}
      \sum_{a,b\in\mathcal A_s}q^{h_a}|C_{ab}|^2
          \delta_{s(h_b-h_a)}(d\omega).
 \tag{1}
$$
The $C_{ab}$ are tensor components of **primary three-point functions** in radial quantization at $0$, a fixed unit vector, and $\infty$. In particular (1) has neither derivative factors nor sums within conformal families.

Let $\mu_s$ be the full sphere measure, as in [line (1)–(2)](line.md). For every $0<\sigma<1$,
$$
 \boxed{\displaystyle
 \frac{Z_*(s)}{(1-q)^4 Z(s)}\to1,\qquad
 \int_{\mathbb R}e^{-\sigma\omega}|d\mu_s-d\pi_s^*|\longrightarrow0.}
 \tag{2}
$$
Convergence is uniform on compact subintervals in $\sigma$. In particular, in [line (11)–(12)](line.md#the-continued-point-as-a-test-on-the-line-data) one may use exactly the same continuous signed test $J_L$ on (1). This gives $H_N^\gamma(z_b)$ to error $C(1+M_N(49/50))(20/21)^L$, after taking $s\downarrow0$ at fixed rank and fixed $L$. The replacement does not enlarge this error.

**Additional input.** We use the fixed-rank hypotheses of [spin (1)](spin.md), ordinary unitary four-dimensional conformal representation theory and local conformal Ward action on the probe. For the insertion proof, assume bounded flat limits at strictly separated Euclidean times for the following Gibbs correlations.

* Two-point functions of the physical cubic and its spacetime derivatives through order three on each insertion, in smooth unit physical frames. Only boundedness as $s\downarrow0$ is used. In cylinder commutator notation this requires the norms in (6) below for a finite list of local insertions.
* The four-point function of the physical cubic around the Euclidean time circle with successive gaps $t,1/2-t,t,1/2-t$ for $0<t<1/2$. One fixed $t$ suffices, and the condition can be replaced by uniform absolute continuity of the separated two-point spectral weights with respect to Gibbs-small projections as used below.

These are ordinary separated, fixed-rank QFT conditions, beyond the explicitly stated single-germ assumptions of [#117](../input/problem.md). They do not include quantitative bounds across rank. The Ward computations use matrix elements between finite-energy states and Hilbert–Schmidt sums at positive heat widths.

## Bare and insertion-weighted probability

Write $n$ for the full level, so $E=h+n$ on a module. With $d_n=\binom{n+3}{3}$, a primary multiplet of dimension $r$ has at most $r d_n$ states at level $n$, by the four commuting translations. Hence for every fixed $\eta>0$ the full Gibbs probability of $n\ge\eta s^{-4}$ goes to zero. Indeed its upper bound is $\sum_{n\ge\eta s^{-4}}q^n d_n$ since all level-zero states are counted in the denominator. Each translation changes $j_L,j_R$ by at most $1/2$, so the total $j$ differs from the primary label by at most $n$. By [spin (1)](spin.md), the sum of the complete modules based on $\mathcal A_s$ has Gibbs probability tending to one. Write $P$ for that projection. It commutes with the whole conformal representation. For small $s$ the selected modules are long by the four-dimensional unitarity bounds. Thus
$$
 \operatorname{Tr}Pq^D=(1-q)^{-4} Z_*(s),
 \tag{3}
$$
giving the first claim of (2). In the selected modules the Gibbs probability of $n>H/s$ has upper limit tending to zero as $H\to\infty$, from the normalized level law $(1-q)^4 q^n d_n$.

For any projection $B$ commuting with $D$, the mass with the first state in $B$ at exponential tilt $0<t<1/2$ is
$$
 p_B(t)=\frac1Z\operatorname{Tr}(B q^{(1-t)D} O_s q^{tD}O_s),
 \qquad O_s=s^3 O.
$$
With $X=q^{-tD/2}O_s q^{tD}O_s q^{-tD/2}$ on entries this is the pairing of $q^{D/4}Bq^{D/4}$ with $q^{D/4}Xq^{D/4}$ divided by $Z$. Use the latter **sandwiched** matrix directly, so no inverse heat applied to an arbitrary vector is required. Therefore
$$
 p_B(t)^2\le
 \langle B\rangle_s\,
 \frac1Z\operatorname{Tr}
 \left(q^{(1/2-t)D}O_s q^{tD}O_s\right)^2 .
 \tag{4}
$$
The trace on the right is the separated four-point function. The mass $p_B$ is a positive Laplace transform, so log convexity and the bounds $p_B(u)\le p_I(u)$ at all interior tilts extend the smallness implication of (4) to every compact set of tilts. For the second state exchange the two indices and replace the tilt by $1-t$. Consequently both states can be restricted to $P$, at a cost tending to zero in the tilted total variation, and levels above $H/s$ have small mass in the successive limits $s\downarrow0$, $H\to\infty$. We use the four-point input only for this probability transfer.

## A normalized raising map on a long module

Use $P_i$ for a translation and $K_i=P_i^*$ for the lowering generator, $1\le i\le4$. These $P_i$ are not the sector projection $P$. Denote the rotation generators in skew convention by $M_{ij}$. On a level $n$ of a selected module of lowest energy $h$, put
$$
 G_{ij}=[K_i,P_j]=2D\delta_{ij}-2M_{ij},\qquad A=G^{-1}
$$
as matrices on the direct sum of four copies of that level. The sign convention for $M$ can be reversed with no change to the estimates. For $n\le H/s+2$ the operator norm of each $M_{ij}$ is at most $j_a+n$ by the spin content of a tensor power of vectors. Thus $G$ is Hermitian with $G\ge h I$ and $\|G\|\le C h$ there, for fixed $H$ and all small $s$. Define $S_j=\sum_i P_i A_{ij}$, mapping level $n-1$ to level $n$ with $A$ taken on the input level.

The three estimates needed for $1\le n\le H/s+1$ are
$$
 \begin{aligned}
  \|S_j\|_{n-1\to n}&\le C\sqrt{n/h},\\
  \left\|\sum_j S_j K_j-nI\right\|_{n\to n}&\le C n^2/h,\\
  \left\|\sum_j K_j S_j-(n+3)I\right\|_{n-1\to n-1}&\le C n^2/h .
 \end{aligned}
 \tag{5}
$$
The spin-dependent inverse in $S_j$ matters. With a scalar replacement by $1/(2D)$ the error proportional to spin divided by $h$ need not be summable over the relevant levels.

Here are details of the representation estimates. The operator $Q=\sum_i P_i K_i$ has eigenvalues
$$
 Q=E(E-4)+C_J(j_L,j_R)-h(h-4)-C_J(j_{L,a},j_{R,a}),\qquad
 C_J(u,v)=2u(u+1)+2v(v+1).
$$
This follows from the conformal quadratic Casimir $D(D-4)+C_J-\sum P_i K_i$, or by commuting it with the four translations. The spin difference bound gives $|\Delta C_J|\le n(j+j_a+2)$ with $j=j_L+j_R$. Hence $Q\le C n(h+n)$, and $Q\ge n[2(h-j_a)-6]\ge n h$ for $n\ge1$ on selected modules, **even at unrestricted high levels**. This proves the first estimate in (5) and gives a gap needed later.

Use the free polynomial realization of descendants of a long module, with $P_i$ multiplication by commuting variables. Write $\partial_i$ for the formal polynomial derivative, acting trivially on the primary vector space. The Hilbert norm at each level is the true conformal Gram norm. Commuting $K_i$ to the right across a monomial gives exactly
$$
 K_i=\sum_j G_{ij}\partial_j
       -\frac12\sum_{jk}[G_{ij},P_k]\partial_j\partial_k .
$$
Indeed the first commutator passes one factor, the second corrects the unordered pairs counted twice, and all triple commutators with translations vanish. Each $[G_{ij},P_k]$ is a fixed linear combination of translations. If $u_n=\max_j\|\partial_j\|_{n\to n-1}$, applying $A$ to this identity and using the bound for $Q$ gives
$$
 u_n\le C\sqrt{n/h}+C\sqrt{n/h}\,u_n u_{n-1},\qquad u_0=0.
$$
Induction yields $u_n\le 2C\sqrt{n/h}$ on the indicated range since $n/h\to0$ uniformly. The difference between $A K$ and the formal derivative then costs $O((n/h)^{3/2})$. Multiply by $P_i$, sum, and use the exact Euler identity $\sum_i P_i\partial_i=n$ to get the second estimate of (5).

Finally
$$
 \sum_j K_j S_j=4I+\sum_j S_j K_j+\sum_{ij}P_i[K_j,A_{ij}].
$$
The identity $[K_j,A]=-A[K_j,G]A$ uses the inverses on the two adjacent levels. The entries of $[K_j,G]$ are fixed combinations of lowerings, so the final sum costs $O(n/h)$ and is zero on the primary level. This proves (5) without estimating the condition numbers of Gram matrices with many derivatives.

## A recursion uniform in the spectral test

For an insertion $F$ define
$$
 Y_F(g)=\frac1{\sqrt Z}\left(
   q^{[(1-\sigma)E_i+\sigma E_j]/2}
      (P F P)_{ij}\,g\big(s(E_j-E_i)\big)\right)_{ij},
 \qquad |g|\le1 .
 \tag{6}
$$
Use all bounded Borel tests, possibly depending on $s$. Let $\mathcal F_0=\{O_s\}$ and form $\mathcal F_{r+1}$ by applying once each of $s\operatorname{ad}_{K_i}$ and $s\operatorname{ad}_{P_i}$ to members of $\mathcal F_r$. The stated two-point hypothesis gives $\|Y_F(1)\|_{\rm HS}\le C_N$ for $F$ through $r=3$, uniformly on compact tilt intervals. In fact the geometric action on a fixed insertion is first order, with smooth coefficients in unit sphere units. Each derivative of a field in these coordinates has its extra factor $s$. Constants from lower-order terms have only additional positive powers of $s$.

Let $B_n$ be the projection onto level $n$ in $P$ and put
$$
 p_n(F,g)=\|B_nY_F(g)\|_{\rm HS}^2,\qquad
 b_n(F,g)=\sqrt{p_n(F,g)/(q^n d_n)} .
$$
For $Y=Y_F(g)$ and $\lambda=q^{1/2}$ the two lowering identities take the form
$$
 K_iY=\lambda Y K_i+U_i,\qquad
 K_iY^*=\lambda Y^* K_i+V_i .
$$
In the first $U_i=q^{(1-\sigma)/2}s^{-1}Y_{s[K_i,F]}(g_-)$ with $g_-(x)=g(x-s)$. In the second $V_i^*=-q^{\sigma/2}s^{-1}Y_{s[P_i,F]}(g_+)$, $g_+(x)=g(x+s)$. Both terms of the corresponding commutator have the same shifted test because a lowering changes energy by exactly one. **There is no difference quotient of $g$**. These are exact entries, including for projections on individual frequencies. Since $P$ contains entire modules no endpoint terms occur. For the bounded primary windows used here each $B_n$ has finite rank. Products with generators at other levels converge in the trace identities by weakening the strictly positive heat exponents.

Insert the two equations in the trace of $B_n\sum_i S_i K_i YY^* B_n$. Its term with neither error is
$$
 q\operatorname{Tr} B_{n-1}\sum_i K_i S_i YY^* B_{n-1}.
$$
Here $S_i$ has input level $n-1$, output level $n$. The other terms come from $S_iU_iY^*$ and $\lambda S_i Y V_i$. Put $T=(\mathcal E_N-\delta)s^{-4}$, a lower bound for every selected primary energy. By (5) and Hilbert–Schmidt Cauchy–Schwarz, with $p_n=p_n(F,g)$,
$$
 \begin{aligned}
 |n p_n-q(n+3)p_{n-1}|
 &\le C n^2 T^{-1}(p_n+p_{n-1})\\
 &\quad+\frac{C\sqrt{n/T}}s
       \left[\sqrt{p_n}\sum_i\sqrt{p_{n-1}(s[K_i,F],g_-)}
       +\sqrt{p_{n-1}}\sum_i\sqrt{p_n(s[P_i,F],g_+)}\right] .
 \end{aligned}
 \tag{7}
$$
This comparison weights only the first state by level. It makes no assumption about the distribution of the second state.

Write $b_n=b_n(F,g)$ and $B_n^{(r)}=\sum_{F'\in\mathcal F_r} b_n(F',1)$, distinguishing the superscripted scalar from the level projection. Since $n d_n=(n+3)d_{n-1}$ and all shifted tests have modulus at most one, division by $n q^n d_n(b_n+b_{n-1})$ gives, for $F\in\mathcal F_r$ and $r\le2$,
$$
 |b_n-b_{n-1}|
 \le C\frac nT (b_n+b_{n-1})
      +\frac{C_N s}{\sqrt n}(B_n^{(r+1)}+B_{n-1}^{(r+1)}).
 \tag{8}
$$
If the divisor is zero the inequality is automatic. Constants may depend on the chosen energy window.

## Resolving a fraction of order $s^4$

Fix $H\ge2$ and take $0\le n\le H/s$. For each insertion the bound on the total sum of $p_n(F,1)$ shows there is a reference index in $[1/s,2/s]$ with $b_n(F,1)\le C_N s^2$. At that index the same bound holds for any test. The global bound alone gives $B_n^{(3)}\le C_{N,H}(n+1)^{-3/2}$ in the whole range. To propagate (8) in either direction the factors $1+O(n/T)$ have product $1+O_{N,H}(s^2)$ by summation. Applying the recursion successively from the reference indices gives
$$
 \begin{aligned}
 B_n^{(2)}&\le C_{N,H}(s^2+s/(n+1)),\\
 B_n^{(1)}&\le C_{N,H}s^2,\qquad B_n^{(0)}\le C_{N,H}s^2 .
 \end{aligned}
 \tag{9}
$$
For the first line sum $s k^{-2}$ from $k=n+1$ up to the reference for lower indices. Above the reference the entire cost is $O(s^2)$. For the next line the summed contribution is bounded by $C\sum_{k=1}^{H/s}(s^3 k^{-1/2}+s^2 k^{-3/2})\le C_H s^2$. Applying (8) once more, now for the actual test, gives
$$
 \sup_{n\le H/s}|b_n(O_s,g)-b_0(O_s,g)|
       \le C_{N,H}s^{5/2},\qquad |g|\le1 .
 \tag{10}
$$
Thus the small mass in the level-zero projection can be resolved despite its scale $s^4$. This is why finitely many differentiated correlations were used.

It follows from (10) and (9) that
$$
 \left|\sum_{0\le n\le H/s}p_n(O_s,g)
          -p_0(O_s,g)\sum_{0\le n\le H/s}q^n d_n\right|
 \le C_{N,H}s^{1/2}.
$$
For the first tail above $H/s$ use (4) and the bare level law. For the second tail use $p_0=O_N(s^4)$, obtained at a **fixed** $H=2$, and the same level law. In the successive limits,
$$
 \sup_{|g|\le1}\left|
   \|Y_{O_s}(g)\|_{\rm HS}^2-(1-q)^{-4}p_0(O_s,g)
                   \right|\longrightarrow0 .
 \tag{11}
$$

## Removing the second level and recovering the matrix measure

In the second lowering equation $K_i B_0=0$ gives $K_iY^*B_0=V_iB_0$. The unrestricted gap for $Q$ in the selected modules and (9) at $n=0$ for the first derivatives give, for $Y=Y_{O_s}(g)$,
$$
 T\,\|(P-B_0)Y^*B_0\|_{\rm HS}^2
 \le\sum_i\|K_iY^*B_0\|_{\rm HS}^2
 \le C_N s^{-2}s^4 .
$$
The left squared norm without $T$ is therefore $O_N(s^6)$. In (11) we can replace $p_0$ by $\|B_0Y B_0\|_{\rm HS}^2$. Its exact value is
$$
 \frac{Z_*(s)}{Z(s)}
       \int e^{-\sigma\omega}|g(\omega)|^2 d\pi_s^*(\omega).
$$
Now apply (3), the removal of the two unselected sectors by (4), and the uniform bound on the normalized level-zero mass. Taking $g$ to be indicators of arbitrary Borel sets proves (2), since the variations of the positive and negative parts of a finite signed difference are each bounded by the supremum over sets. All estimates were uniform on compact subintervals of the tilt.

No matrix element of the form $\langle a|O(t)O(0)|a\rangle$ has been continued out of its physical domain. Large heavy-state prefactors in the [earlier mixed-channel comparison][old] therefore do not enter (2). Conversely (2) by itself supplies neither a polynomial bound on the physical amplitude in rank nor the required cancellation after the frequency test. In particular, total variation is used before the finite test and the flat limit. Its error has no stated rate uniform in rank or in a test length tending to infinity along that limit.

[old]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/heavy-state-bound.md
