# Growing square family

Date: 2026-10-20. For every finite number $k$ of separated mixed pairs, there is a product of $k$ closed square tubes on the complexification of the original real core-trace manifold. Its exact residue retains all interactions between the $4k$ exceptional physical slots, the original source, and every remaining core spectator. The remaining core receives an entire multiplier and the exact Gaussian shift $M\mapsto M-2k$. At color confluence the grouped family has a cubic pole in each external separation variable. These facts require a growing captured cycle class when its intersection number is nonzero; they do not force a singular source after the full exceptional kernel and alphabet are retained. The deduction awaits independent review.

The one-square identities are [closed-square-current](double-scalar-closed-square-current.md), [mixed-square-capture](double-scalar-mixed-square-capture.md), and [trace-square-period](double-scalar-trace-square-period.md). The intended application is the completed mean-residue current of [closed-mean-current](double-scalar-closed-mean-current.md). No assertion below identifies that entire current with these square tubes or proves a nonzero whole-index contribution.

## Full scalar family

Let
$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\quad d\mu(z)=\frac{dz}{2\pi iz},
\quad \mathcal S=\{1,t,u,tu\}.
\tag{1}
$$

Take $k$ labeled external pairs $(v_\alpha,w_\alpha)$, $n\ge2k$ core slots, and $E=(v_1,w_1,\ldots,v_k,w_k)$. Keep the complete kernel:
$$
J_{n,k}(E)=\frac1{n!}\prod_{e<f}Q(E_e/E_f)
\oint\prod_{i<j}Q(x_i/x_j)\prod_{i,e}Q(x_i/E_e)
F(E,x)\,d\mu^n(x).
\tag{2}
$$

Here $F$ is the inherited physical regular source, for example $e^{R_N}B_N$, holomorphic on the deformation neighborhood. No smaller-rank source is substituted. The labeled external pairs have not been divided by an external Weyl factor.

A concrete local continuation starts with $|t|=|u|=r>1$, $|v_\alpha|=1$, and approaches every $w_\alpha/v_\alpha=tu$ from modulus less than $r^2$. Choose
$$
1<\rho<r<R<r\rho<r^2,\qquad |w_\alpha|/r<\rho.
\tag{3}
$$
Choose the finitely many center ratios generically so that cross-block factors have no zero or pole at the capture configuration. Moving each core circle from $C_\rho$ to $C_R$ crosses only the $2k$ sites $tv_\alpha,uv_\alpha$. Free-core pair divisors are excluded by $R<r\rho$; after a capture the new pair poles have radii $1,r^2$, outside the sweep. The one-square sequential contour argument therefore gives the complete subset expansion, retaining all bulk and partial captures.

Set $h_\alpha=\log(w_\alpha/(tu v_\alpha))$. To contribute to the joint residue in all $h_\alpha$, every pair must capture both its sites: $Q(w_\alpha/v_\alpha)$ has a simple zero, and zero or one capture at that pair supplies no $h_\alpha^{-1}$ term. Cross-block factors are holomorphic in the chosen polydisk. Thus, with $m=n-2k$,
$$
\boxed{\begin{aligned}
\oint_{\gamma_1\times\cdots\times\gamma_k}
J_{n,k}(E)\prod_\alpha d\mu(w_\alpha)
={}&\frac{C_\square^k}{m!}
\prod_{\alpha<\beta}\mathcal B(v_\alpha/v_\beta)\\
&\times\oint_{C_R^m}\prod_{i<j}Q(x_i/x_j)
\prod_{i,\alpha}\prod_{s\in\mathcal S}Q(x_i/(v_\alpha s))\\
&\hspace{12mm}\times F\!\left(\bigcup_\alpha v_\alpha\mathcal S,x\right)d\mu^m(x),
\end{aligned}}
\tag{4}
$$
where the $\gamma_\alpha$ are positive small circles about $w_\alpha=tu v_\alpha$, and
$$
C_\square=Z_{tu}R_t^2R_u^2Q(t/u),\qquad
\mathcal B(z)=\prod_{a,b\in\mathcal S}Q(za/b).
\tag{5}
$$

There are $n!/(n-2k)!$ assignments of core labels to the $2k$ distinct labeled sites, canceling the original core Weyl factor. No $k!$ occurs because the external pairs are labeled. Subsequent external symmetrization must retain its own original normalization.

