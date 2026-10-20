# Native pairing for a sublinear character tail

Date: 2026-10-20. The normalized all-mode estimate at the mixed Macdonald boundary gives a factorial-free bound for the complete native paired source. It yields a quantitative bound for every character shape with square-root degree cost and a tail base depending on the fixed tangential radii. Consequently every prescribed sublinear tail window has one common subexponential degree cost and universal tail base one; every prescribed sector with diverging mean physical layer has universal base \(e\). The universal-base estimate remains open for macroscopic tails with bounded mean layer. The derivation below depends on the existing all-mode and raw native regularity results and awaits independent review.

The relevant input is [ward-macdonald-allmode.md](ward-macdonald-allmode.md), together with the stronger raw multiplication regularity in [ward-macdonald-skew.md, equation (6)](ward-macdonald-skew.md#endpoint-restriction). The finite native pairing, scalar mass, and full grand normalization are those of [ward-thermal-skew-insertion.md](ward-thermal-skew-insertion.md) and [ward-macdonald-density-conjugation.md](ward-macdonald-density-conjugation.md). No individual modified-Macdonald spectral projector is estimated.

## Native normalized word

All functions in this section have ordinary native parameters \((h,u)\). Let \(\rho\vdash n\), let \(\nu=(m_1,\ldots,m_k)\vdash r\), and put

$$
a^P_{\lambda\rho}(\nu)
=[P_\lambda]p_\nu P_\rho,\qquad
a^Q_{\lambda\rho}(\nu)
=[Q_\lambda]p_\nu Q_\rho,
$$
$$
\kappa_\nu(h,u)
=\prod_{j=1}^k\frac{1-h^{m_j}}{1-u^{m_j}},
\qquad
E_{\lambda\rho}^{\nu}
=\frac{a^P_{\lambda\rho}(\nu)a^Q_{\lambda\rho}(\nu)}
{\kappa_\nu(h,u)}.
\tag{1}
$$

The paired ratio in (1), including its apparent thermal-root singularities, is the object to which the all-mode estimate applies. It is not a bound for either raw coefficient after a separate division.

For \(0\le U<1\), let \(K_U\ge1\) be the constant in the cited all-mode theorem. Order the parts increasingly, and set \(s_j=m_1+\cdots+m_j\). Then

$$
\boxed{
\sum_{\lambda\vdash n+r}
\left|E_{\lambda\rho}^{\nu}(h,u)\right|
\le K_U^{2r}\prod_{j=1}^k(n+s_j),
\qquad |h|\le1,\quad |u|\le U.
}
\tag{2}
$$

The statement at \(|h|=1\) includes the removable values at roots of unity. For \(r=0\), the product and the sum in (2) both equal one.

Here is the normalization check and the extension into the thermal disk. Write \(b_\lambda\) for the ordinary Macdonald norm factor, so that

$$
a^Q_{\lambda\rho}(\nu)
=\frac{b_\rho(h,u)}{b_\lambda(h,u)}
a^P_{\lambda\rho}(\nu).
$$

At generic boundary parameters define the native normalized multiplication matrix

$$
\mathsf T_m
=\sqrt{\left|\frac{1-u^m}{1-h^m}\right|}
\mathsf B^{-1/2}M_{p_m}\mathsf B^{1/2},
\qquad
\mathsf B=\operatorname{diag}|b_\lambda(h,u)|.
\tag{3}
$$

Macdonald duality exchanges \((h,u)\) with \((u,h)\) and transposes every partition. Under that exchange the matrix in (3) differs from the all-mode matrix of the cited theorem only by diagonal unitary phase factors and a scalar phase. These phase factors cancel between successive multiplication matrices. Equivalently, applying

$$
\omega_{u,h}P_\lambda(u,h)=Q_{\lambda'}(h,u),\qquad
\omega_{u,h}p_m=(-1)^{m-1}
\frac{1-u^m}{1-h^m}p_m
$$

directly gives the identity

$$
\left|
\frac{a^P_{\lambda\rho}(\nu)a^Q_{\lambda\rho}(\nu)}
{\kappa_\nu}
\right|
=
\left|
\bigl(\mathsf T_{m_k}\cdots\mathsf T_{m_1}\bigr)_{\lambda\rho}
\right|^2.
\tag{4}
$$

The all-mode bound \(\|\mathsf T_m:\Lambda_j\to\Lambda_{j+m}\|\le K_U^m\sqrt{j+m}\), followed by the squared column norm in (4), proves (2) on the generic thermal unit circle.

Each raw native coefficient is a rational function regular on \(|h|\le1,\ |u|\le U\), by the cited raw multiplication estimate and finite composition. Thus \(E_{\lambda\rho}^{\nu}\) is rational and its only possible additional singularities on the thermal circle are the roots of \(\prod_j(1-h^{m_j})\). The uniform boundary bound just proved excludes every such pole, including a repeated root. They are removable. For each fixed \(u\), the finite vector \(E_{\lambda\rho}^{\nu}\), indexed by \(\lambda\vdash n+r\), is therefore holomorphic on a neighborhood of the closed thermal disk. The maximum principle for its \(\ell^1\) norm proves (2) throughout that disk. One can apply the scalar maximum principle to every linear combination with coefficients of modulus at most one and then take their supremum.

## Grouped source

Use

$$
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},\qquad
D_{N,\lambda}
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}},
$$
$$
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty,
\qquad
\mathcal Z(H)=\prod_{j\ge1}(1-H^j)^{-1}.
\tag{5}
$$

