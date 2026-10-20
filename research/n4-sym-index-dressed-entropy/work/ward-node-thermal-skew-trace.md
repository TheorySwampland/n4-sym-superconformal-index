# Thermal skew trace of the enlarged node source

The Cauchy factor in the normalized node source can be removed before thermal contraction. For the complete paired kernel, the result is a heat trace of the enlarged Littlewood source at activities $-h^m$, with each thermal Schur shape paired with its conjugate. This keeps the original matching-cycle centralizer. An exact heat norm then shows that a suitable stretched-exponential source bound would imply the adaptive physical criterion with universal source base $8$. A separate direct-domain improvement allows an enlarged-source exponential base $L<(e^\pi-1)/2\approx11.07$, compared with the previous threshold $9.16$.

No enlarged-source bound is proved here. In particular, this cancellation does not turn an arbitrary finite base into a fixed-thermal theorem near $h=1$. The deductions below await independent review.

## Source and heat operator

Use the normalized node source and its enlargement from [ward-node-enlarged-littlewood-source.md](ward-node-enlarged-littlewood-source.md):

$$
P_N(F,G)=\Omega[FG]\Phi_N(F,G),
\qquad
\Omega[FG]=\operatorname{Exp}[FG],
$$

$$
\Phi_N(F,G)
=\sum_{r\ge0}\sum_{\alpha,\beta\vdash r}
(\Phi_{N,r})_{\alpha\beta}\,
s_\alpha(F)s_\beta(G).
\tag{1}
$$

The parameters $q,u$ remain independent throughout. Put

$$
M_m=(1-q^m)(1-u^m),\qquad c_m=1-M_m.
$$

The Molien expression for $P_N$ is

$$
P_N(F,G)
=\int_{U(N)}
\operatorname{Exp}[\mathbf c\,ZZ^{-1}]
\operatorname{Exp}[(1-u)FZ+(1-q)GZ^{-1}]\,dU.
\tag{2}
$$

Here $\mathbf c$ denotes the power-sum activities $c_m$, and $Z$ is the eigenvalue alphabet. All identities are initially formal in the parameters and source alphabets.

For activities $\mathbf a=(a_m)_{m\ge1}$, define

$$
\mathsf H_{\mathbf a}
=\exp\left(
\sum_{m\ge1}m a_m
\frac{\partial^2}{\partial p_m[F]\partial p_m[G]}
\right).
\tag{3}
$$

Acting on (2) inserts
$\operatorname{Exp}[\mathbf M\mathbf a\,ZZ^{-1}]$.
The exact normal-order identity is

$$
\boxed{
\begin{aligned}
\mathsf H_{\mathbf a}\bigl(\Omega[FG]\Phi(F,G)\bigr)
={}&
\prod_{m\ge1}(1-a_m)^{-1}
\exp\left(
\sum_{m\ge1}\frac{p_m[F]p_m[G]}{m(1-a_m)}
\right)\\
&\times
\left(\mathsf H_{\mathbf b}\Phi\right)(F',G'),
\end{aligned}
}
\tag{4}
$$

where

