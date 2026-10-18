# Scalar retained-rank residue

Date: 2026-10-18. The polynomial rank quotient and the root-regularized grand series are different objects. This note gives their exact conversion, an inward rank-convolution estimate, and the complete residue with its lower-rank Laurent jets. In particular, a length-$d$ cycle is not identified with the Laurent residue. The polynomial endpoint and coefficient lower-bound interface is developed separately in [scalar-endpoint-amplitude.md](scalar-endpoint-amplitude.md). The deductions here await independent review.

## Polynomial quotient

Use the $U(N)$ convention of [scalar-cycle.md](scalar-cycle.md):

$$
J_r(t)=t^{b_r}I_{U(r)}(t),\qquad b_r=\frac{r(r-1)}2,
\qquad \Xi(v,t)=\sum_{r\ge0}v^rJ_r(t).
\tag{1}
$$

The rank variable $v$ is formal; no convergence in $v$ at physical transverse fugacities is asserted. The pure scalar series and its exact inverse are

$$
\Xi_0(v,t)=\prod_{k\ge0}(1+vt^k),\qquad
[v^j]\Xi_0(v,t)^{-1}=\frac{(-1)^j}{(t;t)_j}.
\tag{2}
$$

Define $Q=\Xi/\Xi_0$. Then

$$
\boxed{
Q_r(t)=\sum_{j=0}^r\frac{(-1)^jJ_{r-j}(t)}{(t;t)_j}.
}
\tag{3}
$$

For a fixed transverse label $\mathbf q=(q_2,q_3,q_4)$, put $H=q_2+q_3+q_4$. When $H\ge1$, the scalar-cycle polynomial theorem gives

$$
\boxed{
Q_{r,\mathbf q}(t)\text{ is a polynomial},\qquad
\deg_tQ_{r,\mathbf q}\le(r+1)H-r.
}
\tag{4}
$$

Thus the degree is $O(N^3)$ uniformly for $r\le N$ and $H=O(N^2)$. At the balanced label $(b,b,c)$ with $H=2b+c>0$, the exact degree is $r(H-1)+b$. The vacuum has $Q_{0,0}=1$ and $Q_{r,0}=0$ for $r>0$. Polynomiality concerns each transverse coefficient; the complete transverse generating function need not be a polynomial in $t$.

## Inward rank suppression

Fix a primitive root $\zeta$ of order $d\ge2$, a fixed sufficiently small temperature, and the transverse radii at a scalar onset. Write $P_0>0$ for the canonical pressure at the onset and $\boldsymbol\beta_\perp$ for the three independent transverse logarithmic radii. Fix $0<\nu<1$ and $K>2$. Consider

$$
t=\zeta(1-\delta),\qquad
e^{-\varepsilon N}\le\delta\le N^{-K},\qquad
\nu N\le r\le N.
\tag{5}
$$

The constant $\varepsilon>0$ is chosen after the fixed geometric and temperature constants. The pressure at these inward radii is $P(\delta)=P_0+O_\beta(\delta)$, so replacing $r^2P(\delta)$ by $r^2P_0$ costs $O_\beta(N^2\delta)=o(1)$.

For $m=\lfloor j/d\rfloor$, the nonresonant factors of $(t;t)_j$ have a fixed lower bound. The resonant factors satisfy

$$
1-(1-\delta)^{ad}\ge c_d a\delta,
\qquad 1\le ad\le N,
\tag{6}
$$

since $N\delta=o(1)$. Consequently

$$
\boxed{
|(t;t)_j|^{-1}\le\frac{C_d^j\delta^{-\lfloor j/d\rfloor}}{\lfloor j/d\rfloor!}.
}
\tag{7}
$$

This estimate is uniform on (5), including the exponentially short distance from the scalar circle.

Choose a fixed small $\theta>0$. For $k=r-j\ge\theta r$, the sharp interior upper bound from [scalar-onset.md](scalar-onset.md), together with the explicit rank threshold of [source-amplitude.md](source-amplitude.md), gives

$$
\max_{\vartheta_\perp}|J_k(t)|
\le C_\beta N^C e^{(k^2-1)P_0}.
\tag{8}
$$

Here the scalar phase is fixed at $\arg\zeta$, and the maximum is over the three transverse phases. The rank threshold is satisfied uniformly if $\varepsilon$ is sufficiently small relative to $\theta\nu$ and the fixed sparse-action constant. The abelian factor is bounded above and below near $\zeta\ne1$; the factor $t^{b_k}$ costs only $O(N^2\delta)$ in its logarithmic modulus.

