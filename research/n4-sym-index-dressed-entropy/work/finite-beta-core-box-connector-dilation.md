# Common dilation and core-box connector pairing

Date: 2026-10-20. The left-contact connector in the exact binary-core completion has a derivative formula involving the common dilation of the contacted core and outlier. This derivative preserves the order of the selected scalar pole. Pairing the two faces of each contacted core box therefore gives its full box width times \(C^{-1}\), with an explicit norm of the complete binary source. The source norm is not estimated on the signed strip scale, so this result does not establish exponential suppression or a full-angle nonvanishing statement. The new deduction awaits independent review.

All parameters, physical currents, finite-regulator conventions, and scalar residue signs are those of [the exact contact completion](finite-beta-binary-core-contact-completion.md). That note already proves the decomposition into the naive full binary period, scalar fusion, and left-contact core-box faces. The present note estimates the paired faces without dropping either face or differentiating a midpoint-only source identity.

## Source and connector

Write \(K=N-1\), \(b=\beta/\gamma\), \(a=-b/4\), \(c=5\beta/4\), \(C=C_0N^4\), and

$$
z_D(y)=e^{c+(a+i)y},\qquad \gamma\leq y\leq9\gamma.
\tag{1}
$$

For a fixed contacted label \(j\), let \(S=\{0,\ldots,K-1\}\setminus\{j\}\), \(w_k=p^{q_k}\), and keep the exact hole factors

$$
A_k^S=\prod_{\substack{\ell\in S\\\ell\ne k}}R(w_k/w_\ell).
\tag{2}
$$

The complete spectator-lift sum is

$$
\Phi_j(z,z_o)=
\mathcal W_S\,W(z/z_o)
\prod_{k\in S}W(z/w_k)W(z_o/w_k)
\left[1+\frac{R(z/w_k)R(z_o/w_k)}{A_k^S}\right].
\tag{3}
$$

The product in (3) includes the bracket for each \(k\). Apparent singularities from separate \(R\) factors are interpreted through the exact finite spectator sum. The factors (2) are independent of the contacted coordinate. Although \(A_k^S=R(w_j/w_k)\) at the exact midpoint grid, that replacement is not valid for differentiation across a contacted core box.

Let \(x\) be the angle of the active left lift, so \(x=\xi_j+\gamma\), and let \(I=[x_-,x_+]\) be its increasing-angle box. For a left scalar band set \((\phi,\lambda)=(2\gamma,\delta)\); for a left \(v\) band set \((\phi,\lambda)=(3\gamma,\beta-\delta/2)\). Put

$$
\begin{aligned}
d(x,y)&=[bx-h_D(y)-\lambda/2-C|x-y+\phi|]_+,\\
\ell_0(x)&=(b+i)x,\qquad \ell(x,y)=\ell_0(x)-d(x,y),\\
Q_j(x,y)&=-\int_0^{d(x,y)}
\Phi_j(e^{(b+i)x-s},z_D(y))\,ds,\\
B_j(x)&=\frac1{(2\pi i)^2}\int_\gamma^{9\gamma}
Q_j(x,y)(a+i)\,dy .
\end{aligned}
\tag{4}
$$

The primitive vanishes outside its one left band. For a scalar band, its two one-sided values at \(x-y+\phi=0\) define the punctured integral, as in the contact-completion note. The scalar fusion residue has already been separated there. Formula (4) is the complete two-coordinate transgression; it includes the physical Jacobian.

## Fixed pole coordinate

Define

$$
\begin{aligned}
u&=C(x-y+\phi),&
A(x)&=(b-a)x-a\phi-c-\lambda/2,\\
d_C(x,u)&=A(x)+a u/C-|u|,&
u_-&=-\frac{A(x)}{1+a/C},\qquad
u_+=\frac{A(x)}{1-a/C}.
\end{aligned}
\tag{5}
$$

Every active midpoint box stays a distance \(c_1/K\) from its activation threshold. Thus \(A(x)>0\) throughout such a box for large \(N\). Its full band lies strictly inside the cap, and

$$
B_j(x)=
-\frac{a+i}{C(2\pi i)^2}
\int_{u_-}^{u_+}du\int_0^{d_C(x,u)}
\Phi_j\!\left(e^{(b+i)x-s},z_D(x+\phi-u/C)\right)ds.
\tag{6}
$$

