# Entropy at a fixed positive scalar decay

Date: 2026-10-17. The exact local coefficient theorem extends along every fixed compact interval of positive scalar-decay ratios approaching the high-density scalar plateau. The extension uses the actual full-index bound and phase exclusion in [compact-eta-upper.md](compact-eta-upper.md), the connected-domain pressure lemma in [plateau-approach.md](plateau-approach.md), and the global geometric argument below. It does not take the scalar decay to zero at a fixed temperature or establish a dressed coefficient rate. These new derivations await independent review.

## Statement and order of quantifier

Fix $0<\eta_0<2/3$. In independent logarithmic-radius coordinates, let

$$
\mathcal T_{\eta_0}
=\left\{(\eta,1-\eta/2,1-\eta/2,1):
\eta_0\le\eta\le2/3\right\}.
\tag{1}
$$

For $t=(t_1,t_2,t_3,t_p)$ set $t_q=t_1+t_2+t_3-t_p$. There are a fixed open connected neighborhood $\mathcal U_{\eta_0}$ of this compact path and a temperature threshold $\beta_0(\eta_0)>0$ such that all five ratios $t_1,t_2,t_3,t_p,t_q$ are strictly positive on its closure. For every fixed $0<\beta<\beta_0(\eta_0)$, put $\boldsymbol\beta=\beta t$.

The unique formal phase maximum is denoted by $P(\boldsymbol\beta)$. It is real analytic on this radius neighborhood, with positive definite Hessian. For

$$
\alpha(\boldsymbol\beta)=-\nabla P(\boldsymbol\beta),
\tag{2}
$$

the exact coefficient-window entropies in the specified question satisfy

$$
\boxed{
s_-(\alpha)=s_+(\alpha)
=P(\boldsymbol\beta)+\boldsymbol\beta\cdot\alpha
=\widehat s_{\rm dress}(\alpha).
}
\tag{3}
$$

The charge image is locally open in all four directions. Its maximizing geometric core is undressed. The assertion is uniform on smaller compact subsets of the fixed ratio neighborhood, and takes $N\to\infty$ only after fixing $\eta_0$ and $\beta$.

The quantifier is

$$
\forall\eta_0>0\quad\exists\beta_0(\eta_0)>0.
\tag{4}
$$

No positive lower bound on $\beta_0(\eta_0)$ as $\eta_0\downarrow0$ is established here.

## Canonical upper domain

The extension of the physical estimate is proved in compact-eta-upper.md. Its input is not the tiny electric splitting neighborhood of the original equal-charge theorem. The physical light interface permits any fixed compact set of the scaled electric parameters with strictly positive chiral and angular decay margins. For (1), the first lower light-strip margin is bounded below by a constant depending on $\eta_0$; the remaining margins have fixed positive bounds.

The good period circle is kept fixed using

$$
\sigma=s e^d,\quad\tau=s e^{-d},\qquad
\Delta_{2,3}
=\frac{1+2s\cosh d-\Delta_1\pm\nu}{2},
\tag{5}
$$

with $(s,\Delta_1,\nu)$ fixed as $d$ varies. The small first decay is exactly fixed on this circle. Its Jacobian to the independent additive potentials is $s\ne0$.

On the two dominant phase boxes the full original index obeys

$$
|I_N(w)|\le C_{\beta,\eta_0}N
e^{(N^2-1)\operatorname{Re}\mathcal F(w)},
\qquad
\mathcal F(w)=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{6}
$$

All sparse and diffuse holonomy regions are included in this bound. The cover width, sparse fraction, and temperature are selected in that order, after fixing the compact mass domain and period circle. The constants may depend on $\eta_0$ but not on rank.

The exact letter comparison keeps the complementary phase region strictly below the formal maximum. In particular, at fixed angular ratios $t_p=t_q=1$, the electric split in (1) changes the absolute Fourier interaction bound by only $O_{\eta_0}(\beta^{-1})$, uniformly on the phase torus. The symmetric exterior gap is of order $\beta^{-2}$. Small independent angular-ratio tilts cost $O(\delta\beta^{-2})$, so choosing the ratio neighborhood before decreasing temperature preserves the gap. The nested phase boxes and their complement therefore give

