# A two-way test using the inverse frequency response

This criterion uses a real high-frequency decomposition of the **inverse** two-sided spectrum. It isolates the first correction to the leading exponential without assuming a quasinormal-mode sum or estimating its residues. For entire remainders of small real exponential type, a pure imaginary frequency growth rate alone can certify a negative answer. The required high-frequency conditions for the exact finite-coupling current are not known.

## Form of the input

Write $C(z)=\int_{\mathbb R} e^{-i\nu z} f(\nu)d\nu/(2\pi)$ using the even positive two-sided spectrum of [the problem](../input/problem.md). Only the positive high-frequency tail will need a density, and compactly supported spectral terms give entire functions. Suppress the fixed finite coupling in the notation.

Suppose for all sufficiently large finite couplings that, for real $x$ above a coupling-dependent threshold,
$$
 f(x)=\frac{1}{e^{x/2}b(x)+R(x)}+O_\lambda(e^{-(1+\delta)x}),
 \qquad |R(x)|\le C_{\lambda,\eta}e^{(d_\lambda+\eta)x}\quad(\eta>0).
 \tag{1}
$$
Here $\delta>0$ is fixed, $d_\lambda\ge0$ tends to zero, and the real background $b$ and its reciprocal are holomorphic and polynomially bounded at large modulus in some **fixed** sector $|\arg x|<\theta$ with $\theta>\pi/4$. Bounds and degrees can depend on the coupling. It suffices to have the sector containing the negative angles past $-\pi/4$ for the leading term and a smaller two-sided sector for multiplication below. The error in (1) can also be a signed measure with finite exponential moment at $1+\delta$. There is no change to the observable.

Define a one-sided Laplace transform $B_\lambda(s)=\int_{x_0}^\infty R(x)e^{-s x}\,dx$ for $\Re s>d_\lambda$. A different finite lower cutoff changes only an entire function.