Equation (4) includes every spectator and its interaction with all four slots of each square. When $n=2k$, the final integral is empty and the local period is nonzero whenever the full displayed source evaluation is nonzero. The physical exponential source has that property. An additional filter's actual value stays in (4), and no nonvanishing claim is made where it vanishes. When $n>2k$, the remaining signed integral can vanish; it is not replaced by its absolute value.

The full cross interaction telescopes to
$$
\mathcal B(z)=\mathcal H(z)\mathcal H(z^{-1}),\qquad
\mathcal H(z)=\prod_{a,b=0}^{1}
\frac{(1-zt^{-a}u^{-b})(1-zt^{2-a}u^{2-b})}
{(1-zt^{2-a}u^{-b})(1-zt^{-a}u^{2-b})}.
\tag{6}
$$
Indeed, the square difference multiplicities have shift polynomial $(2+t+t^{-1})(2+u+u^{-1})$. Multiplying by the one-direction factor's exponent polynomial $(1-t)(1-u)$ gives $(1+t^{-1})(1+u^{-1})(1-t^2)(1-u^2)$, which is (6). Thus $\mathcal B$ is not one; at generic scalars it has a double zero at $z=1$. Its zeros and poles are avoided in this local construction, but increasing $k$ in a fixed compact chart need not preserve uniform clearance. The additional center divisors retained by the captured slots are detailed in [square-center-kernel](double-scalar-square-center-kernel.md).

## Original trace tube

Use the additive convention of the trace-square note:
$$
\Lambda=\lambda_t+\lambda_u,\quad d=\lambda_u-\lambda_t,\quad
a_\alpha^\pm=m_\alpha\pm\frac{\Lambda+y_\alpha}{2},
$$
$$
A_\alpha=m_\alpha+\frac{d+y_\alpha}{2},\quad
D_\alpha=m_\alpha+\frac{-d+y_\alpha}{2},\quad
r_{\alpha1}=x_{\alpha1}-A_\alpha,\quad
r_{\alpha2}=x_{\alpha2}-D_\alpha.
\tag{7}
$$

Let the remaining core coordinates have sum $S$, and fix the original real core trace $T$. Choose a real base obeying
$$
2\sum_{\alpha=1}^k\mu_\alpha+S=T,\qquad
m_\alpha=\mu_\alpha-\frac{y_\alpha+r_{\alpha1}+r_{\alpha2}}2.
\tag{8}
$$
Then
$$
\begin{aligned}
x_{\alpha1}&=\mu_\alpha+d/2+(r_{\alpha1}-r_{\alpha2})/2,\\
x_{\alpha2}&=\mu_\alpha-d/2-(r_{\alpha1}-r_{\alpha2})/2,\\
a_\alpha^+&=\mu_\alpha+\Lambda/2-(r_{\alpha1}+r_{\alpha2})/2,\\
a_\alpha^-&=\mu_\alpha-\Lambda/2-y_\alpha-(r_{\alpha1}+r_{\alpha2})/2.
\end{aligned}
\tag{9}
$$

Each captured pair has sum exactly $2\mu_\alpha$ throughout its tube. The original core trace is therefore exactly $T$, including at positive scalar regulators. No Fourier interchange or complex substitution for $T$ is used. Positive circles
$$
|r_{\alpha1}|,|r_{\alpha2}|\ll |y_\alpha|=\eta_\alpha
\tag{10}
$$
exclude the opposing poles $r_{\alpha j}=-y_\alpha$, all other blocks, and every additional physical divisor when the radii are sufficiently small. They form a closed $3k$-torus inside the original complexified trace manifold at each base point. For every finite $k$, generic midpoints in an interior real trace chart admit such radii; the radii need not be uniform in $k$.

