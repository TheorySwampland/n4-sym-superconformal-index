# Exponential norm of the physical finite heat functional

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. At the actual complex first-mode coupling, the complete heat functional has an exponentially large norm even on balanced polynomials of degree only $24N^2$, strictly inside the retained range $d<72N^2$. The test polynomials have supremum norm below two, their Bessel seeds obey the usual rank-uniform Gaussian envelope on the entire complex plane, and their values at the origin stay away from zero as rank grows. Nevertheless their physical heat periods have lower quadratic-rank growth at least $0.471444\ldots$.

This is a concrete obstruction to obtaining a signed endpoint estimate from the small Bessel-module dimension and a generic seed norm. The test polynomial is not the actual higher-mode bath polynomial. No lower bound for the actual index, its finite bath operator, or its probe zeros is inferred. The proof is analytic and uses no new computation or certificate rerun.

## Actual coupling and finite class

Write the physical first coefficient as

$$
g_*=a+i\beta,
\qquad
a=2.885777491936454854\ldots,
\qquad
\beta=6.485674099511634269\ldots.
\tag{1}
$$

The [existing physical enclosure](one-nome-first-trace-nonlinear-tail-42.json) implies $a>1$ and $0<\beta<13/2$. Put $X(U)=|\operatorname{Tr}U|^2$, so $0\le X\le N^2$ on $U(N)$, and define the physical heat functional

$$
\mathcal L_{N,g_*}(P)=\int_{U(N)}P(U)e^{g_*X(U)}\,dU.
\tag{2}
$$

Haar measure has mass one. Let $\mathscr P_{N,K}$ be the space of balanced Laurent polynomial insertions admitting Schur pairs of equal degree at most $K$. It contains every polynomial in $X$ of degree at most $K$, because $X^j=p_1^jp_{-1}^j$ has degree $j$ in each species. Equip this space with $\|P\|_\infty=\sup_{U(N)}|P(U)|$.

The corresponding positive first-mode integral is

$$
Z_N^+(a)=\int_{U(N)}e^{aX(U)}\,dU>0.
\tag{3}
$$

The triangle inequality always gives $\|\mathcal L_{N,g_*}\|\le Z_N^+(a)$ in this supremum norm. The point below is that the finite polynomial class already nearly attains that bound, despite the large imaginary part of $g_*$.

## A bounded polynomial that retains the phase compensation

Take

$$
K_N=24N^2,
\qquad
P_N(U)=\sum_{j=0}^{K_N}\frac{[-i\beta X(U)]^j}{j!}.
\tag{4}
$$

This has degree $24N^2<72N^2$. The integral remainder for the real-variable Taylor expansion of $t\mapsto e^{-i\beta Xt}$ gives

$$
e^{-i\beta X}-P_N(X)
=\frac{(-i\beta X)^{K_N+1}}{K_N!}
\int_0^1(1-t)^{K_N}e^{-it\beta X}\,dt.
$$

The exponential inside this integral has modulus one. Hence there is no extraneous factor $e^{\beta X}$:

$$
\sup_{0\le X\le N^2}|e^{-i\beta X}-P_N(X)|
\le\frac{(\beta N^2)^{K_N+1}}{(K_N+1)!}.
\tag{5}
$$

Use $n!\ge(n/e)^n$, $e<11/4$, and $\beta<13/2$. Since $K_N+1>24N^2$,

$$
\frac{e\beta N^2}{K_N+1}
<\frac{143}{192}<\frac34.
$$

Consequently

$$
\boxed{
\sup_{U(N)}|P_N-e^{-i\beta X}|\le\epsilon_N,
\qquad
\epsilon_N:=\left(\frac34\right)^{24N^2+1}<e^{-6N^2},
\qquad
\|P_N\|_\infty\le1+\epsilon_N<2.
}
\tag{6}
$$

The last exponential bound uses $\log(4/3)>1/4$, obtained by integrating $1/t>3/4$ on $1<t<4/3$. The factorial bound follows by integrating $\log t$ from $1$ to $n$, and $e<11/4$ follows from its positive series. Thus every constant in (6) has an elementary certificate.

Multiplying (6) by the physical exponential and integrating preserves the actual first-mode phase before estimating the remainder:

$$
\boxed{
|\mathcal L_{N,g_*}(P_N)-Z_N^+(a)|
\le\epsilon_N Z_N^+(a).
}
\tag{7}
$$

Normalize $P_N$ by $1+\epsilon_N$. Equations (3), (6), and (7) prove the two-sided finite-rank statement

$$
\boxed{
\frac{1-\epsilon_N}{1+\epsilon_N}Z_N^+(a)
\le
\|\mathcal L_{N,g_*}\|_{\mathscr P_{N,24N^2},\,\infty}
\le Z_N^+(a).
}
\tag{8}
$$

The same lower bound holds for every larger balanced class containing it, including degree at most $72N^2-1$. Thus the operator norm on the retained degree scale has the same quadratic-rank logarithmic rate as the positive first-mode model. High oscillation of $e^{i\beta X}$ does not reduce this generic norm.

## Strict positive growth rate

