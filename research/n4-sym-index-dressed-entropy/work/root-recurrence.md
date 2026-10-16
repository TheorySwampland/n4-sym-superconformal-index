# Fifth-root Toda recurrence

The one-mode sample determinant at the fifth scalar root satisfies an exact closed system of five cylindrical Toda equations. Expanding this system in rank gives a triangular sequence of inhomogeneous Bessel equations with only three spectral values, all real and nonnegative. These equations retain the complex phase in their forcing and give a finite differential system for studying the required large-field connection problem. They do not establish a positive large-rank lower bound.

The determinant and its root continuation are those of [fermion-root.md](fermion-root.md); the Gaussian reduction and the necessary field scale are in [root-gaussian-entropy.md](root-gaussian-entropy.md). The external input is the cylindrical Toda identity in Theorem I of [Cafasso and Ruzza, *Integrable equations associated with the finite-temperature deformation of the discrete Bessel point process*, arXiv:2207.01421](https://arxiv.org/abs/2207.01421). The conversion to the normalized rank determinant, its fifth-root closure, and the rank recurrence below are derived here.

## Definition

Let $t$ initially satisfy $0<t<1$, put $w=ab$, and define

$$
F_t(s,w)=\frac{\det(1+sD_tT(e^{au+b/u}))}{\Xi_0(s,t)},
\qquad
\Xi_0(s,t)=\prod_{n\ge0}(1+st^n).
\tag{1}
$$

Rotation of $u$ shows that the determinant depends on $a,b$ only through $w$. At the root $\zeta=e^{-2\pi i/5}$, write

$$
F(s,w)=\mathcal D_\zeta(s;au+b/u)
=1+\sum_{N\ge1}T_N(w)s^N.
\tag{2}
$$

The relative Fredholm determinant provides a locally uniform continuation from $t$ to $\zeta$ for $|s|<1$ and compact $w$ sets. Each $T_N$ is entire and $T_N(0)=0$ for $N\ge1$.

## Cylindric Plancherel conversion

Write

$$
W_t(\lambda;w)=\sum_{\mu\subset\lambda}t^{|\mu|}
w^{|\lambda|-|\mu|}
\left(\frac{\dim(\lambda/\mu)}{(|\lambda|-|\mu|)!}\right)^2.
$$

Cauchy–Binet applied to the triangular Toeplitz factors gives

$$
[s^N]\det(1+sD_tT(e^{au+b/u}))
=t^{N(N-1)/2}\sum_{\ell(\lambda)\le N}W_t(\lambda;w).
\tag{3}
$$

Transposition of both skew diagrams preserves their number of standard tableaux, so the restriction $\ell(\lambda)\le N$ can equivalently be replaced by $\lambda_1\le N$.

For real $w\ge0$, set

$$
L=\frac{\sqrt w}{1-t},\qquad
Z(t,w)=\sum_\lambda W_t(\lambda;w)
=\frac{e^{w/(1-t)}}{(t;t)_\infty}.
$$

The probability distribution proportional to $W_t$ is the cylindric Plancherel distribution appearing in equation (1.5) of Cafasso–Ruzza. Independently choose $C\in\mathbb Z$ with probability proportional to $t^{C^2/2}$, and let

$$
H_k(L)=\mathbb P(\lambda_1+C\le k),\qquad
\Theta(t)=\sum_{c\in\mathbb Z}t^{c^2/2}.
$$

Putting $N=k-C\ge0$ in this probability and using (3) yields the exact relation

$$
H_k(L)=\frac{t^{k^2/2}}{Z(t,w)\Theta(t)}
\Xi_0(s_k,t)F_t(s_k,w),
\qquad s_k=t^{1/2-k}.
\tag{4}
$$

The shifted Maya diagram has largest particle $\lambda_1+C-1/2$, so the source's gap threshold is precisely $k-1/2$. Its Toda identity becomes

$$
\left(\partial_L^2+L^{-1}\partial_L\right)\log H_k+4
=4\frac{H_{k+1}H_{k-1}}{H_k^2}.
\tag{5}
$$

To track the normalization, introduce $\mathcal L_w=w\partial_w^2+\partial_w$. Since $w=(1-t)^2L^2$, the differential operator in (5) is $4(1-t)^2\mathcal L_w$. The factor $Z$ subtracts $1/(1-t)$ from $\mathcal L_w\log F_t$. On the right of (5), the charge factors contribute $t$, and the vacuum products contribute

$$
\frac{\Xi_0(s/t,t)\Xi_0(st,t)}{\Xi_0(s,t)^2}
=\frac{1+s/t}{1+s}.
$$

Consequently

$$
\boxed{
(1-t)^2\mathcal L_w\log F_t(s,w)+t
=\frac{s+t}{s+1}
\frac{F_t(st,w)F_t(s/t,w)}{F_t(s,w)^2}.
}
\tag{6}
$$

Initially this has been proved at $s=s_k$. The sequence $s_k$ tends to zero as $k\to-\infty$, so the identity theorem extends the bilinear version of (6) to a neighborhood of $s=0$. Analytic continuation extends it in $t$ and $w$. Multiplication by $F_t(s,w)^2$ removes the divisions by its zeros. The locally uniform root limit then gives the root identity without requiring a probabilistic interpretation at complex $t$.

## Five-function system

Set

$$
f_j(w)=F(s\zeta^j,w),\qquad
A_j(s)=\frac{s\zeta^j+\zeta}{1+s\zeta^j},
\qquad j\in\mathbb Z/5\mathbb Z.
$$

Equation (6) closes on these five functions:

$$
\boxed{
(1-\zeta)^2\left[f_jf_j'+w(f_jf_j''-(f_j')^2)\right]
+\zeta f_j^2=A_j(s)f_{j+1}f_{j-1}.
}
\tag{7}
$$