There is no derivative contribution from \(u_\pm\), because the radial interval has zero length there. To differentiate the radial integral, use \(r=s-A(x)\). Its lower endpoint is \(-A(x)\), its upper endpoint is \(a u/C-|u|\), and the two arguments become

$$
z=e^{(b+i)x-A(x)-r},\qquad
z_o=z_D(x+\phi-u/C).
\tag{7}
$$

Both logarithmic \(x\)-derivatives in (7) equal \(a+i\). For a scalar band,

$$
\log(tz/z_o)=-\delta/2-r+(a+i)u/C,
\tag{8}
$$

so its singular point \((u,r)=(0,-\delta/2)\) is fixed under this differentiation. This change of variable avoids differentiating a moving pole through a radial interval.

Write \(D_z=z\partial_z\), \(D_o=z_o\partial_{z_o}\), and \(\mathcal D=D_z+D_o\). Differentiating (6) in the coordinates (7), with the same scalar puncture, gives the exact identity

$$
\boxed{
\begin{aligned}
B'_j(x)=-\frac{a+i}{C(2\pi i)^2}
\int_{u_-}^{u_+}\Biggl[
&(b-a)\Phi_j\!\left(e^{(b+i)x},z_D(x+\phi-u/C)\right)\\
&+(a+i)\int_0^{d_C(x,u)}
\mathcal D\Phi_j\!\left(e^{(b+i)x-s},z_D(x+\phi-u/C)\right)ds
\Biggr]du .
\end{aligned}}
\tag{9}
$$

The lower radial endpoint gives the first term. The integral term follows from the common dilation in (7). Crucially,

$$
\mathcal D\,W(z/z_o)=0,\qquad
\mathcal D(1-tz/z_o)=0.
\tag{10}
$$

Thus (9) creates no double scalar pole. Local absolute integrability in the two real coordinates \((u,r)\), after clearing the one simple scalar factor, justifies taking the puncture limit. This does not remove the scalar fusion term in the physical-current identity: that term comes from the jump of the original primitive when its cut is crossed, and remains separately present.

## Bound for a paired face

For each fixed spectator configuration, let \(\mathcal T_j\) be the entire radial domain in (6), with \(x\in I\), \(u\in[u_-,u_+]\), and \(0\leq s\leq d_C(x,u)\). Define

$$
\widehat\Phi_j=
\begin{cases}
(1-tz/z_o)\Phi_j,&\text{left scalar},\\
\Phi_j,&\text{left }v,
\end{cases}
\qquad
M_{0,j}=\sup_{\mathcal T_j}|\widehat\Phi_j|,
\qquad
M_{1,j}=\sup_{\mathcal T_j}|\mathcal D\widehat\Phi_j|.
\tag{11}
$$

These are norms of the complete source after summing all spectator lifts. No termwise sheet bound is used. The isolated-contact geometry excludes other divisors on this radial domain. In the \(v\) case the contacted pair also stays away from its \(v\) divisor: its initial height difference is at most \(3\beta/4\), whereas \(\lambda_v=\beta-\delta/2\).

For an active scalar box, the midpoint separation and the \(O(N^{-5})\) box width give

$$
A(x)\geq c_2/K,\qquad A(x)\geq2\delta
\tag{12}
$$

for all sufficiently large \(N\). At the initial core point the selected scalar denominator is

$$
1-\exp\!\left(A-\delta/2+(a+i)u/C\right).
\tag{13}
$$

Its real exponent is at least \(A/2\) for large \(C\), while the \(u\)-interval has length \(O(A)\). Hence the initial-point term in (9) has an integral bounded by a constant times \(M_{0,j}\), with no inverse box-width factor.

For the radial term, bounded real exponents and \(|u|/C<\pi\) imply

$$
\begin{aligned}
&\int_{u_-}^{u_+}du\int_0^{d_C}
\frac{ds}{
\left|1-\exp(A-\delta/2+a u/C-s+i u/C)\right|}\\
&\hspace{35mm}\leq c_3 A(1+\log C)
\leq c_4(1+\log C).
\end{aligned}
\tag{14}
$$