The elementary one-cosine trial from [the physical trace estimate](one-nome-first-trace-nonlinear-tail-42.md), equations (20)--(21), also applies to $Z_N^+(a)$. For $0<r<1/2$, the strictly positive circle density

$$
d\rho_r(\theta)=\frac{1+2r\cos\theta}{2\pi}\,d\theta
$$

has first moment $r$, all higher moments zero, and circular logarithmic energy $r^2$. Its first-mode action minus Haar energy is $(a-1)r^2$. Restricting the Weyl integral to small neighborhoods of its quantile configurations gives

$$
\liminf_{N\to\infty}\frac1{N^2}\log Z_N^+(a)
\ge(a-1)r^2.
$$

The neighborhood volume and the normalization $1/N!$ cost only $O(N\log N)$ in the logarithm; the Riemann-sum energy converges to the displayed finite circular energy. Sending $r\uparrow1/2$ and applying (8) yields

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\|\mathcal L_{N,g_*}\|_{\mathscr P_{N,24N^2},\,\infty}
\ge\frac{a-1}{4}
=0.471444372984113713\ldots>0.
}
\tag{9}
$$

This lower bound concerns the generic physical heat functional on a specified finite class. It is not a lower bound on its value at the actual bath insertion.

## The same obstruction inside the Bessel module

Let

$$
H_{P_N}(s)=\int P_N(U)I_0(2\sqrt s\,|\operatorname{Tr}U|)\,dU.
\tag{10}
$$

By the [finite module theorem](finite-native-bessel-module-44.md), this seed lies in the same $(N+1)$-component Bessel system as the retained physical bath seed. Its Laurent output degree is governed by $D=24N^2$, which is smaller than the retained bath-degree bound.

The entire complex-plane Gaussian envelope also holds with a constant below two:

$$
\boxed{
|H_{P_N}(s)|\le(1+\epsilon_N)e^{h(s)},
\qquad h(s)=\frac{|s|+\operatorname{Re}s}{2}.
}
\tag{11}
$$

To prove this, central rotation invariance permits the linear-source form

$$
H_{P_N}(s)=\int P_N(U)
e^{\sqrt s(p_1+p_{-1})}\,dU.
$$

For real $t$, exact Haar moments give $\mathbb E|p_1|^{2k}\le k!$, so

$$
\mathbb E e^{t(p_1+p_{-1})}
=\sum_{k\ge0}\frac{t^{2k}}{(k!)^2}
\mathbb E|p_1|^{2k}\le e^{t^2}.
$$

Taking $t=\operatorname{Re}\sqrt s$ and using (6) proves (11). Thus the test seed has a rank-independent weighted supremum norm on the entire $s$ plane, not merely on one auxiliary ray.

The complete physical period is nevertheless

$$
\mathcal L_{N,g_*}(P_N)
=\frac{e^{i\phi}}{g_*}\int_0^\infty
e^{-e^{i\phi}t/g_*}H_{P_N}(e^{i\phi}t)\,dt,
\qquad\phi=\frac{5\pi}{6},
\tag{12}
$$

and has the positive lower rate (9) by (7). Therefore any bound for this finite-module period based solely on the dimension $N+1$, the retained degree bound, and an envelope of the form (11) must allow exponential growth on the $N^2$ scale. The failure is realized by explicit finite polynomials; it is not only the nonintegrability of an overly large majorant.

The seed also has a nonzero stable normalization. Exact Haar moments satisfy $\mathbb E X^k=k!$ when $N\ge k$, and $\mathbb E X^k\le k!$ for all ranks. Consequently $\mathbb E e^{zX}\to(1-z)^{-1}$ locally uniformly on $\operatorname{Re}z<1$: the series proves convergence for $|z|<1$, while the bound $|\mathbb E e^{zX}|\le[1-(\operatorname{Re}z)_+]^{-1}$ gives the analytic continuation by normal-family uniqueness. For negative real part this bound is simply one; for nonnegative real part it follows from the moment inequality. Equation (6) then implies

$$
\boxed{
H_{P_N}(0)\longrightarrow\frac1{1+i\beta}\ne0.
}
\tag{13}
$$

Thus the obstruction persists even after requiring a nonvanishing rank-uniform seed value at the origin and normalizing it to one. The endpoint exponential rate is unchanged by that fixed normalization.

## Scope for the actual retained bath

The actual retained insertion $\widetilde P_N$ is built from canonical higher-mode blocks with no first-mode cycle in their defining partitions. The polynomial $P_N$ in (4) instead uses powers of $|p_1|^2$ explicitly. It belongs to the balanced degree class and its Bessel module, but it has not been identified with, or bounded relative to, $\widetilde P_N$.

Accordingly, (8)--(13) do not prove growth of $\widetilde{\mathcal Y}_N(g_*,0)$ and do not decide its zeros. They exclude a particular shortcut: a generic endpoint operator-norm estimate cannot turn the existing finite-module and seed-envelope control into a small physical period. A successful signed estimate must use additional structure of the actual higher-mode coefficient matrix, or a contour argument that retains that structure. That source-dependent estimate remains the missing step.