Its regular initial condition is

$$
f_j(0)=1,\qquad
f_j'(0)=\frac{s\zeta^j}{(1-\zeta)(1+s\zeta^j)}.
\tag{8}
$$

The derivative follows from (7) itself and agrees with the direct first contraction in fermion-root.md. Thus the normalization includes both the correct vacuum subtraction and the correct source scale $L=\sqrt w/(1-t)$.

For a completely algebraic local prescription, put $\log f_j(w)=\sum_{n\ge1}g_{j,n}w^n$. In addition to (8), the recursion is

$$
g_{j,n+1}
=\frac{A_j(s)}{(1-\zeta)^2(n+1)^2}
[w^n]\exp\left\{\sum_{k=1}^n
(g_{j+1,k}+g_{j-1,k}-2g_{j,k})w^k\right\},\quad n\ge1.
\tag{9}
$$

This determines a unique analytic germ of the five logarithms. The bilinear system (7), rather than a fixed branch of their logarithms, is the identity to use through zeros. There is no Fourier-level cutoff in (7)–(9).

## Rank propagation and real spectrum

There is a second useful triangular form. Define entire functions $\ell_N$ by the formal rank expansion

$$
\log F(s,w)=\sum_{N\ge1}\ell_N(w)s^N.
\tag{10}
$$

For fixed $N$, this is a finite polynomial in $T_1,\ldots,T_N$, so it does not assume that $F$ has no zeros for all $s,w$. Write

$$
c_N=\zeta^N+\zeta^{-N}-2,\qquad
\lambda_N=\frac{\zeta c_N}{(1-\zeta)^2}
=\frac{\sin^2(\pi N/5)}{\sin^2(\pi/5)}.
$$

Taking the coefficient of $s^N$ in (6) gives

$$
\boxed{
(\mathcal L_w-\lambda_N)\ell_N(w)
=\frac{P_N(w)}{(1-\zeta)^2},\qquad
\ell_N(0)=0,
}
\tag{11}
$$

where the forcing uses only lower ranks:

$$
P_N(w)=[s^N]\frac{s+\zeta}{s+1}
\exp\left\{\sum_{k=1}^{N-1}c_k\ell_k(w)s^k\right\}.
\tag{12}
$$

In particular,

$$
\boxed{
\lambda_N=\begin{cases}
0,&N\equiv0\pmod5,\\
1,&N\equiv\pm1\pmod5,\\
(3+\sqrt5)/2,&N\equiv\pm2\pmod5.
\end{cases}
}
\tag{13}
$$

All three spectral values are real and nonnegative despite the complex root. The complex phase has been retained in the explicit forcing (12), rather than converted into an absolute bound. Terms $\ell_{5k}$ do not enter that forcing because $c_{5k}=0$; they are recovered by their own equation and reenter $F$ when its logarithm is exponentiated.

