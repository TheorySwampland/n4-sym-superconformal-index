# Sharp constant from a long native block

Date: 2026-10-22. The leading constant $\pi^2/2$ in the one-chain coefficient bound of [the diagonal native commutator](ward-native-diagonal-commutator.md) is sharp in the anisotropic physical corner. Long constant row blocks attain it even pointwise. Thus the smaller constant seen on a simple staircase does not give a uniform improvement of that bound. This does not prove that the squared source cost in [the native source packet](corner-native-layer-source-packet.md) is optimal, or obstruct the complete signed physical trace. The derivation awaits independent review.

## Exact block evaluation

Use the factor

$$
F(a,d)=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}
$$

from the native commutator. For positive integers $K,L$, put $N=KL+1$ and choose the boundary partition $\lambda_N=0$ by

$$
\lambda_{N-d}+1=a,
\qquad (a-1)L+1\le d\le aL,
\qquad 1\le a\le K.
\tag{1}
$$

These row lengths define a partition. Its diagonal commutator entry is

$$
c_{K,L}(h,u)=\prod_{a=1}^K\prod_{d=(a-1)L+1}^{aL}F(a,d).
$$

Each complete constant block telescopes exactly:

$$
\prod_{d=l}^rF(a,d)
=\frac{1-h^au^{l-1}}{1-h^au^r}
\frac{1-h^{a-1}u^{r+1}}{1-h^{a-1}u^l}.
\tag{2}
$$

Take

$$
h=-H,\qquad u=Ue^{i\pi/L},\qquad x=HU^L,
\qquad 0<H,U<1.
$$

Since $u^{aL}=(-1)^aU^{aL}$, substitution into (2), before taking any modulus, gives

$$
\boxed{
c_{K,L}(-H,Ue^{i\pi/L})
=\frac{(-H;x)_K(-uU^L;x)_K}{(x;x)_K(u;x)_K}.
}
\tag{3}
$$

For example, the first numerator and denominator of a block are $1+Hx^{a-1}$ and $1-x^a$; the other two are $1+uU^Lx^{a-1}$ and $1-ux^{a-1}$.

The same function is also an individual allowed coefficient of multiplication by $p_1$ in the $P$ basis. Set $\nu_N=0$ and $\nu_{N-d}=a$ on the blocks in (1). Adding a box to the last row is legal, and its one-box Pieri coefficient is $\prod_{d=1}^{N-1}F(\nu_{N-d},d)=c_{K,L}$.

## Anisotropic limit

Put

$$
H=e^{-\beta},\qquad U=e^{-\delta},\qquad
\beta=\frac c\theta,\qquad \delta=\frac12\theta^{-\kappa},
\qquad c>0,\quad\kappa>1.
$$

Choose

$$
L=\left\lfloor\sqrt{\frac\beta\delta}\right\rfloor,
\qquad s=\beta+L\delta,
\qquad K=\left\lceil\frac{2}{s}\log\frac1s\right\rceil.
\tag{4}
$$

These choices apply for sufficiently large $\theta$. They give $L\to\infty$, $L\delta=o(\beta)$, $s/\beta\to1$, and $Ks\to\infty$. The arguments of the four products in (3) tend respectively to $-1,-1,1,1$.

For $|z|<1$, integration of the logarithmic series gives

$$
\int_0^\infty\log|1-ze^{-t}|\,dt
=-\operatorname{Re}\operatorname{Li}_2(z).
\tag{5}
$$

Riemann-sum comparison applies to all four products in (3). One explicit error control follows from

$$
\int_0^\infty\left|\frac{d}{dt}\log|1-ze^{-t}|\right|dt
\le-\log(1-|z|).
$$

In (4), all the relevant radial gaps are inverse powers of $\theta$, so the sum-versus-integral errors are $O(\log\theta)$. Truncating at $K$ adds $O(e^{-Ks}/s)=O(s)$. Consequently (3) and (5) imply

$$
\begin{aligned}
s\log|c_{K,L}|
&=-\operatorname{Li}_2(-1)-\operatorname{Li}_2(-1)
  +\operatorname{Li}_2(1)+\operatorname{Li}_2(1)+o(1)\\
&=\frac{\pi^2}{2}+o(1).
\end{aligned}
$$

Thus

$$
\boxed{
\beta\log|c_{K,L}(-H,Ue^{i\pi/L})|\longrightarrow\frac{\pi^2}{2}.
}
\tag{6}
$$

The rank is only $N=O(\theta^{(\kappa+1)/2}\log\theta)$.

## Coefficient consequence and scope

All denominators defining $c_{K,L}$ have positive parameter degree and are nonzero on the strict bidisk. Hence its joint Taylor coefficient norm satisfies

$$
\|c_{K,L}\|_{H,U}\ge|c_{K,L}(-H,Ue^{i\pi/L})|.
$$

The already proved upper bound is

$$
\|c_{K,L}\|_{H,U}\le\mathcal J(H,U),\qquad
\log\mathcal J(H,U)\le\frac{\pi^2}{2\beta}+\log\frac2{1-U}.
$$

Combining this bound with (6) yields the sharp coefficient-norm limit

$$
\boxed{\beta\log\|c_{K,L}\|_{H,U}\longrightarrow\frac{\pi^2}{2}.}
\tag{7}
$$

The evaluation also lies on the physical torus. With native parameters $(h,u)=(t_{\rm orig}u_{\rm orig}w,t_{\rm orig})$, take

$$
t_{\rm orig}=Ue^{i\pi/L},\qquad u_{\rm orig}=U,
\qquad w=-HU^{-2}e^{-i\pi/L}.
$$

Their moduli are $U,U,e^{2\delta-\beta}$, as prescribed in the corner criterion.

Equation (7) rules out a universal reduction of the one-chain leading constant below $\pi^2/2$ using a sharper pointwise estimate followed by coefficient-norm transfer. It leaves open cancellation between the two source halves, the normally ordered packet, the native basis change, or the thermal sum. In particular it does not show that a leading source constant $\pi^2$ is necessary for the complete physical moment, and it supplies no lower bound for the full-index pressure.
