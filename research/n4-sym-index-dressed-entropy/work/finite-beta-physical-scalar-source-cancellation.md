# Physical scalar cancellation and the surviving fusion face

Date: 2026-10-22. The scalar source residues of the naive binary period cancel exactly against the right physical fusion current and the radially transported left fusion current. This identity holds throughout the folded core boxes, with the exact off-grid Bethe factors retained. The completed physical packet is a signed Bethe-residue bulk plus the outer core-box faces of the original contact connector minus a new fusion connector. The new connector is independent of the contact steepness. Consequently the cancellation of the scalar source residues does not justify replacing the physical packet by its Bethe bulk. The deduction awaits independent review.

The physical current, orientation, and full two-coordinate Jacobian come from [contact completion](finite-beta-binary-core-contact-completion.md). The old connector estimate is [common dilation and core-box pairing](finite-beta-core-box-connector-dilation.md). The one-period primitive used below is a specialization of [Bethe current closure](finite-beta-bethe-current-closure.md). At the exact midpoint grid, the result identifies the two scalar terms in [the midpoint period reduction](finite-beta-binary-grid-period-reduction.md).

## Exact source throughout the box

Keep the finite regulator and parameters of contact completion. In particular,

$$
K=N-1,\quad p=e^{-\beta-i\gamma},\quad
t=e^{-\delta+2i\gamma},\quad v=e^{-\beta+\delta/2+3i\gamma},\quad
\delta=\beta/N^2,\quad \gamma=\pi/5.
\tag{1}
$$

Let \(q_j\) range in its \(O(N^{-5})\) box around \((j+1/2)/K\), and put \(w_j=p^{q_j}\), \(\xi_j=-\gamma q_j\). Write

$$
\begin{aligned}
\mathcal W_K&=\prod_{j<k}W(w_j/w_k),&
A_j&=\prod_{k\ne j}R(w_j/w_k),\\
H_{\mathbf q}(z)&=\prod_jW(z/w_j)
\left[1+\frac{R(z/w_j)}{A_j}\right],&
A_{\mathbf q}(z)&=\prod_jR(z/w_j).
\end{aligned}
\tag{2}
$$

Every bracket in (2) belongs inside its displayed product. Thus \(\mathcal W_KH_{\mathbf q}\) is the complete naive binary source. No midpoint substitution \(A_j=1\) is made here.

For a contacted label \(j\), retain the exact hole factor

$$
A_k^S=\prod_{\substack{\ell\ne j,k}}R(w_k/w_\ell)
=A_k R(w_j/w_k),\qquad k\ne j.
\tag{3}
$$

The full fusion source and scalar coefficient are

$$
\begin{aligned}
\Psi_j(z)
&=\mathcal W_S\prod_{k\ne j}
W(z/w_k)W(z/(tw_k))
\left[1+\frac{R(z/w_k)R(z/(tw_k))}{A_k^S}\right],\\
r_\delta&=\lim_{x\to t}(1-t/x)W(x).
\end{aligned}
\tag{4}
$$

For fixed spectators, \(\Psi_j\) depends on the contacted coordinate only through its argument. This remains true throughout the entire box.

## Off-grid period primitive

The exact shift laws give

$$
H_{\mathbf q}(pz)=A_{\mathbf q}(z)H_{\mathbf q}(z),\qquad
A_{\mathbf q}(pz)=A_{\mathbf q}(z).
\tag{5}
$$

Consequently the meromorphic function

$$
\boxed{G_{\mathbf q}(z)=\frac{H_{\mathbf q}(z)}{A_{\mathbf q}(z)-1},\qquad
G_{\mathbf q}(pz)-G_{\mathbf q}(z)=H_{\mathbf q}(z)}
\tag{6}
$$

is a one-period primitive at every point of the core box.

Let \(C\) be the complete naive strip-plus-cap contour with increasing-angle orientation and height

$$
h_C(\theta)=
\begin{cases}
\beta\theta/\gamma,&-\gamma\leq\theta\leq\gamma,\\
\beta(5-\theta/\gamma)/4,&\gamma\leq\theta\leq9\gamma.
\end{cases}
\tag{7}
$$

The contour \(pC\), whose height is \(h_C(\theta+\gamma)-\beta\), lies inside or coincides with \(C\). Equation (6) gives