**Criterion.** Under (1), [the proposition](../input/problem.md#common-continuation-domain-and-proposition) is equivalent to the existence of a common positive radius of holomorphic extension of these Laplace transforms across $s=i/2$ on a strong-coupling tail. The extension must agree with the given germ to the right. Equivalently one can require the discs centered at $d_\lambda+i/2$ since $d_\lambda\to0$. No bound on the extended values as $\lambda$ grows is required.

When $R$ is real and polynomially bounded on the frequency axis, extend it evenly to the other half-axis and arbitrarily on a fixed bounded interval by a real even integrable function. Let
$$
 T_\lambda(t)=\frac1{2\pi}\int_{\mathbb R} e^{-ixt} R(x)\,dx
 \tag{2}
$$
as a distribution. The criterion is then exactly that $T_\lambda$ on the real line near $1/2$ coincide with a density holomorphic in a fixed complex disc there, for the entire tail. A distributional point mass or a support endpoint approaching $1/2$ would rule this out. Mere smoothness of a density would not establish it.

## Proof

With $s=1+iz$ the target point is $i/2$ and the segment runs horizontally from $1+i/2$ to $i/2$. The negative frequencies give a function holomorphic throughout the required upper neighborhood. For large positive frequencies expand the exact reciprocal once:
$$
 f(x)= e^{-x/2} b(x)^{-1}
       -e^{-x} b(x)^{-2} R(x)
       +\frac{e^{-x} b(x)^{-2} R(x)^2}{e^{x/2}b(x)+R(x)}
       +O_\lambda(e^{-(1+\delta)x}).
 \tag{3}
$$
The last fraction and the error have exponential margin past height one, uniformly in the exponent on a tail. For the first term rotate the large $x$ ray to angle $-\vartheta$ with $\pi/4<\vartheta<\min(\theta,\pi/2)$. The real part of $(1/2+iz)e^{-i\vartheta}$ is uniformly positive on the segment, with minimum $(\sin\vartheta-\cos\vartheta)/2$. The finite arc is entire and the rotation is justified first near the starting point. Hence this term continues through a common neighborhood. The second term is the Laplace transform of $b^{-2}R$ at $s$. It already converges to the right of $d_\lambda$. It remains to justify removal of the multiplier with uniform control of the **domain**.

### An analytic multiplier on a boundary germ

Let $g$ on a positive ray have subexponential growth, and $a$ be holomorphic and polynomially bounded at large modulus in a fixed two-sided sector around that ray. If $\mathcal Lg$ extends from $\Re s>0$ through a disc of radius $r$ centered at $s_0\in i\mathbb R$, then $\mathcal L(ag)$ extends through a disc of radius depending only on $r$ and the sector aperture. Compact frequency pieces do not matter. Use a smooth cutoff of $a$ vanishing at low frequencies and equal to one times $a$ sufficiently far out. Write $A$ for its Laplace transform.

In addition to $\Re v>0$, $A(v)$ extends through $v\ne0$ on the imaginary axis to a wedge $\Re v>-\kappa|\Im v|$, by rotating the large ray by a small positive or negative angle. In every bounded range of $\Re v$ it decays there faster than any power of $|\Im v|$ as $|\Im v|\to\infty$. Indeed integrate by parts any fixed number of times on the real compact piece and the bent ray. All interface terms cancel because the cutoff has become constant before the bend. Holomorphic derivatives of the symbol have polynomial bounds on any strictly smaller sector and the ray tail has exponential damping. This proves the rapid bound with no assumed analytic cutoff.

For $\Re s>\epsilon>0$ Fourier inversion on the vertical line gives
$$
 \mathcal L(ag)(s)=\frac1{2\pi i}
           \int_{\Re u=\epsilon}\mathcal Lg(u) A(s-u)\,du.
$$
Choose $h<r/4$, $\epsilon<\min(h/4,\kappa h/8)$. Near height $\Im s_0$ move the $u$ contour from $\Re u=\epsilon$ to $-\epsilon$ for $|\Im(u-s_0)|\le h$, joining horizontally at the two ends. This is valid first for $\Re s>\epsilon$. For $|s-s_0|<\epsilon/2$ the middle part uses $\Re(s-u)>0$, and the horizontal connectors and original tails lie inside the indicated wedge for $s-u$. The tail integral converges normally by the rapid bound and the boundedness of $\mathcal Lg$ on $\Re u=\epsilon$. An open overlap is obtained by varying $\Re s$ back to $2\epsilon$. The procedure costs only a fixed fraction of the original disc. If $1/a$ has the same symbol property the implication is reversible.

Apply the result to $g=e^{-d_\lambda x}R(x)$ and $a=b^{-2}$. This proves the criterion by (3) and gluing along the horizontal segment. In the polynomial case the boundary distributions obey
$$
 B_\lambda(it+0)+B_\lambda(-it+0)=2\pi T_\lambda(t)
$$
up to the harmless entire change of cutoff. For a real even extension, analyticity on one side near $i/2$ implies the corresponding conjugate analyticity near $-i/2$. Conversely, a holomorphic density gives a left-hand germ $2\pi T_\lambda(s/i)-B_\lambda(-s)$ matching the right-hand boundary distribution. Holomorphic gluing with distributional boundary values proves the stated equivalence. One can see the gluing by taking sufficiently many local primitives on the two sides to get continuous traces, correcting a polynomial difference between the traces, then applying Morera's theorem and differentiating back.

## A directional obstruction

Suppose now $R$ in (1) extends to a real even entire function of finite exponential type. Assume for a sequence of finite couplings tending to infinity that
$$
 b_\lambda^{\rm vert}
     =\limsup_{y\to+\infty}\frac{\log|R(-iy)|}{y}
     \ \longrightarrow\ \frac12 .
 \tag{4}
$$
Then the answer to [#116](../input/problem.md) under these hypotheses is **negative**. In particular the value at the old point alone is irrelevant. Here is an elementary indicator argument giving the required sequence obstruction.

Set $d=d_\lambda$, $b_v=b_\lambda^{\rm vert}>0$. The positive real frequency bound, (4), evenness and the Phragmén–Lindelöf principle on quadrants give, for each $\eta>0$,
$$
 |R(x+iy)|\le C_\eta
       \exp[(d+\eta)|x|+(b_v+\eta)|y|] .
$$
Use the principle after multiplying by the exponential of a suitable linear function in each quadrant. The growth order is at most one, strictly below the critical order two. Restore the omitted compact interval in $B_\lambda$. Its ray integral can be rotated to all four coordinate rays in the frequency plane, giving a single holomorphic function outside the rectangle
$$
 [-d,d]+i[-b_v,b_v].
$$
For instance at $\Re s>d,\Im s>b_v$ the positive real and negative imaginary rays agree by rotation in the fourth quadrant. The other overlaps are the same. Around infinity $B_\lambda(s)$ has the convergent Laurent series $\sum_{k\ge0} R^{(k)}(0)s^{-k-1}$ by finite exponential type and termwise Laplace transformation far to the right. Hence for a contour around that rectangle
$$
 R(\zeta)=\frac1{2\pi i}\oint e^{s\zeta} B_\lambda(s)\,ds .
$$
If one common continuation disc in the criterion existed, for large members of the sequence it would contain the entire top edge of the rectangle with a margin. Agreement on the exterior follows by uniqueness around the top corners. The contour could be lowered to have maximum imaginary part strictly less than $b_v$, contradicting the definition in (4) at $\zeta=-iy$. This argument also works for a rectangle of zero horizontal width.

In the special case of polynomial bounds on the real axis, [Paley–Wiener–Schwartz](https://math.mit.edu/~rbm/Problems4.pdf) identifies $b_v$ with the upper endpoint of the support in (2). The argument above applies also to small nonzero horizontal types, where there may be no ordinary distribution (2).

The exact product assumptions in [Dodelson et al.](https://arxiv.org/html/2304.12339v2#S2.SS2) alone do not give either the decomposition (1) or (4). The [earlier product examples](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/thermal-product.md) illustrate the distinction. The particular [first correction](reciprocal.md) tests the directional mechanism only at formal finite order.