The analytic solution operator is explicit. If $g(w)=\sum_{k\ge0}g_kw^k$ and $(\mathcal L_w-\lambda)y=g$ with $y(0)=0$, then

$$
[w^n]y(w)=\frac1{(n!)^2}
\sum_{k=0}^{n-1}\lambda^{n-1-k}(k!)^2g_k,
\qquad n\ge1.
\tag{14}
$$

For $w>0$ and $\lambda>0$, it can also be written

$$
y(w)=2\int_0^w
\left[I_0(2\sqrt{\lambda w})K_0(2\sqrt{\lambda v})
-K_0(2\sqrt{\lambda w})I_0(2\sqrt{\lambda v})\right]g(v)\,dv.
\tag{15}
$$

For $\lambda=0$, the kernel is $\log(w/v)$. The kernels on the positive real interval are nonnegative; this alone does not make the complex forcing positive. The first case is

$$
(\mathcal L_w-1)\ell_1=\frac1{1-\zeta},\qquad
\ell_1=T_1=\frac{I_0(2\sqrt w)-1}{1-\zeta},
$$

which supplies an independent rank-one check.

## Gaussian propagation

Define the coefficientwise Gaussian transform

$$
\mathscr B f(\gamma)=\int_0^\infty e^{-x}f(\gamma x)\,dx,
\qquad
\mathscr B\!\left[\sum_{n\ge0}f_nw^n\right]
=\sum_{n\ge0}n!f_n\gamma^n.
$$

The sample bounds in root-gaussian-entropy.md show that $\ell_N$ and every finite lower-rank product used in $P_N$ have order at most one half in $w$, with a polynomial prefactor. Thus these integrals converge locally uniformly in $\gamma$ at each rank, and the coefficient manipulations are ordinary entire-function identities. Direct coefficient comparison gives

$$
\mathscr B(\mathcal L_w f)=\partial_\gamma\mathscr B f.
\tag{16}
$$

Put $L_N=\mathscr B\ell_N$. Equation (11) becomes

$$
(\partial_\gamma-\lambda_N)L_N(\gamma)
=\frac{\mathscr B P_N(\gamma)}{(1-\zeta)^2},\qquad
L_N(0)=0,
$$

or, equivalently,

$$
\boxed{
L_N(\gamma)=\frac{e^{\lambda_N\gamma}}{(1-\zeta)^2}
\int_0^\gamma e^{-\lambda_Nu}\mathscr B P_N(u)\,du.
}
\tag{17}
$$

The three real values in (13) therefore also give the exact linear propagation in coupling. The transform does not preserve ordinary products. If $A(\gamma)=\sum a_n\gamma^n$ and $B(\gamma)=\sum b_n\gamma^n$, define the product

$$
(A\star B)(\gamma)=\sum_{n\ge0}\gamma^n
\sum_{k=0}^n\binom nk a_kb_{n-k}.
\tag{18}
$$

Then $\mathscr B(fg)=(\mathscr B f)\star(\mathscr B g)$ for the functions here. Hence (12), with every multiplication replaced by $\star$, makes (17) a closed triangular prescription, and

$$
Q_N(\zeta;\gamma)=[s^N]\exp_\star\!\left(\sum_{k\ge1}L_k(\gamma)s^k\right).
\tag{19}
$$

At each rank this involves only finitely many products. Even the elementary example

$$
e^{a\gamma}\star e^{b\gamma}
=e^{(a+b)\gamma}I_0(2\gamma\sqrt{ab})
$$

shows why replacing $\star$ by ordinary multiplication would erase the scale relevant to entropy: for positive $a,b$, its exponential rate is $(\sqrt a+\sqrt b)^2$, not $a+b$. The first-order form preserves this amplification and all complex coefficients; it does not establish that the terms of largest size survive their sum.

## Conditional large-field branch

The product of the five coefficients telescopes:

$$
\prod_{j=0}^4A_j(s)
=\prod_{j=0}^4\zeta\frac{1+s\zeta^{j-1}}{1+s\zeta^j}=1.
\tag{20}
$$

Suppose, in a specified large-$w$ sector and for a fixed admissible $s$, that a solution has a common differentiable leading form