Relative to $e^{(r^2-1)P_0}$, equations (7)–(8) give exponent at most

$$
-P_0j(2r-j)+\frac{\varepsilon N}{d}j+C_dj+O(\log N).
\tag{9}
$$

Since $r\ge\nu N$, choosing $\varepsilon/(\nu d)<P_0/4$ makes the sum over $j\ge1$ in this range $O(N^Ce^{-c_\beta r})$.

For $k<\theta r$, no sharp low-rank estimate is required. The scalar Cauchy determinant and the uniformly regular remainder give the crude bound

$$
\max_{\vartheta_\perp}|J_k(t)|
\le k^{k/2}\delta^{-k}e^{C_\beta k^2},
\tag{10}
$$

with the evident convention at $k=0$. After (7), its logarithm is at most

$$
C_\beta\theta^2r^2+
\frac{\varepsilon}{\nu}\left(\theta+\frac1d\right)r^2
+O_\beta(N\log N).
\tag{11}
$$

Choose $\theta$ so that the first coefficient is less than $P_0/4$, and then decrease $\varepsilon$ so that the second coefficient is less than $P_0/4$. These low ranks are exponentially smaller on the $r^2$ scale. Therefore (3) proves

$$
\boxed{
\max_{\vartheta_\perp}|Q_r(t)-J_r(t)|
\le C_\beta N^C
e^{(r^2-1)P_0-c_\beta r},
\qquad \nu N\le r\le N.
}
\tag{12}
$$

The constants are independent of $\delta$ in (5). Taking a transverse Cauchy coefficient gives the precise polynomial interface