In the unit-speed coordinates and transported orientation of the one-square trace note, the exact measure is
$$
\begin{aligned}
dH_{n-1}(x)\prod_\alpha da_\alpha^+da_\alpha^-
={}&\sqrt n\,\delta\!\left(2\sum_\alpha\mu_\alpha+S-T\right)
\prod_\alpha d\mu_\alpha\,d^mx\\
&\times\prod_\alpha dr_{\alpha1}dr_{\alpha2}dy_\alpha.
\end{aligned}
\tag{11}
$$
Here $d\mu_\alpha$ is the additive midpoint differential, not (1)'s multiplicative measure. The untraced four-coordinate transformation in each block has determinant of absolute value one; induced core measure is $\sqrt n\,\delta(\sum x_i-T)d^nx$. Eliminating any one midpoint gives $\sqrt n/2$, not $2^{-k}\sqrt n$, because there is only one trace equation.

For $n=2k$, the base has dimension $k-1$. The resulting coefficient is generically a nonzero density on that base, not an asserted nonzero integral over its whole physical domain. For $n\gg k$, every remaining real core coordinate and the same trace constraint remain. Pairwise preservation also avoids an artificial $O(k\eta)$ displacement from assigning all normal corrections to one midpoint.

## Reflected spectator factor

Retain $v_b(z)=4\sinh(\pi bz)\sinh(\pi z/b)$ and the notation $c_b,\kappa_b,K_b$ of the mixed-square note. Set
$$
L_{\alpha,y_\alpha}(x)=
\Psi_b(x-A_\alpha)\Psi_b(x-D_\alpha)
\Psi_b(A_\alpha-y_\alpha-x)\Psi_b(D_\alpha-y_\alpha-x).
\tag{12}
$$
The core factor is $V_n(x)\prod_{i,\alpha}L_{\alpha,y_\alpha}(x_i)$, with the $k$ diagonal external factors $\Psi_b(y_\alpha+2\omega)$ and the actual source. Keep every other external interaction in $P_{\rm ext}(y,m)$, including cross mixed third-chiral factors, the external vector, and all outgoing light factors. These are only assumed holomorphic on the selected separated local chart.

At $y_\alpha=0$, put $C_\alpha=\{A_\alpha,D_\alpha\}=\{m_\alpha+d/2,m_\alpha-d/2\}$. Each remaining core slot satisfies
$$
\boxed{
\prod_{\alpha=1}^k v_b(x-A_\alpha)v_b(x-D_\alpha)L_{\alpha,0}(x)
=\kappa_b^{2k}
e^{\pi i\sum_\alpha[(x-A_\alpha)^2+(x-D_\alpha)^2]}.
}
\tag{13}
$$
Thus a Gaussian $e^{-\pi iMx^2-\pi iLx}$ becomes
$$
\kappa_b^{2k}e^{\pi i\sum_\alpha(A_\alpha^2+D_\alpha^2)}
e^{-\pi i(M-2k)x^2-\pi i[L+2\sum_\alpha(A_\alpha+D_\alpha)]x}.
\tag{14}
$$
This multiplies the inherited source and does not reconstruct an independent lower-rank HS source. Any subsequent estimate needing a positive level must check $M-2k$.

For two blocks, with $\delta=m_\alpha-m_\beta$, the captured-core vector and cross outgoing-light factor is exactly
$$
\begin{aligned}
\mathcal V_{\alpha\beta}
&=v_b(\delta)^2v_b(\delta+d)v_b(\delta-d),\\
\mathcal T_{\alpha\beta}
&=\mathcal V_{\alpha\beta}
\prod_{c\in C_\alpha}L_{\beta,0}(c)
\prod_{c\in C_\beta}L_{\alpha,0}(c)\\
&=\frac{\kappa_b^8e^{8\pi i\delta^2+4\pi id^2}}
{v_b(\delta)^2v_b(\delta+d)v_b(\delta-d)}.
\end{aligned}
\tag{15}
$$
Every factor of $P_{\rm ext}$ must still multiply this expression. It is not a replacement for the full inter-square kernel (6).

With
$$
\mathcal R_b(d)=\operatorname*{Res}_{y=0}K_b(y,d)
=\frac{4\pi^2c_b^5\kappa_b^2e^{2\pi id^2}}{v_b(d)},
\tag{16}
$$
the complete joint period, before trace coarea, is
$$
\boxed{\begin{aligned}
(2\pi i)^{3k}\frac{\mathcal R_b(d)^k}{(n-2k)!}
P_{\rm ext}(0,m)\prod_{\alpha<\beta}\mathcal T_{\alpha\beta}
\int V_{n-2k}(x)\prod_{j,\alpha}S_{\alpha,0}(x_j)\\
\times H_n(C_1,\ldots,C_k,x;0,m)\,d^{n-2k}x,
\end{aligned}}
\tag{17}
$$
where $S_{\alpha,0}$ is the $\alpha$th entire factor in (13), and $H_n$ is the full inherited regular source. The trace version applies (11), sets $m_\alpha=\mu_\alpha$ after the residues, and keeps the real base constraint. It does not move the trace to a complex section before taking residues. Bulk and incomplete captures cannot alter this joint period: at least one external variable then has no residue. The remaining signed integral is not claimed nonzero.