The finite pairing is zero when \(\ell(\lambda)>N\). The complete boundary-product estimate is

$$
|W_N(h,u)D_{N,\lambda}(h,u)|
\le
\frac{\mathcal Z(H)}{(U;U)_\infty},
\qquad |h|\le H<1,\quad |u|\le U<1.
\tag{6}
$$

This follows from the nonnegative telescoped product in [ward-hall-bath-boundary-product.md](ward-hall-bath-boundary-product.md). It includes the empty partition and rank zero with their usual conventions. Crucially, (6) is applied to the product \(W_ND_{N,\lambda}\).

Let \(K_N(A,B)\) be the finite bath and asymmetric source before multiplication by the external Cauchy factor:

$$
K_N(A,B)=\mathcal T_N\left(
\operatorname{Exp}\!\left[\frac{q(1-u)ZZ^{-1}}{1-h}\right]
\operatorname{Exp}\!\left[\frac{AZ}{1-h}\right]
\operatorname{Exp}\!\left[-\frac{(1-q)(1-u)BZ^{-1}}{1-h}\right]
\right).
\tag{7}
$$

For \(\eta\vdash r\), define the full grand contraction

$$
\mathcal C_\eta^0
=R_\infty\sum_{N\ge0}\xi^NW_N
\langle K_N(A,B),s_\eta[AB]\rangle_{A,B}.
\tag{8}
$$

Here the two source pairings are ordinary Hall pairings. The exact diagonal cycle expansion of its rank-\(N\) summand is

$$
\begin{aligned}
W_N\langle K_N,s_\eta[AB]\rangle
={}&
\sum_{\nu\vdash r}
\frac{(-1)^{\ell(\nu)}\chi^\eta(\nu)}{z_\nu}
\frac{(1-q)_\nu(1-u)_\nu}{(1-h)_\nu^2}
\\
&\quad\times
\sum_{n\ge0}q^n
\sum_{\rho\vdash n}
\sum_{\substack{\lambda\supseteq\rho\\|\lambda/\rho|=r\\\ell(\lambda)\le N}}
W_ND_{N,\lambda}\,
a^P_{\lambda\rho}(\nu)a^Q_{\lambda\rho}(\nu).
\end{aligned}
\tag{9}
$$

There is exactly one centralizer \(z_\nu\) in (9). The two source expansions supply \(z_\nu^{-2}\), while their contraction against the character supplies \(z_\nu\).

Substitute (1) into (9) before taking an absolute value. Both independent parameter marks are retained, and the native normalization cancels one thermal denominator:

$$
\frac{(1-q)_\nu(1-u)_\nu}{(1-h)_\nu^2}
a^P_{\lambda\rho}(\nu)a^Q_{\lambda\rho}(\nu)
=
\frac{(1-q)_\nu}{(1-h)_\nu}
E_{\lambda\rho}^{\nu}.
\tag{10}
$$