$$
\boxed{
|Q_{r,\mathbf q}(t)-J_{r,\mathbf q}(t)|
\le C_\beta N^C
\exp\left[(r^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q-c_\beta r\right].
}
\tag{13}
$$

Thus a polynomial-size signed lower bound for the three-dimensional saddle coefficient of $J_r$ transfers to $Q_r$ on the inward interval. Equation (13) itself is an error estimate, not a saddle lower bound. The latter and the polynomial transfer across the remaining distance $e^{-\varepsilon N}$ are the separate endpoint-amplitude argument.

## Regular scalar factor

Use the local root coordinate

$$
x=1-t^d,\qquad t=\zeta(1-x)^{1/d},
\qquad A_d(v)=-\frac1d\operatorname{Li}_2((-v)^d).
\tag{14}
$$

The exact scalar cycle logarithm is

$$
\log\Xi_0(v,t)=
\sum_{\ell\ge1}\frac{(-1)^{\ell-1}v^\ell}{\ell(1-t^\ell)}.
\tag{15}
$$

Its complete singular part at this root is $A_d(v)/x$. Define

$$
\Psi_d(v,x)=\exp\left(\log\Xi_0(v,t(x))-\frac{A_d(v)}x\right),
\qquad
\mathcal H_d(v,x)=\Psi_d(v,x)Q(v,t(x)).
\tag{16}
$$

Both series have coefficients holomorphic in $x$ at zero, and

$$
\boxed{\Xi(v,t(x))=e^{A_d(v)/x}\mathcal H_d(v,x).}
\tag{17}
$$

Thus $Q_r$ is the polynomial object in (4), whereas $\mathcal H_r=[v^r]\mathcal H_d$ is the actual retained functional entering the root residue. Their distinction is necessary.

At the root, with $u=(-v)^d$, direct summation of the nonresonant cycles and the constant terms of the resonant cycles gives

$$
\boxed{
\Psi_d(v,0)=
e^{\operatorname{Li}_2(u)/(2d)}
\prod_{a=0}^{d-1}(1+v\zeta^a)^{1/2-a/d}.
}
\tag{18}
$$

All powers are their formal expansions at $v=0$. This expression includes the regular part of every resonant vacuum cycle, not only the nonresonant cycles.

There is a useful uniform jet bound. For coefficients of rank at most $N$, take $|x|\le c_d/N$. If $d\nmid\ell$, then $1-t^\ell$ stays bounded away from zero. For $\ell=ad$,

$$
\frac1{1-(1-x)^a}-\frac1{ax}=O(1)
\tag{19}
$$

uniformly when $a|x|\le c_d$. Hence the coefficient of $v^\ell$ in $\log\Psi_d$ has modulus at most $C_d/\ell$. Comparison with $(1-v)^{-C_d}$, followed by Cauchy's estimate, proves

$$
\boxed{
|[v^j]\Psi_d(v,x)|\le C_d(j+1)^{C_d},\qquad
|[x^kv^j]\Psi_d(v,x)|
\le C_d(j+1)^{C_d}(C_dN)^k,
\quad j\le N.
}
\tag{20}
$$

In particular,

$$
\mathcal H_r(0)=Q_r(\zeta)
+\sum_{j=1}^r[v^j]\Psi_d(v,0)\,Q_{r-j}(\zeta).
\tag{21}
$$

Once the polynomial endpoint argument gives the sharp rank-pressure bounds for the $Q$ coefficients, every correction in (21) has a rank deficit and only a polynomial vacuum coefficient. Therefore the conversion to $\mathcal H_r(0)$ preserves the leading nonzero rank-$r$ amplitude. The jet bounds (20) likewise add only a polynomial cost per derivative. This conclusion uses the rank-pressure bounds; it does not follow from polynomiality alone.

## Complete residue

Define the positive combinatorial numbers

$$
C_{j,k}=\sum_{\substack{a_1+\cdots+a_k=j\\a_i\ge1}}
\prod_{i=1}^k a_i^{-2},\qquad 1\le k\le j.
\tag{22}
$$

Expanding the exponential in (17) yields the exact complete Laurent coefficient

$$
\boxed{
[x^{-1}]J_N(t(x))=
\sum_{j=1}^{\lfloor N/d\rfloor}\sum_{k=1}^{j}
\frac{(-1)^{dj+k}C_{j,k}}{d^kk!}
[x^{k-1}]\mathcal H_{N-dj}(x).
}
\tag{23}
$$

Here $j$ measures total rank deficit in units of $d$, while $k$ counts the singular cycles. The first terms are

$$
\frac{(-1)^{d-1}}d\mathcal H_{N-d}(0)
-\frac1{4d}\mathcal H_{N-2d}(0)
+\frac1{2d^2}\mathcal H'_{N-2d}(0)+\cdots.
\tag{24}
$$

Thus all analytic and nonresonant cycles have been resummed before the retained rank-$N-d$ term is isolated. Every remaining term has rank at most $N-2d$; it includes both longer single cycles and several cycles with derivative contamination.

For scalar charge $L$, put $\gamma_N=1+(L+b_N)/d$. The contribution of this root to a scalar coefficient is

$$
\boxed{
-\operatorname{Res}_{t=\zeta}
\left[t^{-L-1}I_{U(N)}(t)\,dt\right]
=\frac{\zeta^{-L-b_N}}d
\sum_{j,k}\frac{(-1)^{dj+k}C_{j,k}}{d^kk!}
[x^{k-1}]\left[(1-x)^{-\gamma_N}\mathcal H_{N-dj}(x)\right].
}
\tag{25}
$$

The summation range is that of (23). The first correction to the rank-$N-d$ term contains

$$
\left(\frac{\gamma_N}{2d^2}-\frac1{4d}\right)
\mathcal H_{N-2d}(0)
+\frac1{2d^2}\mathcal H'_{N-2d}(0).
\tag{26}
$$

For $L=O(N^2)$ this extraction multiplier is polynomial in $N$. The $SU(N)$ version inserts the analytic nonvanishing factor $I_{U(1)}(t)^{-1}$ inside the square brackets in (25). Near a fixed $\zeta\ne1$ this changes neither the rank deficit nor the polynomial jet cost, but its phase must be retained.

## Deficit versus derivative

Since $a_i^{-2}\le1$,

$$
C_{j,k}\le\binom{j-1}{k-1},\qquad
\sum_{k=1}^j\frac{C_{j,k}}{d^kk!\rho^{k-1}}
\le\frac1d\left(1+\frac1{d\rho}\right)^{j-1}.
\tag{27}
$$

Suppose, after the same transverse coefficient extraction as in the leading term, the regular functions in (25) are bounded on $|x|\le\rho_N=N^{-A}$ by the leading nonzero amplitude times

$$
N^C e^{-c(j-1)N},\qquad j\ge2.
\tag{28}
$$

Then Cauchy's estimate and (27) make the total relative correction at most

$$
N^C\frac{q_N}{1-q_N},\qquad
q_N=e^{-cN}\left(1+\frac1{d\rho_N}\right)
=e^{-cN+O(\log N)}.
\tag{29}
$$

Equivalently, polynomial Markov bounds with cost $N^{Ck}$ per Taylor coefficient give the same conclusion. The pressure loss is genuinely linear in $N$ per fixed deficit: for $j\ge2$,

$$
\bigl[(N-d)^2-(N-jd)^2\bigr]P_0
=d(j-1)\bigl[2N-d(j+1)\bigr]P_0
\ge d(j-1)(N-d)P_0.
\tag{30}
$$

Large total deficits retain an $N^2$ gap, which also absorbs the $e^{O(N\log N)}$ cost of all derivative orders. Therefore the complete fixed-root residue, rather than merely its marked one-cycle summand, is dominated by the retained rank-$N-d$ amplitude whenever the endpoint coefficient and jet bounds are supplied. Other roots and the scalar polynomial part remain separate contributions to the full coefficient problem.

## Central component

There is also an exact geometric interpretation of what regularization leaves unchanged. Let $C_r(t)$ denote the actual rank-$r$ compact clump integral with its fixed cutoff, in the $J_r$ normalization. Its scalar denominators stay separated near $\zeta\ne1$, so it is holomorphic there and has the source amplitude from source-amplitude.md. Write $J_r=C_r+J_r^{\rm ext}$, and put $p_a(x)=[v^{ad}]e^{-A_d(v)/x}$. Then

$$
\mathcal H_r(x)=C_r(t(x))+\mathcal E_r^{\rm ren}(x),
\qquad
\mathcal E_r^{\rm ren}
=J_r^{\rm ext}(t(x))+
\sum_{a\ge1}p_a(x)J_{r-ad}(t(x)).
\tag{31}
$$

The combined right-hand side defining $\mathcal E_r^{\rm ren}$ is holomorphic at zero; its summands need not be. The unchanged compact clump occurs with coefficient one. Formula (31) alone does not estimate the renormalized exterior, since its negative powers cancel only after combination. The inward polynomial argument above is an alternative to establishing that sharp exterior-current estimate directly. It never replaces the actual residue functional by an unresummed one-cycle term.

## Selected root

The endpoint amplitude and complex-disk lemma in scalar-endpoint-amplitude.md now supply the hypothesis needed for a nonzero complete contribution of the selected root. A direct version of the rank convolution makes this deduction shorter than estimating (25) term by term. The corresponding uniform-order algebra is recorded in [scalar-pole-rank.md](scalar-pole-rank.md); the argument here fixes $d$.

For the $SU(N)$ index, define

$$
\overline Q_r=I_{U(1)}^{-1}Q_r.
\tag{32}
$$

This normalization is applied before transverse extraction. Since $I_{U(1)}^{-1}=(1-t)e^{-R_1}$, each fixed-$H$ coefficient of the abelian inverse has scalar degree at most $2H+1$. For $r\ge1$, the vanishing $Q_{r,0}=0$ and (4) consequently give

$$
\deg_t\overline Q_{r,\mathbf q}\le(r+1)H-r+1.
\tag{33}
$$

The inward comparison (13) holds with $\overline Q_r$ and $t^{b_r}I_{SU(r)}$ in place of $Q_r$ and $J_r$. The abelian inverse is uniformly bounded on the transverse phase torus near the fixed root. Thus the same saddle and polynomial-transfer proof gives the endpoint lower bound for $\overline Q_{r,\mathbf q_r}$ directly. It is not inferred by dividing an already extracted $U(r)$ coefficient by the abelian value.

Fix a sufficiently large integer onset parameter $s$, and let $B=(s^3-s)/2$, which is an integer. Set

$$
r_*=N-d,\qquad
\mathbf q_N=\bigl((r_*^2-1)B,(r_*^2-1)B,0\bigr).
\tag{34}
$$

For every fixed $C_L$, uniformly for integers $|L|\le C_LN^2$, define the selected-root contribution

$$
\mathscr R_{N,\zeta}(L,\mathbf q_N)
=-\operatorname{Res}_{t=\zeta}
\left[t^{-L-1}[z^{q_{N,2}}w^{q_{N,3}}p^{q_{N,4}}]
I_{SU(N)}(t,z,w,p)\,dt\right].
\tag{35}
$$

Then the complete selected-root contribution obeys

$$
\boxed{
\mathscr R_{N,\zeta}(L,\mathbf q_N)
=\frac{\zeta^{-L-b_N+b_d}}{d^2}
\overline Q_{N-d,\mathbf q_N}(\zeta)
\left[1+O_\beta\!\left(e^{-c_\beta N+O_\beta(\log N)}\right)\right].
}
\tag{36}
$$

In particular it is nonzero for sufficiently large $N$, and

$$
\boxed{
|\mathscr R_{N,\zeta}(L,\mathbf q_N)|
\ge c_\beta N^{-2}
\exp\left[((N-d)^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q_N\right].
}
\tag{37}
$$

Here fixed factors such as $d^{-2}$ have been absorbed into $c_\beta$. The $U(N)$ statement is identical with $Q$ replacing $\overline Q$.

To prove (36), use the exact finite rank convolution

$$
I_{SU(N)}(t)
=\sum_{\ell=0}^N
\frac{t^{-b_N+b_\ell}\overline Q_{N-\ell}(t)}{(t;t)_\ell}.
\tag{38}
$$

Only $\ell\ge d$ can contribute a residue at $\zeta$. The term $\ell=d$ has a simple pole and gives exactly the displayed leading term in (36), since

$$
\prod_{j=1}^{d-1}(1-\zeta^j)=d.
\tag{39}
$$

For $\ell=kd+a$, $0\le a<d$, let $V_a=\prod_{j=1}^a(1-\zeta^j)$ and use the coordinate $x$ from (14). The cleared denominator

$$
D_\ell(x)=\frac{(t(x);t(x))_\ell}{x^k}
\tag{40}
$$

satisfies $D_\ell(0)=k!d^kV_a$. On a common disk $|x|\le\rho_N=N^{-A}$ with $A>K+6$, each factor varies relatively by $O_d(j\rho_N)$; the resonant cleared factors have the same bound. Therefore

$$
\left|\frac{D_\ell(x)}{k!d^kV_a}-1\right|
\le C_dN^2\rho_N=o(1),\qquad \ell\le N.
\tag{41}
$$

The complex endpoint disk lemma gives, for all $r\ge\nu N$, the coefficient bound

$$
\sup_{|x|\le\rho_N}|\overline Q_{r,\mathbf q_N}(t(x))|
\le C_\beta N^C
\exp\left[(r^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q_N\right].
\tag{42}
$$

The chosen disk is smaller than its allowed radius $cN^{-K-6}$. The scalar extraction factor $(1-x)^{-1-(L+b_N-b_\ell)/d}$ is bounded on it because $L=O(N^2)$ and $N^2\rho_N=o(1)$. Cauchy's estimate and (41) therefore bound the absolute contribution of the $\ell$th term of (38) by

$$
\frac{C_d\rho_N^{-(k-1)}}{k!d^{k+1}}
\sup_{|x|\le\rho_N}
|\overline Q_{N-\ell,\mathbf q_N}(t(x))|.
\tag{43}
$$

For $N-\ell\ge\nu N$, division by the endpoint lower bound at $r_*$ loses at most a polynomial in $N$, while its pressure difference is

$$
P_0\bigl[(N-d)^2-(N-\ell)^2\bigr]
=P_0(\ell-d)(2N-\ell-d)
\ge c_\beta N(\ell-d).
\tag{44}
$$

The derivative cost satisfies $k-1\le(\ell-d)/d$. Thus the sum of (43) over $\ell>d$ in this range is relatively $e^{-c_\beta N+O_\beta(\log N)}$.

For $r=N-\ell<\nu N$, the crude scalar determinant estimate gives an inward bound for $\overline Q_{r,\mathbf q_N}$ with logarithm at most

$$
C_\beta r^2+\varepsilon Nr+O_\beta(N\log N)
+\boldsymbol\beta_\perp\cdot\mathbf q_N.
\tag{45}
$$

The same polynomial disk lemma preserves this exponent. Choose $\nu$ and then $\varepsilon$ sufficiently small so that $C_\beta\nu^2+\varepsilon\nu<P_0/4$. These terms have a strict $N^2$ gap relative to (37). Their combined Cauchy cost is only $e^{O_\beta(N\log N)}$, so they remain negligible. This proves (36)–(37).

The result controls the full principal-part contribution of this one scalar root, with all its lower Laurent data combined. Distinct roots and the scalar polynomial part can still cancel it in the complete scalar coefficient. No full dressed coefficient lower bound is inferred from (36).