$$
\limsup_N\frac1{N^2}\log
\max_\theta|I_N(e^{-\boldsymbol\beta+i\theta})|
\le P(\boldsymbol\beta)
\tag{7}
$$

throughout the four-radius neighborhood in the statement.

## Formal maximizer

For clarity, the formal phase problem extends over the whole compact ratio set by a direct small-temperature argument. Put $b=\beta/(2\pi)$, write

$$
\Delta_i=x_i+ibt_i,\qquad
\sigma=bt_p(U+i),\qquad
\tau=bt_q(V+i),
$$

and impose the real balancing relation $\sum_i x_i-b(t_pU+t_qV)=1$, with $0\le x_i\le1$. On bounded scaled angular sets,

$$
\frac{b^2}{\pi}\operatorname{Re}\mathcal F
\longrightarrow
\frac{x_1x_2x_3}{t_pt_q}
\frac{-(U+V)}{(1+U^2)(1+V^2)}.
\tag{8}
$$

The convergence is uniform with fixed derivatives over the compact ratio family. Escape of $U$ or $V$ gives zero, while a positive trial value excludes escape by a maximizer. The limiting unique maximum has

$$
x_1=x_2=x_3=1/3,
\qquad U=V=-1/\sqrt3.
$$

Its Hessian in the four independent real phase variables is strictly negative definite. Compactness, the implicit function theorem, and uniform strict concavity near the limiting maximum give a unique real-analytic finite-temperature maximum, uniformly over the compact ratio family. In particular,

$$
P(\beta t)=\frac{C_0}{\beta^2t_pt_q}
+O_{\eta_0}(\beta^{-1}),
\qquad C_0=\frac{\pi^3}{6\sqrt3}.
\tag{9}
$$

This proof applies directly to independent nearby ratios; it does not extrapolate a small radius neighborhood around a single symmetric point. The phase Hessian identity in canonical-neighborhood.md gives $D^2P>0$ and local invertibility of (2).

## Global geometric maximum

It remains to identify the formal branch with the specified geometric comparison throughout this larger ratio set. The original local identification near the equal-charge point alone would not suffice.

For a regular core write

$$
Q=q_1+q_2+q_3,\quad
K=q_1q_2+q_1q_3+q_2q_3,\quad
T=q_1q_2q_3,\quad
j=(j_1+j_2)/2.
$$

The pairwise inequalities imply $Q\ge0$, $j\ge0$, and the entropy condition gives $K>j$. They also imply

$$
Q\ge\sqrt{3K},
\qquad
T\le(K/3)^{3/2},
\qquad
X:=QK-T=\prod_{i<j}(q_i+q_j)
\ge\frac8{3\sqrt3}K^{3/2}.
\tag{10}
$$

The first inequality follows from $Q^2-3K=\frac12\sum_{i<j}(q_i-q_j)^2$. If a charge is negative, the second inequality is immediate; otherwise it follows from the arithmetic-geometric mean inequality applied to $q_1q_2,q_1q_3,q_2q_3$. Equality in the last inequality requires all three charges equal and positive.

With $H=Q+1/2$, the sheet equation and $j_1j_2\le j^2$ imply

$$
\frac12j^2+Hj\ge HK-T\ge\frac89QK.
\tag{11}
$$

For $K\ge1$, $H\le2Q$ and (11) gives, with an absolute constant $c>0$,

$$
j\ge c\min\bigl(\sqrt{QK},K\bigr)
\ge c'K^{3/4}.
\tag{12}
$$

For example, substitute $j<c\min(\sqrt{QK},K)$ into the left side of (11), separately for $Q\le K$ and $Q\ge K$, and choose $c$ sufficiently small.

The physical canonical cost is

$$
\beta\left(\sum_i t_iq_i+t_pj_1+t_qj_2\right).
$$

On the compact positive ratio set it bounds $c_{\eta_0}\beta\sum_i|b_i|$ below. To see this directly, the pair cone permits at most one negative component. If that component is $-a$, write the other four as $a+\delta_i$ with $\delta_i\ge0$. The cost coefficient of $a$ is the sum of the five weights minus twice the weight of the negative component, which is strictly positive because $\sum_it_i=t_p+t_q$ and all five weights are positive. Compactness supplies a common lower bound. The all-nonnegative case is immediate.