For example, integrating first in \(s\) bounds the integrand by a constant times \(1+\log(1+c_5AC/|u|)\); scaling \(u\) by \(A\) proves (14). The logarithmic singularity at \(u=0\) is integrable. By (10), exactly the same denominator bounds \(\mathcal D\Phi_j\) using \(M_{1,j}\).

Consequently, with constants independent of \(N\), the active box, and the spectator coordinates,

$$
\boxed{
|B_j(x_+)-B_j(x_-)|
\leq
\frac{c_6|I|}{C}
\begin{cases}
M_{0,j}+(1+\log C)M_{1,j},&\text{left scalar},\\
M_{0,j}+M_{1,j},&\text{left }v.
\end{cases}}
\tag{15}
$$

The constants depend only on the fixed contour parameters. A separate face has no factor \(|I|\); that factor is obtained only after pairing both faces through \(\int_I B'_j(x)\,dx\).

## Full box and angular gluing

Let the folded core box be \(\mathcal Q=\prod_{j=0}^{K-1}I_j^\xi\), with increasing \(\xi_j\) orientation and lengths \(\ell_j\). Denote the ordered spectator measure by

$$
\mu_{\widehat j}=
\bigwedge_{k\ne j}^{\text{increasing }k}
\frac{(b+i)d\xi_k}{2\pi i}.
\tag{16}
$$

Restoring this measure and integrating the paired faces gives, for either left band,

$$
|\mathcal E_j|
\leq \frac{c_6\ell_j}{C}
\int_{\mathcal Q_{\widehat j}}
\left[M_{0,j}+(1+\log C)M_{1,j}\right]
|\mu_{\widehat j}|.
\tag{17}
$$

The logarithm can be omitted for the \(v\) band. If the norms are replaced by their suprema over all spectator boxes, the right side becomes

$$
\frac{c_6\operatorname{Vol}(\mathcal Q)}{C}
\left|\frac{b+i}{2\pi}\right|^{K-1}
\left[M_{0,j}^{\rm all}+(1+\log C)M_{1,j}^{\rm all}\right].
\tag{18}
$$

Thus summing the contacted labels produces a full-volume bound and a sum of source norms, rather than an amplification by the reciprocal core-box width.

There is also an exact differential-form formulation of the gluing. Set an inactive band's \(B\) equal to zero, and define on \(\mathcal Q\)

$$
\mathfrak b=
\sum_{j=0}^{K-1}(-1)^j
\left[B_{j,\mathrm{s}}(\xi_j+\gamma)+B_{j,v}(\xi_j+\gamma)\right]
\mu_{\widehat j}.
\tag{19}
$$

All spectator dependence in each \(B\) is retained. In \(d\mathfrak b\), its spectator derivatives wedge to zero against \(\mu_{\widehat j}\); its contacted derivative is precisely (9). The full-angle completion therefore reads

$$
\boxed{
\mathcal I_{\rm phys}
=\mathcal I_{\rm naive}
+\int_{\mathcal Q}\rho_{\rm scalar}
+\int_{\partial\mathcal Q}\mathfrak b,
}
\tag{20}
$$

where \(\rho_{\rm scalar}\) is the sum of the oriented left and right fusion terms in equations (20) and (23) of the contact-completion note, with (16) restored. Both the uncorrected strip and the entire cap are included in \(\mathcal I_{\rm naive}\).

An artificial subdivision of the outlier interval recombines adjacent chain endpoints. Likewise, subdividing the same labeled core interval cancels its shared \(B\) face because its source and spectator data agree there. These statements do not identify the two outer faces of \(\mathcal Q\), different contacted labels, or the two binary lifts. The latter have a nonconstant meromorphic source multiplier, as established in the completion note. Closing the full outlier angle therefore does not by itself remove \(\int_{\partial\mathcal Q}\mathfrak b\).

Equations (15)–(18) control those surviving paired faces in terms of a specified exact-source norm. That norm may itself be exponentially large. In particular, \(C^{-1}\asymp N^{-4}\) and the restored full box volume alone give no comparison with the signed strip integral, and (20) still requires control of the naive full period and scalar fusion term.