## Growing pole and jet

For distinct colors, the collapsed external function has, at generic nonvanishing local source density, a joint Laurent term
$$
\frac{A(m,x)}{y_1\cdots y_k},\qquad A(m,x)\ne0.
\tag{18}
$$
Its pullback to a generic simultaneous line $y_\alpha=c_\alpha y$ has pole order $k$, unless a source zero or further signed integration annihilates the coefficient.

At coincident colors, retain all three neighboring composite divisors. The exact grouped one-block factor is
$$
K_b(y,0)=-\frac{(4\pi^2)^2c_b^9}{y^3}+O(y^{-2}).
\tag{19}
$$
For separated blocks, assume the other physical divisors still have clearance at this color confluence. This excludes an additional outgoing-wall resonance at the same point; no uniform claim at such a higher collision is made here. The family then has leading multidegree $(-3,\ldots,-3)$. Derivatives of the regular source do not change this leading coefficient: in each block the quadratic vector zero selects its constant value in the double core residue. Incomplete captures have lower order in at least one variable. The common-line pole can therefore have order $3k$.

Pairing the leading product $\prod y_\alpha^{-3}$ with a holomorphic test factor extracts its coefficient of $\prod y_\alpha^2$, equivalently $\prod_\alpha\partial_{y_\alpha}^2/(2!)^k$ at zero. The total jet degree is $2k$; on one common line a pole of order $3k$ can involve derivatives through order $3k-1$. These describe the possible collapsed-current structure, not a lower bound on its norm or on the complete physical index.

## Source width and captured class

If all $4k$ exceptional physical slots are retained and their complete kernel is factored as $K_{4k}$, the remaining regular factor is the original holomorphic source on those slots. The nonzero periods belong to a Leray cycle of this full kernel. They do not imply a singularity of the original $F$. Spectator interactions must remain in their displayed full kernel or in the exact reflected expression (13), rather than being declared part of a holomorphic regular source without checking them.

The square alphabet has depth two independently of $k$. If the source ratio-annulus has spare width $a\asymp\beta$, the centers have a common modulus, and $2\log q_{\max}$ fits in a fixed fraction of $a$, every $v_\alpha\mathcal S$ lies in that same annulus. An ambient coordinatewise neighborhood of width a fixed fraction of $a$ fits independently of $k$. The trace chart (9) displaces each physical slot only by its own local normals. No $k\log q_{\max}$ radial accumulation is needed on this stratum. This controls domain width; neither the source norm nor the clearance of all inter-square divisors is thereby uniform in $k$.

After the captured slots are integrated out, a coefficient with (18) or (19) is not holomorphic on an ordinary annulus crossing those walls. Grouping the confluent divisors retains the cubic coefficient; it does not make the collapsed coefficient holomorphic. A fixed-width holomorphic-source estimate can therefore be used in the enlarged full-kernel representation but cannot simply be transferred to the collapsed coefficient.

There are $2k$ original external slots, $2k$ captured original-core slots, and $4k$ exceptional physical slots in total. If $D_{\rm ext}=2k$, the construction uses $D_{\rm ext}$ core marks and an exceptional alphabet of size $2D_{\rm ext}$. In attached-diagram counting, the same $k$ squares instead use $k$ root anchors and auxiliary deficit $3k$. These conventions should not be conflated.

The unresolved estimate is the norm of the completed current with these possible captured classes, their actual intersection numbers, the full cross kernel, and the signed remaining core. This family does not show that every closed-mean restoration has nonzero winding around every product wall. Eliminating it from a proposed continuation requires zero total intersection number or a compensating current with the identical source and trace prescription. Holomorphy of the uncollapsed physical source alone proves neither.