The finite density in (9) remains intact. Equations (2), (6), and (10) now apply together; no bound for a separately normalized density difference is required.

## Bath and cycle sum

Fix strict positive radii \(\rho_0,Q,U<1\), and choose \(Q<Q_1<1\). Put \(\delta=1-H\). For \(k=\ell(\nu)\),

$$
\left|\frac{(1-q)_\nu}{(1-h)_\nu}\right|
\le(2/\delta)^k.
\tag{11}
$$

The increasing ordering of the parts gives \(s_j\le jm_j\), and hence

$$
\frac{\prod_{j=1}^k(n+s_j)}{z_\nu}
\le
\frac{(n+1)_k}{\prod_m m_m(\nu)!},
\qquad
(n+1)_k=(n+1)\cdots(n+k).
\tag{12}
$$

Indeed, \(n+jm_j\le m_j(n+j)\), and the product of the \(m_j\) cancels the mode powers in \(z_\nu\).

Use

$$
p(n)Q^n\le\mathcal Z(Q/Q_1)Q_1^n,
\qquad
\sum_{n\ge0}(n+1)_kQ_1^n
=\frac{k!}{(1-Q_1)^{k+1}}.
\tag{13}
$$

The remaining cycle factor \(k!/\prod_m m_m(\nu)!\) counts the orderings of the parts. Consequently, for \(r\ge1\) and \(x\ge0\),

$$
\sum_{\nu\vdash r}
\frac{k!}{\prod_m m_m(\nu)!}x^k
=
\sum_{k=1}^r\binom{r-1}{k-1}x^k
=x(1+x)^{r-1}.
\tag{14}
$$

Thus the bath and cycle sum has an exponential cost in \(r\), with no source factorial. Taking \(|\chi^\eta(\nu)|\le f^\eta\), summing \(\sum_N\rho_0^N=(1-\rho_0)^{-1}\), and keeping the finite norm of the complete \(R_\infty\), gives constants \(A_0,C_0<\infty\), depending only on the strict parameter radii, such that

$$
\boxed{
|\mathcal C_\eta^0(\xi;q,h,u)|
\le A_0 f^\eta
\left(\frac{C_0}{1-H}\right)^r\mathcal Z(H),
\qquad
|\xi|\le\rho_0,\ |q|\le Q,\ |u|\le U,\ |h|\le H<1.
}
\tag{15}
$$

One may take

$$
C_0=K_U^2\left(1+\frac2{1-Q_1}\right)
$$

and absorb the remaining scalar factors into \(A_0\). The \(r=0\) case follows from the same bath estimate with an empty product.

## Joint coefficient norm

For target strict radii \(\rho,Q,U<1\), enlarge them once to fixed strict radii \(\rho_+,Q_+,U_+\). In (15), use those larger radii and a bath reserve beyond \(Q_+\). For the thermal variable choose

$$
H'=H+\frac{(1-H)^2}{4},\qquad
\delta'=1-H',\qquad
\frac34\delta\le\delta'\le\delta.
\tag{16}
$$

Cauchy estimates in all four variables and summation of their geometric coefficient bounds cost at most a parameter-dependent constant times \(\delta^{-2}\). The thermal factor satisfies