$$
\int_C H_{\mathbf q}(z)\frac{dz}{2\pi iz}
=\int_{pC-C}G_{\mathbf q}(z)\frac{dz}{2\pi iz}.
\tag{8}
$$

The right side is the negative boundary of the positive shell \(C-pC\). Where auxiliary Bethe poles meet a common boundary, use the same small radial translation on both contours and then take its limit. The logarithmic residues at Bethe poles are invariant under \(z\mapsto pz\), by (6) and the regularity of \(H_{\mathbf q}\) there. Thus a Bethe orbit has total shell incidence one, including when representatives occur on the canceled strip. Equivalently, successive multiplication by \(p\) enters the nested contour exactly once; coincident boundary segments are canceled with the same prescription.

Denote the sum of logarithmic residues of \(G_{\mathbf q}\) over the Bethe divisor \(A_{\mathbf q}=1\), one representative modulo \(p\), by

$$
\mathcal B(\mathbf q)=\sum_{\alpha}
\operatorname*{Res}_{z=z_\alpha}G_{\mathbf q}(z)\frac{dz}{z}.
\tag{9}
$$

At a simple root its summand is \(H_{\mathbf q}(z_\alpha)/(z_\alpha A'_{\mathbf q}(z_\alpha))\). The definition by residues also covers a confluent root without separating it into ill-defined simple terms. Near the midpoint configuration the generic divisor has degree \(3K\); the arguments below do not require a choice of its individual labels.

## Source inventory on the physical shell

The ratio \(H_{\mathbf q}/(A_{\mathbf q}-1)\) introduces no selected-flavor pole beyond the original gamma source. Indeed, at a pole of \(R_j=R(z/w_j)\), its numerator factor and denominator have the same leading power, with finite quotient

$$
\frac{\prod_k(1+R_k/A_k)}{\prod_kR_k-1}
\longrightarrow
\frac1{A_j}\prod_{k\ne j}\frac{1+R_k/A_k}{R_k}.
\tag{10}
$$

At a zero of \(R_j\), the denominator tends to \(-1\) and no pole is introduced. Distinct labels have disjoint selected phase divisors: their phase difference is \(\gamma(q_j-q_k)\) plus an integer multiple of \(\gamma\), and \(q_j-q_k\) is neither zero nor an integer throughout the boxes. The paired vector factor has no poles, since

$$
\frac1{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}
=-x^{-1}\theta(x;p)^2.
\tag{11}
$$

The possible remaining source poles are therefore \(t p^n w_j\), \(p^{-n}w_j/t\), \(v p^n w_j\), and \(p^{-n}w_j/v\), with \(n\geq0\), subject to removable cancellations.

For the two scalar points with \(n=0\), the strict shell conditions are

$$
\begin{aligned}
tw_j\in C-pC
&\quad\Longleftrightarrow\quad
q_j<\frac25-\frac{4\delta}{5\beta},\\
w_j/t\in C-pC
&\quad\Longleftrightarrow\quad
q_j>\frac35+\frac{4\delta}{5\beta}.
\end{aligned}
\tag{12}
$$

For example, at \(tw_j\), the logarithmic radius minus the inner-shell height is \(\beta(2-5q_j)/4-\delta\). At \(w_j/t\), the outer height minus the logarithmic radius is \(\beta(5q_j-3)/4-\delta\). The midpoint grid is at distance at least \(1/(10K)\) from \(2/5\) and \(3/5\), and the boxes and regulator shifts are smaller. Hence the label sets in (12) are exactly the physical left and right scalar sets, denoted \(J_L\) and \(J_R\), throughout every box for large \(N\).

There are no other source poles in the shell. The inward scalar descendant with \(n=1\) lies below the inner profile at angle \((1-q_j)\gamma\); those with \(n\geq2\) lie below its global minimum \(-2\beta\). The first outward scalar descendant lies above the outer cap at angle \((9-q_j)\gamma\), and those with \(n\geq2\) lie above its maximum \(\beta\). For the doubled flavor, the inward \(n=0\) point has inner-height difference

$$
-\frac{\beta(1+5q_j)}4+\frac\delta2<0,
\tag{13}
$$

while the outward point has outer-height excess \(\beta(6-5q_j)/4-\delta/2>0\). All further doubled-flavor descendants lie outside the global height range. The endpoint clearances \(q_j,1-q_j\geq c/K\gg\delta\) justify these last strict inequalities uniformly over the boxes.

## Exact identification of the scalar source

At \(z=tw_j\), the scalar factor has logarithmic residue \(+r_\delta\), and (10) gives

$$
\begin{aligned}
\operatorname*{Res}_{z=tw_j}G_{\mathbf q}(z)\frac{dz}{z}
&=\frac{r_\delta}{A_j}
\prod_{k\ne j}W(tw_j/w_k)
\frac{1+R(tw_j/w_k)/A_k}{R(tw_j/w_k)}\\
&=\boxed{\frac{r_\delta}{\mathcal W_K}
\Psi_j(tp^{-1}w_j)}.
\end{aligned}
\tag{14}
$$

The second line uses (3), \(W(p^{-1}x)=W(x)/R(x)\), and \(\prod_{k\ne j}R(w_j/w_k)=A_j\). In particular, the pole of the one-period primitive is at \(tw_j\), whereas the corresponding fused root is \(tp^{-1}w_j\). Their identification in (14) uses the full source multiplier.

At \(z=w_j/t\), the scalar factor has logarithmic residue \(-r_\delta\). Here \(R(z/w_j)=0\), so \(A_{\mathbf q}-1=-1\), and

$$
\begin{aligned}
\operatorname*{Res}_{z=w_j/t}G_{\mathbf q}(z)\frac{dz}{z}
&=r_\delta\prod_{k\ne j}W(w_j/(tw_k))
\left[1+\frac{R(w_j/(tw_k))}{A_k}\right]\\
&=\boxed{\frac{r_\delta}{\mathcal W_K}\Psi_j(w_j)}.
\end{aligned}
\tag{15}
$$

Thus define

$$
L(\mathbf q)=r_\delta\sum_{j\in J_L}\Psi_j(tp^{-1}w_j),\qquad
R(\mathbf q)=r_\delta\sum_{j\in J_R}\Psi_j(w_j).
\tag{16}
$$

The complete off-grid naive period identity is

$$
\boxed{
\mathcal W_K\int_C H_{\mathbf q}(z)\frac{dz}{2\pi iz}
=-\mathcal W_K\mathcal B(\mathbf q)-L(\mathbf q)-R(\mathbf q).
}
\tag{17}
$$

Both scalar signs in (17) follow from the negative shell boundary in (8). Possible vanishing of an individual source residue causes no problem: the corresponding term on both sides is zero.

## Left fusion transport and its boundary

The right physical fusion current is already \(R(\mathbf q)\) with the unchanged core measure. For a left label, put

$$
x=\xi_j+\gamma,\qquad
z_c(x)=z_D(x+2\gamma),\qquad
z_t(x)=t e^{(b+i)x}=tp^{-1}w_j,
\tag{18}
$$

where \(b=\beta/\gamma\), \(a=-b/4\), and \(z_D(y)=\exp[5\beta/4+(a+i)y]\). The actual left fusion current is

$$
r_\delta\Psi_j(z_c(x))\frac{(a+i)\,dx}{2\pi i}.
\tag{19}
$$

Its root is on the cap, not at \(z_t\). Define the outward radial fusion primitive

$$
\boxed{
E_j(x)=\frac{r_\delta}{2\pi i}
\int_{z_c(x)}^{z_t(x)}\Psi_j(z)\,d\log z.
}
\tag{20}
$$

This radial segment crosses no spectator divisor. Its root and child phases are \(\xi_j+3\gamma\) and \(\xi_j+\gamma\); every potential spectator divisor again requires \(q_j-q_k\) to be an integer. The exact hole factors remain fixed as \(x\) varies. Ordinary differentiation therefore gives

$$
\boxed{
E'_j(x)=\frac{r_\delta}{2\pi i}
\left[(b+i)\Psi_j(z_t(x))-(a+i)\Psi_j(z_c(x))\right].
}
\tag{21}
$$

For \(I_j=[x_-,x_+]\), the oriented transport identity is consequently

$$
\int_{I_j}r_\delta\Psi_j(z_c)\frac{(a+i)\,dx}{2\pi i}
=\int_{I_j}r_\delta\Psi_j(z_t)\frac{(b+i)\,dx}{2\pi i}
-E_j(x_+)+E_j(x_-).
\tag{22}
$$

The left top current has exactly the original core tangent, as needed for (16). There are no extra fusion residues in this transport. The two displayed endpoint terms are outer faces of the contacted core box.

## Completed physical identity on the full box

Let \(\mathcal Q=\prod_j I_j^\xi\) have increasing \(\xi_j\) orientation and define

$$
\mu=\bigwedge_{j=0}^{K-1}\frac{(b+i)d\xi_j}{2\pi i},\qquad
\mu_{\widehat j}=\bigwedge_{k\ne j}^{\text{increasing }k}
\frac{(b+i)d\xi_k}{2\pi i}.
\tag{23}
$$

Let \(B_{j,\mathrm s},B_{j,v}\) be the original left scalar and left doubled-flavor connector integrals from contact completion, with an inactive band's value set to zero. Set

$$
\begin{aligned}
\mathfrak b
&=\sum_j(-1)^j
\left[B_{j,\mathrm s}(\xi_j+\gamma)+B_{j,v}(\xi_j+\gamma)\right]
\mu_{\widehat j},\\
\mathfrak e
&=\sum_{j\in J_L}(-1)^jE_j(\xi_j+\gamma)\mu_{\widehat j}.
\end{aligned}
\tag{24}
$$

All spectator dependence is retained. The sign \((-1)^j\) inserts the differentiated contacted coordinate into the ordered core volume form. Spectator derivatives wedge to zero against \(\mu_{\widehat j}\).

Contact completion, including both left bands, both right bands, and the full physical Jacobian, together with (22), first gives

$$
\mathcal I_{\rm phys}
=\int_{\mathcal Q}\left[
\mathcal W_K\int_C H_{\mathbf q}(z)\frac{dz}{2\pi iz}
+L(\mathbf q)+R(\mathbf q)\right]\mu
+\int_{\partial\mathcal Q}(\mathfrak b-\mathfrak e).
\tag{25}
$$

The integrated right \(v\) correction is zero; the left \(v\) correction is included in \(\mathfrak b\). Substitution of (17) proves the full-box identity

$$
\boxed{
\mathcal I_{\rm phys}
=-\int_{\mathcal Q}\mathcal W_K(\mathbf q)\mathcal B(\mathbf q)\,\mu
+\int_{\partial\mathcal Q}(\mathfrak b-\mathfrak e).
}
\tag{26}
$$

Only the common unchanged fugacity and Weyl prefactor is omitted. Equation (26) is exact throughout the finite core boxes; it does not require replacing their integral by its midpoint value or assigning an off-grid meaning to a midpoint-only primitive.

## Midpoint correspondence

At the exact grid, put \(\rho=p^{1/K}\) and

$$
T_h=\prod_{\substack{0\leq k<K\\k\ne h}}W(t\rho^{h-k}),\qquad
Q(t)=\prod_{h=1}^{K-1}\left[1+R(t\rho^h)^{-1}\right].
\tag{27}
$$

The latter product is the scalar-pole value of the cleared multiplier in the midpoint period primitive. Direct substitution into (4) gives

$$
\frac{\Psi_j(tp^{-1}w_j)}{\mathcal W_K}=Q(t)T_j,\qquad
\frac{\Psi_j(w_j)}{\mathcal W_K}=Q(t)T_{K-1-j}.
\tag{28}
$$

For sufficiently large \(N\), the number of labels in either scalar set is

$$
M=\left\lfloor\frac{2K}{5}+\frac12-\frac{4K\delta}{5\beta}\right\rfloor
=\left\lfloor\frac{2K}{5}+\frac12\right\rfloor.
\tag{29}
$$

The half-grid distance from the threshold makes the regulator shift harmless in this equality. Thus the scalar coefficient in the midpoint period reduction satisfies

$$
\boxed{
L(\mathbf s)=R(\mathbf s)
=\mathcal W_K(\mathbf s)\,\mathfrak r_s,
\qquad
\mathfrak r_s=Q(t)r_\delta\sum_{h=0}^{M-1}T_h.
}
\tag{30}
$$

Each side cancels one of the two negative scalar terms in that naive period. The \(3K\) Bethe residues in (9) group into its three torsion classes, so

$$
\mathcal B(\mathbf s)=
\mathfrak r_1+\mathfrak r_{-1}+\mathfrak r_{-\sqrt\rho}.
\tag{31}
$$

For example, the midpoint \(\rho\)-primitive is the sum of the \(K\) translates of (6); taking a torsion residue sums the corresponding \(K\) one-period residues. This proves (31) without changing the shell incidence.

## Exact label transfer of the fusion face

There is a useful additional reduction of the new face at the exact grid. For \(j\in J_L\), define

$$
F_j(s)=\frac{\Psi_j(tp^{-1}w_j e^{-s})}{\mathcal W_K},\qquad
D_j=\frac{\beta(2-5q_j)}4-\delta.
\tag{32}
$$

Then \(z_c=z_t e^{-D_j}\) and

$$
E_j=\frac{r_\delta\mathcal W_K}{2\pi i}
\int_0^{D_j}F_j(s)\,ds,\qquad F_j(0)=Q(t)T_j.
\tag{33}
$$

In terms of a single factor,

$$
\begin{aligned}
f_s(x)&=\frac{W(te^{-s}x)W(e^{-s}x)}{W(x)}
\left[\frac1{R(te^{-s}x)R(e^{-s}x)}+\frac1{R(x)}\right],\\
F_j(s)&=\prod_{\substack{j-K+1\leq h\leq j\\h\ne0}}f_s(\rho^h).
\end{aligned}
\tag{34}
$$

The exact shift of \(f_s\) yields, for adjacent labels before the wrap,

$$
\boxed{
\frac{F_{j+1}(s)}{F_j(s)}
=\frac{R(t\rho^{j+1}e^{-s})R(\rho^{j+1}e^{-s})}
{R(\rho^{j+1})},\qquad
D_{j+1}=D_j-\frac{5\beta}{4K}.
}
\tag{35}
$$

The quotient is understood as the corresponding meromorphic multiplicative identity if a factor vanishes. Formula (35) reduces all labels to one fused source, but transfers them at fixed \(s\). The actual cap endpoints have different \(D_j\), so it does not by itself telescope their sum.

More explicitly, the coefficient of \(d\mathfrak e\) relative to \(\mathcal W_K\mu\) at the grid is

$$
\boxed{
\frac{d\mathfrak e}{\mathcal W_K\mu}
=r_\delta\sum_{j=0}^{M-1}
\left[F_j(0)-\frac{a+i}{b+i}F_j(D_j)\right].
}
\tag{36}
$$

This equality uses the exact contacted-coordinate derivative (21), evaluated at the grid; it does not differentiate a midpoint substitution in (34). The last active labels have

$$
K D_{M-1-n}
=\frac{5\beta}{4}(r_K+n)-K\delta,\qquad
r_K=\left\{\frac{2K}{5}+\frac12\right\}
\in\left\{\frac1{10},\frac3{10},\frac12,\frac7{10},\frac9{10}\right\}.
\tag{37}
$$

Thus their cap endpoint is naturally described by the joint regime \(j=M-1-n\), \(s=\sigma/K\). In particular, a relative estimate of (36) must retain the change of the complete fused source on this scale.

## Surviving obstruction

The old paired connector obeys the source-norm bound \(O(C^{-1}(1+\log C))\) from the dilation note. The [connector steepness estimate](finite-beta-binary-core-connector-steepness.md) controls that term for a sufficiently steep admissible representative. The new \(E_j\) has no \(C\) in its definition. Even at the last active midpoint, where its radial length is \(O(K^{-1})\), its derivative is the difference of the two full endpoint sources in (21). A small radial length alone gives no signed comparison with the Bethe bulk.

Artificial subdivisions of the same contacted box cancel their shared \(E_j\) faces. Different labels have different holes and different outer core faces; the binary lifts likewise do not identify those faces. Therefore the exact scalar cancellation in (26) leaves \(-\int_{\partial\mathcal Q}\mathfrak e\). The companion [fusion boundary-layer analysis](finite-beta-binary-fusion-boundary-layer.md) evaluates this surviving term using the complete source, the global label tail, and the five endpoint classes. That asymptotic analysis is separate from the exact cancellation and transport established here.