$$
f_j(w)=C_j(s)e^{\kappa w}w^\nu(1+o(1)),\qquad C_j(s)\ne0,
\tag{21}
$$

where the error and its derivatives are controlled so that $\mathcal L_w\log f_j\to\kappa$. Substitution in (7) and multiplication over $j$ imply

$$
\bigl((1-\zeta)^2\kappa+\zeta\bigr)^5=1,
\qquad
\boxed{\kappa_k=\frac{\zeta^k-\zeta}{(1-\zeta)^2},\quad k=0,\ldots,4.}
\tag{22}
$$

The five values, displayed numerically only to identify their geometry, are

$$
0,\qquad
\frac12\pm0.6881909602i,\qquad
\frac{3+\sqrt5}{4}\pm0.4253254042i.
\tag{23}
$$

This is a necessary spectral constraint under (21), not a proof that any particular branch is present, dominant, or free of cancellation. In particular the largest real parts occur as a conjugate pair, so a real-$w$ estimate still requires the relevant connection coefficients and oscillatory interference. The hypotheses in (21) can fail on transition sectors or where different exponential contributions compete.

## Entropy implication and gap

The exact Gaussian identity remains

$$
Q_N(\zeta;\gamma)=\int_0^\infty e^{-x}T_N(\gamma x)\,dx,
\qquad
T_N(w)=\frac1{2\pi i}\oint_{|s|=\rho<1}
F(s,w)\frac{ds}{s^{N+1}}.
\tag{24}
$$

The positive-rate problem requires $w$ of order $N^2$. Equations (7) and (11) retain all ranks on that scale and replace an infinite operator problem by a five-function connection problem, or by a triangular sequence with explicit Bessel resolvents. They are therefore usable for phase analysis without truncating the field degree or bounding the integrand in absolute value.

There is still a decisive distinction between a large-$w$ asymptotic at fixed $s$ and a large-rank asymptotic of (24). The latter needs an expansion uniform on a rank-extraction contour, with its connection coefficients and error controlled strongly enough to survive that contour integral, followed by the radial Gaussian integral. A fixed-$s$ exponential whose prefactor is analytic across the relevant region can give much smaller high-rank coefficients than its pointwise size suggests. Consequently the numbers in (23) cannot be read as entropy rates for $T_N$ or $Q_N$.

The benchmark coupling $\gamma\simeq3.426135948-1.415266519i$ remains outside the established zero-rate region. No connection formula with the required contour uniformity has been obtained here. The recurrence gives an exact narrower target: identify the sectorial connection data of the regular solution (8) of the five-function system, and control the $s$-coefficient extraction when $w=N^2u$. General real-form Toda asymptotic results cannot be applied without checking their reality, global regularity, and boundary assumptions for this complex solution. Higher physical modes and charge localization would still require separate estimates after solving this one-mode problem.

## Positive-coefficient form and cone obstruction

The real spectrum in (13) suggests trying to propagate a positivity cone through (11). The following exact reformulation identifies what that strategy would have to overcome. Put

$$
d=1-\zeta,\qquad a=|d|^2=\frac{5-\sqrt5}{2},\qquad
q=1-\zeta^{-1}=\overline d,\qquad
H(r,w)=-d\log F(-r,w).
$$

Let $\mathcal K$ multiply the coefficient of $r^N$ by $\lambda_N$. Since $d^2=-a\zeta$ and $a/d=q$, equation (6) is equivalent to

$$
\boxed{
\mathcal L_w H
=\frac{e^{q\mathcal K H}-1}{q}
+\frac r{1-r}e^{q\mathcal K H}.
}
\tag{25}
$$

The quotient in (25) is expanded regularly at $q=0$. Temporarily regard $q$ as a formal variable while holding the real sequence $\lambda_N$ fixed. Writing $H(r,w)=\sum_{N\ge1}H_N(w)r^N$, the positive Green kernels in (15) imply inductively

$$
\boxed{
H_N(w)=\sum_{k=0}^{N-1}q^k A_{N,k}(w),
\qquad A_{N,k}(w)>0\quad(w>0).
}
\tag{26}
$$

