# Degree-two mixed resonance

Date: 2026-10-20. The smallest mixed Macdonald collision distinguishes three issues: individual character-weighted projectors have divergent absolute mass, contracted zero-mode powers grow with their power index, and the complete Ward ratio remains regular with a uniform joint coefficient bound. The explicit Jordan form of the Ward ratio was already established in [the thermal-slice note, equation (16)](ward-thermal-slice.md#normality-and-interpolation-obstruction). This note records the character contractions and the precise obstruction to extending the Hall power-trace argument. These are new consequences of that exact degree-two calculation, awaiting independent review.

## Parameter convention

The degree-two modified Macdonald vectors are

$$
\widetilde H_{(2)}=s_{(2)}+q\,s_{(1,1)},
\qquad
\widetilde H_{(1,1)}=s_{(2)}+u\,s_{(1,1)}.
\tag{1}
$$

Their transition determinant in the ordered power basis $(p_1^2,p_2)$ is $(q-u)/2$. Thus the first mixed resonance in the physical modified parameters is $q=u$. In the ordinary Macdonald convention $t=u^{-1}$, the same resonance is $qt=1$. These two conventions must not be identified by writing $qu=1$ in the physical parameters.

Let $\Pi_q,\Pi_u$ be the coordinate projections onto the two vectors in (1), initially for $q\ne u$. Write $\mathsf K_{\mathrm{sgn}}=\mathsf K_{(1,1)}$ and $\mathsf K_{\mathrm{ind}}=\mathsf K_{h_1^2}$. In the power basis they act as

$$
\mathsf K_{\mathrm{sgn}}=\operatorname{diag}(1,-1),
\qquad
\mathsf K_{\mathrm{ind}}=\operatorname{diag}(2,0)
=I+\mathsf K_{\mathrm{sgn}}.
$$

Direct inversion of (1) gives, with $S=(1-qu)/(q-u)$,

$$
\begin{array}{c|cc}
&\Pi_q&\Pi_u\\ \hline
\operatorname{Tr}(\mathsf K_{\mathrm{sgn}}\Pi)&S&-S\\
\operatorname{Tr}(\mathsf K_{\mathrm{ind}}\Pi)&1+S&1-S
\end{array}.
\tag{2}
$$

For the induced source, these weights are equivalently

$$
1+S=\frac{(1+q)(1-u)}{q-u},
\qquad
1-S=-\frac{(1+u)(1-q)}{q-u}.
$$

Hence the signed character has absolute spectral mass $2|S|$. The induced character has mass $|1+S|+|1-S|$. As $q,u\to r$ with $r^2\ne1$, both are asymptotic to

$$
\frac{2|1-r^2|}{|q-u|}.
\tag{3}
$$

Dividing by the fixed degree-two partition count and character dimension does not remove this divergence. Therefore the unit-circle absolute-projector lemma used in [the Hall all-tail proof](ward-hall-alltail-character.md) has no direct joint-parameter counterpart.

## Contracted power

The native modified Macdonald zero mode $\mathscr D_0$ has the degree-two eigenvalues

$$
e_q=1-(1-q)(1-u)(1+q),
\qquad
e_u=1-(1-q)(1-u)(1+u).
$$

Their difference is

$$
e_q-e_u=-(1-q)(1-u)(q-u).
$$

Consequently, for $j\ge1$,

$$
\operatorname{Tr}(\mathsf K_{\mathrm{sgn}}\mathscr D_0^j)
=S(e_q^j-e_u^j).
$$

Taking the regular limit $q=u=r$, and putting $e(r)=r+r^2-r^3$, gives

$$
\boxed{
T_{\mathrm{sgn},j}(r,r)
=-j(1-r^2)(1-r)^2e(r)^{j-1}.
}
\tag{4}
$$

The induced contraction is

$$
T_{\mathrm{ind},j}(r,r)
=2e(r)^j-j(1-r^2)(1-r)^2e(r)^{j-1}.
\tag{5}
$$

The factor $j$ is the derivative contribution of the colliding eigenvalues. Conjugating $\mathscr D_0$ by a power-sum-diagonal transformation leaves these contractions unchanged.

On the unit circle, $r=e^{i\theta}$ satisfies

$$
|e(r)|^2=|1+r-r^2|^2=1+4\sin^2\theta.
\tag{6}
$$

Thus the contracted powers have both a linear factor in $j$ and a spectral factor of modulus greater than one at every generic collision on that circle. In particular,

$$
\boxed{
T_{\mathrm{sgn},j}(i,i)
=4ij(-1+2i)^{j-1},
\qquad
T_{\mathrm{ind},j}(i,i)
=2(-1+2i)^j+4ij(-1+2i)^{j-1}.
}
\tag{7}
$$

Uniform control in $j$, essential to the Hall power-trace bridge, therefore fails already at degree two after character contraction.

## Complete Ward cancellation

The two Ward eigenvalues are

$$
R_q=\frac{(1-\xi)(1-q\xi)}
{(1-qu\xi)(1-q^2u\xi)},
\qquad
R_u=\frac{(1-\xi)(1-u\xi)}
{(1-qu\xi)(1-qu^2\xi)}.
$$

Their difference contains exactly the factor needed to cancel (2):

$$
R_q-R_u
=-\frac{\xi(1-\xi)(q-u)(1-qu)}
{(1-qu\xi)(1-q^2u\xi)(1-qu^2\xi)}.
$$

Therefore the complete signed contraction is

$$
\boxed{
X_{(1,1)}(\xi;q,u)
=-\frac{\xi(1-\xi)(1-qu)^2}
{(1-qu\xi)(1-q^2u\xi)(1-qu^2\xi)}.
}
\tag{8}
$$

This is regular on $q=u$. For $0\le\rho<1$ and $0\le Q,U\le1$, the full joint Taylor coefficient norm obeys

$$
\boxed{
\|X_{(1,1)}\|_{\rho,Q,U}
\le\frac{4\rho(1+\rho)}{(1-\rho)^3}.
}
\tag{9}
$$

Indeed, the numerator has norm at most $4\rho(1+\rho)$, while each geometric denominator has norm at most $(1-\rho)^{-1}$. This bound includes the closed parameter bidisc in the coefficient norm.

For the induced source,

$$
X_{\mathrm{ind}}=R_q+R_u+X_{(1,1)},
$$

so the same argument gives

$$
\|X_{\mathrm{ind}}\|_{\rho,Q,U}
\le
\frac{2(1+\rho)^2}{(1-\rho)^2}
+\frac{4\rho(1+\rho)}{(1-\rho)^3}.
\tag{10}
$$

At the collision, write

$$
F_r(\xi)
=\frac{(1-\xi)(1-r\xi)}
{(1-r^2\xi)(1-r^3\xi)}.
$$

Then the exact induced trace is

$$
X_{\mathrm{ind}}(\xi;r,r)
=2F_r(\xi)
-\frac{\xi(1-\xi)(1-r^2)^2}
{(1-r^2\xi)(1-r^3\xi)^2}.
\tag{11}
$$

The derivative term is finite and generally nonzero. Thus cancellation of the projector poles preserves a genuine contribution from the collision.

## Extension implication

The joint problem requires an estimate that retains the cancellation between colliding spectral sectors through the complete Ward multiplier. Neither absolute projector summation nor uniform contracted powers of the native zero mode supply such an estimate. Equations (8)–(11) show that these failures do not obstruct the desired complete coefficient bound in degree two. They give a local model for the required cancellation, not a uniform theorem in the external degree or a resolution of the entropy proposition.