A symmetric trial core gives canonical value at least $c\beta^{-2}$. At a maximizing core, the entropy bound $S\le2\pi\sqrt K$, the cost bound, and (12) consequently imply

$$
K\asymp\beta^{-4},\qquad
j=O(\beta^{-3}),\qquad
Q=O(\beta^{-2}).
\tag{13}
$$

Here $K\le C\beta^{-4}$ follows from $2\pi\sqrt K-c\beta K^{3/4}\ge0$, while the trial value gives the reverse bound. The cost then gives $j\le C\beta^{-3}$. If $Q\ge K$, (12) contradicts this bound for small $\beta$; otherwise $j\ge c\sqrt{QK}$ yields $Q\le C\beta^{-2}$. Pairwise inequalities give $|q_i|\le Q$ and $|j_a|\le2j+Q$. All these bounds are uniform on the chosen compact ratio set.

Rescale

$$
\bar q_i=\beta^2q_i,\qquad
\bar j_a=\beta^3j_a.
$$

The maximizing cores now lie in a common compact set. The limiting sheet and objective are

$$
\bar j_1\bar j_2=2\bar X,
\qquad
2\pi\sqrt{\bar K}-t_p\bar j_1-t_q\bar j_2.
\tag{14}
$$

The rescaled spins are nonnegative in the limit, since any negative spin has magnitude at most $Q=O(\beta^{-2})$. The lower bound on $\bar K$ and (10) make their limiting product strictly positive. Applying the arithmetic-geometric mean inequality and then (10) gives

$$
\begin{aligned}
2\pi\sqrt{\bar K}-t_p\bar j_1-t_q\bar j_2
&\le2\pi\sqrt{\bar K}-2\sqrt{2t_pt_q\bar X}\\
&\le2\pi y^2-\frac8{3^{3/4}}\sqrt{t_pt_q}\,y^3,
\qquad y=\bar K^{1/4}.
\end{aligned}
\tag{15}
$$

This has unique maximum $C_0/(t_pt_q)$, at

$$
\bar q_1=\bar q_2=\bar q_3=\frac{\pi^2}{12t_pt_q},
\quad
\bar j_1=\frac{\pi^3}{6\sqrt3\,t_p^2t_q},
\quad
\bar j_2=\frac{\pi^3}{6\sqrt3\,t_pt_q^2}.
\tag{16}
$$

The maximum is nondegenerate in all four sheet directions. One can use $y$, two electric-shape coordinates, and the logarithmic spin ratio. At fixed $\bar K=3a^2$, write the electric charges as an adjusted common value plus $\delta_i$, $\sum_i\delta_i=0$. Then

$$
\bar X=8a^3+a\sum_i\delta_i^2+O(|\delta|^3).
$$

The spin cost is $2\sqrt{2t_pt_q\bar X}\cosh v$, so both shape directions and the spin-ratio direction have strictly negative objective curvature. The radial polynomial in (15) has second derivative $-4\pi$ at its positive maximum. The mixed second derivatives vanish in these coordinates at the maximum.

The exact rescaled constraint is the smooth perturbation

$$
\bar T+\frac12\bar j_1\bar j_2
=(\bar Q+\beta^2/2)
\left(\bar K-\frac\beta2(\bar j_1+\bar j_2)\right),
\tag{17}
$$

and the exact rescaled objective is

$$
2\pi\sqrt{\bar K-\frac\beta2(\bar j_1+\bar j_2)}
-t_p\bar j_1-t_q\bar j_2-\beta\sum_i t_i\bar q_i.
\tag{18}
$$

All pair inequalities are strict at (16), and the derivative of (17) with respect to either spin is nonzero there. The implicit function theorem, uniform strict concavity in a small sheet chart, and compactness of every maximizing sequence therefore give a unique global geometric maximizing core for all sufficiently small $\beta$, uniformly on the ratio family.