$$
b_m=\frac{a_m}{1-a_m},
\qquad
p_m[F']=\frac{p_m[F]}{1-a_m},
\qquad
p_m[G']=\frac{p_m[G]}{1-a_m}.
$$

For one mode, write $x=p_m[F]$, $y=p_m[G]$. Applying
$\exp(ma\partial_x\partial_y)$ to
$\exp(xy/m+\ell x+k y)$ and completing the quadratic expression proves (4). Comparing the coefficients of the auxiliary variables $\ell,k$ proves it for every polynomial $\Phi$, and then degreewise for the source series.

## Complete marked thermal cancellation

Let $\mathcal C_N^0(A,B)$ denote the raw native paired kernel whose Schur contraction is $\mathcal C^0_{N,\eta}$ in [ward-adaptive-grand-radius.md](ward-adaptive-grand-radius.md):

$$
\mathcal C_N^0
=W_N\mathcal T_{N,h,u}\left(
\operatorname{Exp}\left[\frac{q(1-u)}{1-h}ZZ^{-1}\right]
\operatorname{Exp}\left[\frac{AZ}{1-h}\right]
\operatorname{Exp}\left[-\frac{(1-q)(1-u)BZ^{-1}}{1-h}\right]
\right).
\tag{5}
$$

The normalized finite constant-term identity converts (5) to the Haar expression with one scalar mass $\mathcal Z(h)=(h;h)_\infty^{-1}$ and activities
$1-M_m/(1-h^m)$. Equivalently,

$$
\mathcal C_N^0(A,B)
=\mathcal Z(h)\,
\bigl(\mathsf H_{\mathbf a}P_N\bigr)(F,G),
\tag{6}
$$

where

$$
a_m=-\frac{h^m}{1-h^m},
\qquad
F=\frac{A}{(1-h)(1-u)},
\qquad
G=-\frac{(1-u)B}{1-h}.
\tag{7}
$$

The minus sign in $G$ is plethystic. The normalization is the same as the Haar identity in [ward-macdonald-complete-density-norm-obstruction.md](ward-macdonald-complete-density-norm-obstruction.md): there is no additional $(q;q)_N$ factor.

For (7), the transformed heat activity is $b_m=-h^m$. The scalar prefactor in (4) is $\prod_m(1-h^m)=\mathcal Z(h)^{-1}$, so it cancels the mass in (6). The remaining Cauchy exponential is $\operatorname{Exp}[-AB/(1-h)]$. Thus, with $\Pi_h(A,B)=\operatorname{Exp}[AB/(1-h)]$,

$$
\boxed{
\Pi_h(A,B)\mathcal C_N^0(A,B)
=
\left(\mathsf H_{-h}\Phi_N\right)
\left(\frac{A}{1-u},-(1-u)B\right).
}
\tag{8}
$$

Equation (8) retains the complete marked source. In particular, the two source scalings have product $-1$ in every power-sum mode; neither an inverse activity mark nor an additional thermal denominator remains in a matching-cycle contraction.

## Conjugate skew pairing

Write the degree-$(r,r)$ part of $\mathsf H_{-h}\Phi_N$ as a Schur matrix $\Theta_{N,r}(h)$:

$$
\left[\mathsf H_{-h}\Phi_N\right]_{r,r}
=\sum_{\alpha,\beta\vdash r}
(\Theta_{N,r})_{\alpha\beta}s_\alpha(F)s_\beta(G).
$$

The dual Cauchy identity gives

$$
\mathsf H_{-h}
=\sum_{k\ge0}(-h)^k
\sum_{\gamma\vdash k}s_\gamma^\perp\otimes s_{\gamma'}^\perp.
$$

Consequently,

$$
\boxed{
(\Theta_{N,r})_{\alpha\beta}
=
\sum_{k\ge0}(-h)^k
\sum_{\substack{\gamma\vdash k\\\lambda,\mu\vdash r+k}}
c_{\alpha\gamma}^{\lambda}
c_{\beta\gamma'}^{\mu}
(\Phi_{N,r+k})_{\lambda\mu}.
}
\tag{9}
$$

Thus the thermal sum selects conjugate skew shapes, rather than an arbitrary matrix trace. At $r=0$ it is
$\sum_{k,\gamma}(-h)^k(\Phi_{N,k})_{\gamma,\gamma'}$.

For $\nu\vdash r$, put
$v_\nu=(\chi^\alpha(\nu))_{\alpha\vdash r}$.
Taking the two Hall pairings in (8) gives

$$
\boxed{
\left\langle\Pi_h\mathcal C_N^0,s_\eta[AB]\right\rangle_{A,B}
=
\sum_{\nu\vdash r}
\frac{(-1)^{\ell(\nu)}\chi^\eta(\nu)}{z_\nu}
v_\nu^{\mathsf T}\Theta_{N,r}v_\nu.
}
\tag{10}
$$

Indeed, the power-sum coefficient of the Schur kernel is
$v_\nu^{\mathsf T}\Theta v_\mu/(z_\nu z_\mu)$.
The two source scalings in (8) cancel on $\nu=\mu$, leaving $(-1)^{\ell(\nu)}$. The two Hall pairings then leave exactly the single $z_\nu^{-1}$ in (10). Character orthogonality gives $\|v_\nu\|_2^2=z_\nu$.

These identities do not bound (9). Taking absolute values in each thermal summand discards both its alternating sign and its conjugate-shape pairing.

## Improved conditional physical domain

Setting the external sources to zero in (4) gives the exact moment transform

$$
I_N(\mathbf c+\mathbf M\mathbf a)
=
\prod_{m\ge1}(1-a_m)^{-1}
\sum_{r\ge0}\operatorname{Tr}
\left(\Phi_{N,r}\Psi_{\mathbf b}\right),
\qquad
b_m=\frac{a_m}{1-a_m}.
\tag{11}
$$

Suppose, conditionally, that the coefficient majorant from the enlarged-source note satisfies

$$
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_N(Q,U)L^r,
\qquad
\log A_N(Q,U)=o(N^2),
\tag{12}
$$

with a universal $L$. For the physical moment activities,

$$
a_m=1-\frac{1-z^m}{(1-s^m)(1-h_{\rm phys}^m)},
$$

the transformed activities and scalar factor are

$$
b_m=
\frac{z^m-s^m-h_{\rm phys}^m+(s h_{\rm phys})^m}{1-z^m},
\qquad
\prod_m(1-a_m)^{-1}
=\prod_m\frac{(1-s^m)(1-h_{\rm phys}^m)}{1-z^m}.
\tag{13}
$$

At strict radii $(S,H,Z)$, the scalar product in (13) has finite coefficient norm independent of $N$. Moreover,

$$
\|b_m\|_{S,H,Z}
\le
\frac{S^m+H^m+(SH)^m+Z^m}{1-Z^m}
\le b_*^m,
\qquad
b_*=\frac{S+H+SH+Z}{1-Z}.
\tag{14}
$$

The power-sum basis diagonalizes $\Psi_{\mathbf b}$. Applying (12) after the trace in (11) therefore gives

$$
\left\|
\sum_{r\ge0}\operatorname{Tr}(\Phi_{N,r}\Psi_{\mathbf b})
\right\|
\le
A_N(Q,U)\prod_{m\ge1}\frac1{1-(Lb_*)^m}
\quad\text{if }Lb_*<1.
\tag{15}
$$

Only one copy of $A_N$ occurs. Together with the rank-independent scalar factors in the physical identity, this yields zero $N^2$ coefficient pressure in that conditional direct domain.

Set $S=H=s$ and $Z=s^2$. Then $b_*=2s/(1-s)$. Choosing $s>e^{-\pi}$ sufficiently close to $e^{-\pi}$ both crosses the geometric threshold and satisfies (15) whenever

$$
\boxed{
L<\frac{1-e^{-\pi}}{2e^{-\pi}}
=\frac{e^\pi-1}{2}
\approx11.070346.
}
\tag{16}
$$

By comparison, first transferring (12) to the normalized source with base $D=1+L$ and then using its original activity majorant requires

$$
L<
\frac{(1-e^{-\pi})^2}{2e^{-\pi}(1+e^{-\pi})}-1
\approx9.153194.
$$

The improvement comes from removing the Cauchy factor before taking the thermal or physical activity norm. It remains conditional on (12).

## Exact heat norm

Let $M_\gamma$ be multiplication by $s_\gamma$ on the Hall Hilbert space. For $0\le R<1$, the following positive operator identity holds on $\Lambda_r$:

$$
\boxed{
\sum_{k\ge0}R^k\sum_{\gamma\vdash k}M_\gamma^*M_\gamma
=
\mathcal Z(R)\,
\Gamma\left(\frac1{1-R^m}\right),
\qquad
\left\|\sum_{k,\gamma}R^kM_\gamma^*M_\gamma\right\|
=\mathcal Z(R)(1-R)^{-r}.
}
\tag{17}
$$

Here $\Gamma(\mathbf t)p_\nu=t_\nu p_\nu$. To prove the identity, change from Schur functions to the orthonormal power-sum basis in the sum over $\gamma$. In mode $m$, put $a=p_m^\perp/\sqrt m$ and $a^\dagger=M_{p_m}/\sqrt m$. The resulting factor is

$$
\sum_{j\ge0}\frac{R^{mj}}{j!}a^j(a^\dagger)^j.
$$

On occupation $n$, its eigenvalue is
$\sum_j\binom{n+j}{j}R^{mj}=(1-R^m)^{-n-1}$.
Multiplying the modes proves (17). Its largest degree-$r$ eigenvalue occurs at $p_1^r$.

Suppose

$$
\|\overline\Phi_{N,n}(Q,U)\|_{\rm op}
\le A_N e^{\varepsilon n}
\quad(n\ge0),
\qquad R=Je^\varepsilon<1.
$$

Equation (9), coefficientwise majorization, and Cauchy–Schwarz over $(k,\gamma)$ give

$$
\boxed{
\|\overline\Theta_{N,r}(J,Q,U)\|_{\rm op}
\le
A_N e^{\varepsilon r}\mathcal Z(R)(1-R)^{-r}.
}
\tag{18}
$$

Indeed, for unit vectors $x,y$, the majorant bilinear form is bounded by

$$
A_Ne^{\varepsilon r}
\sum_{k,\gamma}R^k\|M_\gamma x\|\|M_{\gamma'}y\|.
$$

Both square sums are bounded by (17), since conjugation permutes the partitions of $k$. This retains one thermal partition factor $\mathcal Z(R)$, with no extra partition count in each heat contraction.

## Stretched-source sufficient condition

Assume, conditionally, that for every strict $Q,U<1$ there are finite $A,C$ such that

$$
\boxed{
\|\overline\Phi_{N,n}(Q,U)\|_{\rm op}
\le A\exp(CN^\sigma n^\beta),
\qquad
0\le\beta<1,\quad \sigma\ge0,\quad
\gamma:=\frac{\sigma}{1-\beta}<2.
}
\tag{19}
$$

An additional subquadratic rank background may be included if it remains subquadratic after this step. Fix $J<1$, write $\delta=1-J$, and choose $\varepsilon=\delta/4$. Young's inequality gives

$$
CN^\sigma n^\beta
\le \varepsilon n+C_JN^\gamma.
$$

For $\beta=0$ this is immediate; for $0<\beta<1$ it follows by maximizing $CN^\sigma x^\beta-\varepsilon x$ over $x\ge0$. Also,
$Je^{\delta/4}\le1-\delta/2$ and $2e^{1/4}<3$.
Equation (18) therefore implies

$$
\|\overline\Theta_{N,r}(J,Q,U)\|_{\rm op}
\le A_J e^{C_JN^\gamma}(3/\delta)^r.
\tag{20}
$$

The factor $\mathcal Z(Je^{\delta/4})$ is part of the fixed-radius constant $A_J$.

To return to the raw source, expand $\Pi_h^{-1}$ in power sums and retain the matching cycles. For $\alpha\vdash a$, let
$d_\alpha=v_\alpha^{\mathsf T}\Theta_{N,a}v_\alpha$.
Equation (8) gives the exact convolution

$$
\mathcal C^0_{N,\eta}
=
\sum_{a+b=r}
\sum_{\substack{\alpha\vdash a\\\kappa\vdash b}}
\frac{(-1)^{\ell(\alpha)+\ell(\kappa)}
\chi^\eta(\alpha\cup\kappa)\,
z_{\alpha\cup\kappa}}
{z_\alpha^2z_\kappa(1-h)_\kappa}
d_\alpha.
\tag{21}
$$

No norm of the asymmetric source similarity in (8) is used. Character orthogonality bounds
$\|d_\alpha\|\le z_\alpha\|\overline\Theta_{N,a}\|_{\rm op}$.
The ratio
$z_{\alpha\cup\kappa}/(z_\alpha z_\kappa)$ counts selections of cycles of total size $a$, and is at most $\binom ra$. Using $|\chi^\eta|\le f^\eta$, $p(a)p(b)\le2^r$, and (20) in (21) proves

$$
\boxed{
\|\mathcal C^0_{N,\eta}\|_{J,Q,U}
\le
A_J e^{C_JN^\gamma}f^\eta
(8/\delta)^r.
}
\tag{22}
$$

Indeed, the remaining sum is at most
$2^r\sum_{a=0}^r\binom ra3^a=8^r$.
The convention $p(0)=1$ covers zero source degree.

Since $\gamma<2$, (22) meets the subquadratic-rank hypothesis of [ward-adaptive-grand-radius.md, equation (16)](ward-adaptive-grand-radius.md#subquadratic-native-rank-background), with universal $L=8$; its extra $\mathcal Z(J)\ge1$ is harmless. The finite-rank coefficient transfer there applies even when $\gamma>1$, without asserting convergence at a positive grand radius. Thus (19), if proved for the actual enlarged source, would supply the physical counterexample criterion.

Polynomial source growth of degree $O(N)$ is another sufficient hypothesis. More precisely, suppose

$$
\|\overline\Phi_{N,n}(Q,U)\|_{\rm op}
\le A\exp\!\left(CN\log(n+2)+CN\log(N+2)\right).
$$

For every $\varepsilon>0$, elementary maximization gives

$$
CN\log(n+2)-\varepsilon n
\le CN\log(2+CN/\varepsilon)
\le C_\varepsilon N\log(N+2).
$$

Applying (18) and the same convolution (21), with $\varepsilon=\delta/4$, therefore yields

$$
\boxed{
\|\mathcal C^0_{N,\eta}\|_{J,Q,U}
\le A_J
\exp\!\left(C_JN\log(N+2)\right)
f^\eta(8/\delta)^r.
}
\tag{23}
$$

This background is subquadratic, so the same physical transfer applies. The source-polynomial degree must be controlled as well as its existence: a degree of order $N^2$ does not give this conclusion by the displayed optimization.

## Remaining thermal estimate

For the native thermal specialization, (11) has $b_m=-h^m$. The generic exponential bound (12) still gives only $L|h|<1$. The stretched-source condition (19), or the polynomial-growth hypothesis leading to (23), avoids this barrier through the exact heat norm. None of these source estimates is established here for the actual Littlewood branching matrix. Equations (8)–(10) identify its alternating conjugate-skew contraction, while (17)–(23) give quantitative sufficient estimates with no further thermal resummation gap.
