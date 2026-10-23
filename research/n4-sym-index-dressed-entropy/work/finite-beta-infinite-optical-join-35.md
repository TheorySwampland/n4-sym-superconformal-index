# Infinite optical join with bounded discrepancy

Date: 2026-10-23. The infinite lattice equation below admits a logarithmically growing, purely imaginary solution for every real forcing with a bounded discrete primitive. Its strain has exactly the sharp constant from [the discrete difference kernel](finite-beta-discrete-difference-kernel-28.md). In particular, two zero-mean periodic color words on opposite half-lines can differ without creating an obstruction to this linear optical equation. The deduction awaits separate independent review.

## Statement

For sequences on $\mathbb Z$, use

$$
(EV)_j=V_{j+1},\qquad \Delta=E-I,\qquad
(AV)_j=2\sum_{n\ne0}\frac{V_j-V_{j-n}}{n^2}.
\tag{1}
$$

The Fourier symbol of $A$ on $[-\pi,\pi]$ is

$$
a(\theta)=2\pi|\theta|-\theta^2.
\tag{2}
$$

Suppose $R$ is bounded and real, and put $c=\Delta R$. There exists $V:\mathbb Z\to i\mathbb R$ such that

$$
\boxed{
AV=2\pi i c,\qquad V_0=0,\qquad
\|\Delta V\|_\infty\le\pi\mathfrak c\,\operatorname{osc}R,
}
\tag{3}
$$

where $\mathfrak c=0.49397185\ldots<0.494$ is the constant of the linked note. The sum in (1) is absolutely convergent at every $j$. Moreover,

$$
\boxed{
|V_j|\le4\pi\,\operatorname{osc}R\,G_{|j|}
=O\!\left(\operatorname{osc}R\log(2+|j|)\right),
}
\tag{4}
$$

where

$$
G_j=\frac1{2\pi}\int_{-\pi}^{\pi}
\frac{1-\cos(j\theta)}{2\pi|\theta|-\theta^2}\,d\theta.
\tag{5}
$$

No periodicity assumption is needed for this statement.

## Potential

For an integer $j$, splitting the denominator and reflecting the second half of the integral gives the exact identity

$$
G_j=\frac1{2\pi^2}\int_0^{2\pi}
\frac{1-\cos(j\theta)}{\theta}\,d\theta.
\tag{6}
$$

Thus $G$ is even, $G_0=0$, and

$$
G_j=\frac{\log|j|}{2\pi^2}+O(1)
\qquad (|j|\longrightarrow\infty).
\tag{7}
$$

For example, (7) follows by substituting $x=|j|\theta$, separating the integral at $x=1$, and integrating $\cos x/x$ by parts on the remaining interval.

Write $D=\Delta G$. Differentiating the real-argument version of (6) and then integrating from $n$ to $n+1$ gives, for $n\ge0$,

$$
D_n=\frac1{2\pi^2}\int_0^1
\frac{1-\cos(2\pi u)}{n+u}\,du>0,
\tag{8}
$$

with the integrable value at $n=0$. Consequently $D_n$ decreases strictly to zero on the nonnegative integers,

$$
D_{-n-1}=-D_n,\qquad
D_n=O((1+|n|)^{-1}),
\tag{9}
$$

and

$$
D_{n+1}-D_n
=-\frac1{2\pi^2}\int_0^1
\frac{1-\cos(2\pi u)}{(n+u)(n+1+u)}\,du
\quad(n\ge0).
\tag{10}
$$

The last expression is $O(n^{-2})$ away from the origin.

The potential has the sign

$$
\boxed{AG=-\delta_0.}
\tag{11}
$$

To verify this directly, the lattice sum is absolutely convergent by (7). For its integral representation, the bound

$$
|\cos((j-n)\theta)-\cos(j\theta)|
\le (1-\cos((j-n)\theta))+(1-\cos(j\theta))
$$

makes the sum of absolute integrals finite, since $\sum_{n\ne0}\log(2+|n|)/n^2<\infty$. Interchanging the sum and integral is therefore justified. The symmetric sine contribution vanishes, while the cosine contribution is $-a(\theta)\cos(j\theta)$, giving (11).

## Difference kernel

Let

$$
b_n=D_n-D_{n-1}.
\tag{12}
$$

Equations (8)–(10) imply

