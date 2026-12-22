# The first string correction as a compact frequency transform

Use the temperature and source conventions of [the earlier exact first variation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/current-monodromy-variation.md), based on [Waeber and Schäfer v3](https://arxiv.org/abs/1804.01912v3). In this note the input is the **formal** coupled-equation correction and its source-preserving reduction in that work. No claim of a convergent expansion in the physical strip is made.

Write $A=\pi^3/12$, $\nu=2\pi w$ and $\gamma=\zeta(3)/(8\lambda^{3/2})$. For the two-sided response with Fourier measure $f(\nu)d\nu/(2\pi)$ expand the reciprocal formally as
$$
 E(\nu)=1/f(\nu)=
 \frac{\cosh(\nu/2)-\cos(\nu/2)}{A\nu^2}
       +\gamma E_1(\nu)+O(\gamma^2).
$$
The first coefficient is real even entire with the estimates, for real $x\to+\infty$,
$$
 \boxed{\displaystyle
 E_1(x)=D x^2\cos(x/2)+O(x),\qquad
 E_1(ix)=-\tfrac12 D x^2 e^{x/2}[1+O(x^{-1})],\quad
 D=\frac{195\sqrt3}{8\pi^6}.}
 \tag{1}
$$
In particular its Fourier transform is supported in $[-1/2,1/2]$ and meets both endpoints. The spectral correction on the real axis was calculated previously. The imaginary direction and the assertion on the full support bound use an additional monodromy argument.

## Trace normalization

Let $M_{\rm b}$ be positive boundary monodromy in the $u$ coordinate of the earlier calculation and $M_+$ positive horizon monodromy. With the same based loops and normalization put $T_\gamma=\operatorname{tr}(M_{\rm b} M_+)$. For the ingoing complex response with imaginary part $I_\gamma$, the boundary logarithm and the two horizon eigenvalues give
$$
 T_\gamma=2\cosh\pi w-\frac{2\pi w^2\sinh\pi w}{I_\gamma},
 \qquad f_\gamma=\frac{4\pi A I_\gamma}{\sinh\pi w}.
$$
These are through first order. In particular
$$
 T_0=2\cos\pi w,\qquad E_1(2\pi w)=-\frac{T_1(w)}{8\pi^2 A w^2}.
 \tag{2}
$$
The trace coefficient is entire in $w^2$: compute the fundamental matrix along a fixed compact contour avoiding the singular points, in initial data coordinates, using analytic dependence for the linear equation. At $w=0$ the reduced equation consists of the second and first derivatives only. It has the constant solution and determinant-one monodromy around the pair of points through first order, hence $T_1(0)=0$. Thus (2) is removable. Both traces have finite exponential type in $w$. For $|w|\ge1$ rescale the derivative coordinate by $1/w$ on the compact contour. The first-order system matrix and its variation are bounded by $C|w|$. The triangular system for the flow and its variation gives the assertion by Gronwall. The trace is unchanged by the constant basis rescaling.

The first asymptotic in (1) follows from $E_1=-f_1/f_0^2$ and Eq. (9) of [the earlier variation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/current-monodromy-variation.md#singular-first-perturbative-coefficient). Real-axis asymptotics by themselves cannot be substituted at imaginary frequency.

## A complementary pair of loops

Use $y=1/u$ near the classical singularity. At $\gamma=0$ the point $y=0$ is ordinary, and its first monodromy variation is $2\pi i K(w)$ in the ordinary value and derivative basis, with
$$
 K=\begin{pmatrix}-195w^4/4&1000w^2/3\\-125w^2&195w^4/4\end{pmatrix}.
$$
The trace of the boundary and positive horizon pair equals that of the complementary pair $y=0,-1$ by the sphere loop relation and determinant one. Take the short connector between the latter two points. The trace at $-1$ alone has zero first variation at fixed temperature. Thus
$$
 T_1(w)=2\pi i\operatorname{tr}(K(w)M_-^{(0)}(w)),
$$
where $M_-^{(0)}$ uses classical initial data at $y=0$. The unperturbed equation
$$
 B''-\frac{2y}{1-y^2} B' + w^2\frac{y}{(1-y^2)^2}B=0
$$
is invariant under $y\mapsto-y,\ w\mapsto iw$. The corresponding initial-data transformation is $J=\operatorname{diag}(1,-1)$ and $K(iw)=J K(w)J$. Consequently for **real** $w>0$,
$$
 T_1(iw)=2\pi i\operatorname{tr}(K(w)M_+^{(0)}(w)).
$$

Use the below-horizon classical data $(a,b)$ of [Eqs. (5)–(7) there](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/current-monodromy-variation.md#explicit-classical-connection-data). The two eigendirections of $M_+^{(0)}$ are the columns $(a,b)^t$ and $(\bar a,\bar b)^t$ with eigenvalues $e^{\pi w},e^{-\pi w}$. Their determinant is $-2i e^{\pi w}I_0$. If $K_{11}=k,K_{12}=l,K_{21}=m$, set
$$
 Q=l|b|^2-m|a|^2+2k\Re(a\bar b).
$$
Taking the first diagonal entry of $K$ in this eigenbasis gives $Q/(-2i e^{\pi w}I_0)$, and the second is its negative. Hence
$$
 T_1(iw)=
 -\frac{2(\cosh\pi w-\cos\pi w)}{w^2}e^{-\pi w}Q .
$$
The real-axis endpoint estimate gives $Q=(65\pi\sqrt3/2)w^6 e^{\pi w}[1+O(w^{-1})]$. Substitution in (2) proves the second part of (1).

## Support and its limitation

By the quadrant maximum principle as in [the inverse test](inverse.md#a-directional-obstruction), or by applying it to $E_1(z)e^{iz/2}/(z+i)^2$ on the upper quadrants and reflecting, one has
$$
 |E_1(z)|\le C(1+|z|)^2 e^{|\Im z|/2}.
$$
Thus [Paley–Wiener–Schwartz](https://math.mit.edu/~rbm/Problems4.pdf) gives the stated support. In the convention (2) of [the inverse test](inverse.md#form-of-the-input), the leading term on the real axis contributes $-D(\delta''_{1/2}+\delta''_{-1/2})/2$. The remaining transform paired against a fixed smooth bump rescaled about either endpoint to width $\epsilon$ is $O(\epsilon^{-1})$ by the $O(1+|x|)$ bound and Fourier scaling. It cannot cancel the leading $\epsilon^{-2}$ for a bump with nonzero second derivative at its center.

Thus the formal inverse response has a sharp endpoint change. No conclusion about the exact endpoint at any finite coupling follows just by retaining $\gamma E_1$. In particular the argument does not control arbitrarily high frequencies at fixed $\lambda$. The [optical contour result](optical.md) gives a separate all-frequency implication under a local equation hypothesis.