The formal phase maximizer produces a real regular core by the exact algebraic construction in [cardy-torus-variational.md, equations (15)–(20)](cardy-torus-variational.md). Its rescaled limit is (16). Its quotient charge map has full rank, and the exact Legendre identity makes it stationary for the geometric canonical problem. The just-proved uniqueness therefore identifies the two branches:

$$
\boxed{
\mathcal G_{\rm geom}(\boldsymbol\beta)=P(\boldsymbol\beta),
\qquad
\widehat s_{\rm dress}(\alpha(\boldsymbol\beta))
=P(\boldsymbol\beta)+\boldsymbol\beta\cdot\alpha(\boldsymbol\beta).
}
\tag{19}
$$

Every nonzero physical dressing has positive canonical cost at these radii, so the maximizing core is undressed. This proves the geometric identification on the larger compact ratio family without assuming the index conjecture.

## Connected anchor and coefficient localization

The physical upper domain contains a connected four-complex-dimensional tube through the entire maximizer path (1), including the optimized equal-angular anchor. This can be seen directly in chart (5): $s/\beta$ lies in a fixed small complex neighborhood of $(-1/\sqrt3+i)/(2\pi)$, $d$ lies in the interior of the good circle, the real electric parts remain close to $1/3$, and the first imaginary part ranges over a fixed positive interval containing $[\eta_0\beta/(2\pi),\beta/(3\pi)]$. The other two imaginary parts and $\nu$ retain strict margins. Small overlapping product neighborhoods along this compact path give a connected tube; all sizes are fixed with respect to rank.

On this tube, (6) bounds the normalized holomorphic functions

$$
h_N(w)=\frac{I_N(w)}{N e^{(N^2-1)\mathcal F(w)}}
$$

uniformly on compact subsets. At the symmetric anchor, the established full-index asymptotic gives $h_N(w_0)\to c_\beta\ne0$. The pressure propagation lemma therefore supplies a subexponential lower bound on the squared norm of $h_N$ in every fixed phase cube around every maximizer in the tube. Combined with (7), this gives

$$
\frac1{2N^2}\log\sum_a|c_N(a)|^2
e^{-2\boldsymbol\beta\cdot a}
\longrightarrow P(\boldsymbol\beta)
\tag{20}
$$

at every radius in a smaller open neighborhood of the path. No pointwise nonvanishing claim along the entire path is required.

The positive definite radial Hessian and the eight nearby positive-radius tilts localize the squared coefficient mass at (2). The polynomial cardinality of a fixed intensive window converts its square-root squared norm to the absolute sum of the already-signed coefficients. Equations (19)–(20) then prove (3), with the specified order of limits and every rank sequence retained.

## Approach and endpoint limitation

On the symmetric family (1), write $\alpha=(a,B,B,0)$. The expansion in plateau-approach.md gives

$$
a-B=\frac{\pi\sqrt3}{4\beta}(2/3-\eta)+O(1).
\tag{21}
$$

Thus the theorem follows the ordinary core toward the scalar onset as the fixed positive ratio decreases. The formal endpoint has $B=(s^3-s)/2$, $a_*=s^3/2$, and $\beta=\pi/\sqrt{(s+1)(3s-1)}$. For each prescribed positive $\eta_0$, the theorem reaches the corresponding ordinary segment at sufficiently high density.

There is a useful general fact about the question's local-window prescription. If proved charge points $\alpha_j$ converge to one fixed $\alpha_*$ and $s_-(\alpha_j)\to S_*$, then

$$
s_-(\alpha_*)\ge S_*.
\tag{22}
$$

Indeed, a sufficiently small window around $\alpha_j$ is contained in any prescribed window around $\alpha_*$ once $j$ is large; take the rank limit before shrinking that latter window. However, (4) alone does not furnish such a sequence at a fixed endpoint temperature. Its allowed temperature may tend to zero as $\eta_0\downarrow0$. Equation (22) therefore adds no automatic finite-density onset conclusion here.

The rank-dependent boundary scale, the light-mass limit, and every fixed charge strictly beyond the onset remain open. In particular this theorem neither supplies the missing relative defect estimate in scalar-transport.md nor evaluates the finite benchmark $(5,3,3,0)$.