$$
b_0=2G_1>0,\qquad b_n<0\ (n\ne0),\qquad
b_{-n}=b_n,\qquad b_n=O((1+n^2)^{-1}),\qquad
\sum_n b_n=0.
\tag{13}
$$

Equivalently, $b$ is the Fourier coefficient sequence of

$$
\frac{4\sin^2(\theta/2)}{a(\theta)}
=q\!\left(\frac{\theta}{2\pi}\right),
\tag{14}
$$

where the right side uses the periodic version of $q$ from the linked note. In particular,

$$
\|b\|_{\ell^1}=2b_0=4G_1
=\frac2{\pi^2}\int_0^{2\pi}\frac{1-\cos\theta}{\theta}\,d\theta
=\mathfrak c.
\tag{15}
$$

Also $\Delta D=Eb$. The two-difference kernel therefore has exactly the same normalization as the large-rank limit in that note.

A further exact identity controls the growth of the potential solution:

$$
\boxed{
\sum_{n\in\mathbb Z}|D_{n+j}-D_n|=4G_{|j|}.
}
\tag{16}
$$

For $j>0$, the difference $D_{n+j}-D_n$ is positive precisely when $-j\le n\le-1$, and is negative outside that interval. Its sum is zero: it is the sum of $j$ translates of the absolutely summable zero-sum kernel $b$. Its positive mass is

$$
\sum_{n=-j}^{-1}(D_{n+j}-D_n)
=\sum_{m=0}^{j-1}D_m-\sum_{n=-j}^{-1}D_n
=2G_j.
$$

This proves (16); negative $j$ follows by translation.

## Construction and force identity

Define

$$
\boxed{
V_j=-2\pi i\sum_{k\in\mathbb Z}
\left[D_{j-k}-D_{-k}\right]R_k.
}
\tag{17}
$$

The sum is absolutely convergent by (16), and $V_0=0$. The kernel in (17) has sum zero. Centering $R$ at the midpoint of its range and applying (16) proves (4).

Taking one difference in (17) is legitimate because the resulting kernel is in $\ell^1$, and gives

$$
\Delta V=-2\pi i\,E(b*R).
\tag{18}
$$

Centering $R$ again and using (15) gives the strain estimate in (3). Since $G,D,R$ are real, $V$ is purely imaginary.

It remains to verify the force equation without a distributional convention. Equation (4) already makes the sum defining $AV_j$ absolutely convergent. To exchange this sum with (17), use

$$
\sum_{n\ne0}\frac2{n^2}
\sum_k|D_{j-k}-D_{j-n-k}|
=8\sum_{n\ne0}\frac{G_{|n|}}{n^2}<\infty.
\tag{19}
$$

Thus Fubini applies after multiplication by bounded $R$. Equation (11) and commutation with the finite difference give $AD=-\Delta\delta_0$, hence

$$
AV=-2\pi i\,(AD)*R
=2\pi i\,(\Delta\delta_0)*R
=2\pi i\,\Delta R.
\tag{20}
$$

This proves all assertions of (3)–(4).

## Original forcing representation

The proposed potential formula is also correct:

$$
\boxed{
V_j=-2\pi i\sum_{k\in\mathbb Z}
\left[G_{j-k}-G_{-k}\right]c_k.
}
\tag{21}
$$

For each fixed $j$, the bracket tends to zero as $k\to\pm\infty$, with size $O_j((1+|k|)^{-1})$. Its backward difference in $k$ is exactly $D_{j-k}-D_{-k}$ and is absolutely summable by (16). Summation by parts with $c_k=R_{k+1}-R_k$ therefore proves convergence separately at both tails and reduces (21) to (17). There is no additional seam delta function or constant force. The original sum need not be absolutely convergent term by term.

Suppose now that $c_j$ is periodic and has zero mean separately for $j\ge0$ and $j<0$. The periods and the words may differ. Set $R_0=0$ and define $R_{j+1}-R_j=c_j$ recursively in both directions. Each complete period has zero sum, so $R$ is bounded. The construction above applies directly. Grouping (21) by complete periods on each tail also gives an absolutely convergent series of blocks, since each block cancels the $O_j(|k|^{-1})$ leading term and leaves $O_j(|k|^{-2})$.

Thus a mismatch of zero-mean periodic optical forcings can be joined with logarithmic displacement and bounded strain. This supplies the infinite linear optical correction only; a finite-rank nonlinear correction, its physical divisor guard, and its compatibility with the collective quantile equation remain separate questions.