Each $A_{N,k}$ is entire with nonnegative Taylor coefficients. Indeed, isolate the linear term $\mathcal K H$ in (25); every remaining formal coefficient has a nonnegative multiplier, and (14) preserves nonnegative Taylor coefficients. Rank counting bounds the degree by $N-1$. Strict positivity for every $0\le k\le N-1$ follows already from the term with $r^{N-k}$ in $r/(1-r)$ and $k$ copies of the rank-one coefficient in the exponential. Here $H_1=I_0(2\sqrt w)-1$ and $\lambda_1=1$.

This is positivity in a formal polynomial ring, not positivity at the physical complex value. In fact $\arg q=-3\pi/10$. The rays $1,q,q^2,q^3,q^4$ cannot all be contained in any closed half-plane through zero. Thus no proper real convex cone can contain all the individual positive terms in (26). Equivalently, multiplication by $q$ cannot preserve a pointed cone containing a positive real vector: $q^{10}$ is negative real. In the real basis $1,q$, the relation $q^2=aq-a$ gives the multiplication matrix

$$
\begin{pmatrix}0&-a\\1&a\end{pmatrix},
$$

whose negative entry records the same obstruction to a componentwise positive recursion.

There is also an obstruction for the actual cumulants, not just their individual polynomial terms. For each fixed $N\ge2$,

$$
\lim_{w\to+\infty}\frac{\log A_{N,N-1}(w)}{2\sqrt w}=N,
\qquad
\limsup_{w\to+\infty}\frac{\log A_{N,k}(w)}{2\sqrt w}
\le N-\delta\quad(k\le N-2),
\quad \delta=2-\frac{1+\sqrt5}{2}>0.
\tag{27}
$$

Here is a direct finite-rank proof. The positive resolvent of $\mathcal L_w-\lambda_N$ takes an input of exponential rate $b$ in the variable $2\sqrt w$ to an output of rate at most $\max(b,\sqrt{\lambda_N})$. This follows either from (15) and the elementary large-argument Bessel bounds or by comparison with an exponential times a sufficiently large power of $1+w$. Iterating the positive recursion, a coefficient of degree $k$ can have a rate no larger than a sum $\sum_{i=1}^m\sqrt{\lambda_{n_i}}$ with $m\le k+1$ and $\sum_i n_i\le N$. Since $\sqrt{\lambda_1}=1$ and $n-\sqrt{\lambda_n}\ge\delta$ for every $n\ge2$, such a sum is at most $N-\delta$ when $k\le N-2$. The highest coefficient is bounded above by rate $N$ and is forced from below by the positive term $H_1^N/N!$ in the first exponential of (25). Integrating that term over any fixed-width interval in $\sqrt w$ near the upper endpoint in (15) gives rate at least $N$. This proves (27).

Consequently the actual fixed-rank cumulants cycle through these phases:

$$
\boxed{
\lim_{w\to+\infty}\frac{H_N(w)}{|H_N(w)|}
=\left(\frac q{|q|}\right)^{N-1}.
}
\tag{28}
$$

Already $N=1,\ldots,5$ rule out a common proper convex cone for all $H_N(w)$ on the positive $w$ axis. The positive Gaussian transform preserves the strict dominance in (27) at each fixed rank: its highest component has large-positive-$\gamma$ exponential rate $N^2$, while the other components have rate at most $(N-\delta)^2$. Thus the same phase cycling also occurs for $\mathscr B H_N$ as $\gamma\to+\infty$ at fixed $N$. These are limits used to disprove a uniform cone argument; their constants are not uniform in $N$ and they give no fixed-coupling large-rank lower bound.

Exponentiating the cumulants introduces further cancellation even before this phase cycle is complete. For example, with $C_N=\sum_{j=1}^{N-1}\cos(2\pi j/5)$, equation (25) gives the exact sample expansion

$$
(-1)^{N-1}d\,T_N(w)
=w+\left(\frac{\lambda_N}{4}-\frac{q}{2a}C_N\right)w^2+O(w^3).
\tag{29}
$$

For $N=2$ the coefficient of $q$ here is negative, whereas for $N=5$ it is positive. Hence the positive-polynomial property (26) itself does not transfer from cumulants to rank coefficients. The cone route therefore stops at a specific structural obstruction, rather than at an unexamined appeal to complex phases. A lower bound would have to exploit more detailed cancellation identities or a contour-dependent sector estimate; real Green kernels and cyclotomic component positivity alone do not supply it.