$$
\frac{\mathcal Z(H')}{\mathcal Z(H)}
\le e^{\pi^2/18}.
\tag{17}
$$

For example, the elementary estimate
\(\frac{d}{dH}\log\mathcal Z(H)\le\pi^2/[6(1-H)^2]\), integrated between the radii in (16), proves (17). Therefore (15) gives constants \(A,C<\infty\), independent of \(H,r,\eta\), with

$$
\boxed{
\|\mathcal C_\eta^0\|_{H,\rho,Q,U}
\le
A\,\delta^{-2}f^\eta
\left(\frac C\delta\right)^r\mathcal Z(H).
}
\tag{18}
$$

The factor \(C^r\) depends on the chosen tangential radii. This dependence has not been made universal.

## Whole character

For \(\tau\vdash b\), the complete extended source is

$$
\mathcal X_\tau^{\mathrm{ext}}(h)
=
\left\langle
\Pi_h(A,B)\,R_\infty\sum_{N\ge0}\xi^NW_NK_N(A,B),
s_\tau[hAB-1]\right\rangle,
\qquad
\Pi_h=\operatorname{Exp}\!\left[\frac{AB}{1-h}\right].
\tag{19}
$$

Its coefficient of \(h^d\) is \(X_{(d-b,\tau)}\) whenever \(d-b\ge\tau_1\). Move \(\Pi_h\) into the finite test symbol with the single-heat identity in [ward-schur-quotient-source.md](ward-schur-quotient-source.md). The established estimate, as recorded in [ward-generic-growing-tail.md, equation (15)](ward-generic-growing-tail.md#whole-character-source), is

$$
\sum_{r=0}^b\delta^{-r}
\bigl\|[e^{\mathcal D_h}s_\tau[hV-1]]_r\bigr\|_H^{\mathrm{dim}}
\le
\mathcal P_2(1/2)\,2^b f^\tau\delta^{-b}.
\tag{20}
$$

Increase \(C\) in (18) to at least one. Since \(r\le b\), applying (18) degree by degree in (20) gives

$$
\boxed{
\|\mathcal X_\tau^{\mathrm{ext}}\|_{H,\rho,Q,U}
\le
A'\,\delta^{-2}f^\tau
\left(\frac{2C}{\delta}\right)^b\mathcal Z(H).
}
\tag{21}
$$

This includes the full external Cauchy factor and every grand-rank summand.

## Sublinear window

The character dimension absorbs the entire factor \(\delta^{-b}\) after coefficient extraction. Write \(L=d-b\). The hook-length formula gives

$$
\frac{f^{(L,\tau)}}{\binom db f^\tau}
=
\prod_{j=1}^{L}
\frac{L-j+1}{L-j+1+\tau'_j}
\ge2^{-b}.
\tag{22}
$$

Indeed, \(1+\tau'_j/(L-j+1)\le2^{\tau'_j}\) and \(\sum_j\tau'_j=b\). Every tail-cell hook is unchanged by adjoining the first row, which proves the exact product in (22).

For \(d\ge4\) and \(0\le b\le d/2\), choose

$$
\delta=\max(d^{-1/2},b/d),\qquad H=1-\delta.
\tag{23}
$$

The convention for \(b=0\) is \(\delta^{-b}=\binom d0=1\). For \(b>0\),

$$
\delta^{-b}\le(d/b)^b\le\binom db.
$$

Also, \(\delta\le1/2\), so

$$
H^{-d}\le e^{2d\delta}\le e^{2\sqrt d+2b},
\qquad
\mathcal Z(H)\le\exp\!\left(\frac{\pi^2}{6\delta}\right)
\le e^{(\pi^2/6)\sqrt d},
\qquad
\delta^{-2}\le d.
\tag{24}
$$

Combining (21)--(24) proves the explicit dimension-normalized bound

$$
\boxed{
\|X_{(d-b,\tau)}\|_{\rho,Q,U}
\le
A' d\,f^{(d-b,\tau)}
\exp\!\left[\left(2+\frac{\pi^2}{6}\right)\sqrt d\right]
\left(4e^2C\right)^b,
\qquad d\ge4,\quad b\le d/2.
}
\tag{25}
$$

The partition must satisfy \(d-b\ge\tau_1\). The constants \(A',C\) are the same fixed-radius constants as in (21), up to harmless enlargement for the few smallest degrees.

Let \(w(d)\ge0\) be any prescribed function with \(w(d)=o(d)\). Uniformly over all valid partitions \(\mu=(d-b,\tau)\) with \(b\le w(d)\), equation (25) implies

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\le
f^\mu
\exp\!O_{\rho,Q,U}\!\left(
\sqrt d+w(d)
\right).
}
\tag{26}
$$

Thus, for each fixed sublinear window, one common sequence \(a_d=\exp(o(d))\) bounds every shape in that window with universal base \(B=1\). The sequence and its onset may depend on the fixed parameter radii and on the chosen window. This is stronger than the previously available condition \(b\log b=o(d)\). It does not give one common subexponential sequence over the entire unrestricted set \(b/d\to0\) without prescribing a window, and it does not absorb the radius-dependent \(C^b\) when \(b\) is a positive fraction of \(d\).

## All-tail degree bound

The same source estimate gives a quantitative bound for every valid tail size, with a radius-dependent exponential base. For \(d\ge4\) and \(0\le b<d\), choose instead

$$
\delta=\max\left(d^{-1/2},\frac b{d+b}\right),
\qquad H=1-\delta.
\tag{27}
$$

Again \(\delta\le1/2\), \(\delta^{-2}\le d\), and \(\mathcal Z(H)\le\exp[(\pi^2/6)\sqrt d]\). If the second term in (27) dominates, then \(H=d/(d+b)\) and

$$
\frac{H^{-d}\delta^{-b}}{\binom db}
\le
\left(1+\frac bd\right)^d
\left(1+\frac bd\right)^b
\le(2e)^b.
\tag{28}
$$

Here \(\binom db\ge(d/b)^b\) was used. If the first term dominates and \(b>0\), then \(b\le d/(\sqrt d-1)\), so

$$
\frac{\delta^{-b}}{\binom db}
\le\left(\frac b{\sqrt d}\right)^b
\le2^b,
\qquad
H^{-d}\le e^{2\sqrt d}.
\tag{29}
$$

The case \(b=0\) has the same bound with the empty-product convention. Combining either branch with (21) and (22) gives

$$
\boxed{
\|X_{(d-b,\tau)}\|_{\rho,Q,U}
\le
A' d\,f^{(d-b,\tau)}
\exp\!\left[\left(2+\frac{\pi^2}{6}\right)\sqrt d\right]
\left(8eC\right)^b,
\qquad d\ge4,\quad 0\le b<d.
}
\tag{30}
$$

Only the validity condition \(d-b\ge\tau_1\) is required. Absorbing \(d\) into the square-root exponential and the finitely many smaller degrees into the prefactor, this has the form

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\le
A_{\mathrm{rad}}\,f^\mu
e^{c_0\sqrt d}B_{\mathrm{rad}}^b,
\qquad
c_0=3+\frac{\pi^2}{6},
\quad
B_{\mathrm{rad}}=8eC.
}
\tag{31}
$$

The scalar \(c_0\) can be universal. The constants \(A_{\mathrm{rad}}\) and \(B_{\mathrm{rad}}\) may depend on the fixed strict radii.

## Diverging mean layer

Recall the physical shape penalty

$$
\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j).
$$

Let \(t(d)\to\infty\) be any prescribed function. On the sector \(b>0\) and \(\kappa_*(\tau)/b\ge t(d)\), eventually \(t(d)\ge\log B_{\mathrm{rad}}\). Equation (31) then gives

$$
B_{\mathrm{rad}}^b\le e^{\kappa_*(\tau)}.
$$

There are only finitely many degrees before that onset, and each has finitely many valid partitions, so they can be absorbed into a fixed prefactor. Consequently

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\le
A_{\mathrm{rad},t}\,f^\mu
e^{c_0\sqrt d}\,e^{\kappa_*(\tau)}
\qquad
\left(\frac{\kappa_*(\tau)}b\ge t(d)\right).
}
\tag{32}
$$

This is a universal physical tail base \(B=e\), with one common subexponential degree cost, on every prescribed sector whose mean layer diverges. No logarithmic rate of divergence is needed. Together with the sublinear-window conclusion, it leaves the macroscopic tail regime with bounded mean layer as the unresolved sector for the universal-base estimate.

## Remaining scope

The argument removes factorial growth by preserving the normalized complete multiplication word and the original centralizer. It uses the unrestricted partition pressure \(\mathcal Z(H)\), so it does not claim the scalar partition asymptotic or the stronger \(p(d)\) comparison.

The unresolved sector for the desired all-tail estimate is a tail of linear size with bounded \(\kappa_*(\tau)/b\), notably a long row, long column, or bounded-Durfee tail. Extending the universal-base conclusion there requires a universal source base or an additional grouped cancellation; replacing the existing \(K_U\) by a parameter-dependent prefactor has not been justified.
