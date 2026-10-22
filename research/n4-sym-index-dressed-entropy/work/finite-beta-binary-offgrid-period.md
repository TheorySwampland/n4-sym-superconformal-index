# Off-grid stability of the completed binary period

Date: 2026-10-22. The completed binary period is stable throughout the folded core boxes of width \(N^{-5}\), including the actual radial fusion boundary term. Combining the exact physical current identity with the evaluated five-class fusion endpoint coefficient gives a relative box error \(O(N^{-6}(\log N)^2)\) after centered symmetric integration. This is smaller than the endpoint asymptotic error \(O((\log N)^2/N)\).

The proof first controls the signed Bethe bulk on its own Gaussian scale. It then treats the full top and cap fusion sources, retaining their exact hole factors and explicit coincidence zeros. The relative estimate for their combined endpoint uses the nonzero signed coefficient proved in the companion boundary-layer calculation. The old contact connector is controlled using a legal rank-dependent steepness. No absolute cap envelope is compared directly with a smaller signed strip integral. These deductions await independent review.

## Actual off-grid residue group

Keep

$$
K=N-1,\qquad L=-\beta-\frac{\pi i}{5},\qquad p=e^L,
\qquad \delta=\frac{\beta}{N^2},\qquad
s_j=\frac{j+1/2}{K},\qquad q_j=s_j+d_j.
\tag{1}
$$

The folded perturbations satisfy \(\|\mathbf d\|_\infty\le\eta\), with \(\eta=O(N^{-5})\). Let \(\mathcal C(\mathbf d)=\mathcal W_K(p^{\mathbf q})\), and retain the exact core Bethe factors

$$
A_j^{\rm core}(\mathbf d)
=\prod_{\ell\ne j}R(p^{q_j-q_\ell}).
\tag{2}
$$

For the complete physical pair source and its multiplier, define

$$
H_{\mathbf d}(p^u)
=\prod_{j=0}^{K-1}W(p^{u-q_j})
\left[1+\frac{R(p^{u-q_j})}{A_j^{\rm core}(\mathbf d)}\right],
\qquad
A_{\mathbf d}(p^u)=\prod_jR(p^{u-q_j}).
\tag{3}
$$

The bracket belongs inside the product. Thus \(\mathcal C H_{\mathbf d}\) is the complete binary lift sum, with its off-grid core multipliers included.

The [off-grid kernel calculation](finite-beta-binary-offgrid-kernel.md) gives the exact primitive

$$
\mathcal G_{\mathbf d}(z)
=\frac{\mathcal C(\mathbf d)H_{\mathbf d}(z)}{A_{\mathbf d}(z)-1},
\qquad
\mathcal G_{\mathbf d}(pz)-\mathcal G_{\mathbf d}(z)
=\mathcal C(\mathbf d)H_{\mathbf d}(z).
\tag{4}
$$

At \(\mathbf d=0\), the \(3K\) roots modulo \(p\) are

$$
z_m^+=p^{m/K},\quad 0\le m<K,
\qquad
z_n^-=-p^{n/(2K)},\quad 0\le n<2K.
\tag{5}
$$

All these roots continue uniquely under the indicated perturbations. Their additive displacements are \(O(\eta)\), and the derivative of \(\log A_{\mathbf d}\) at every continued root has modulus comparable to \(K\). They exhaust the degree-\(3K\) denominator. Let

$$
r_m^+(\mathbf d)
=\operatorname*{Res}_{z=z_m^+(\mathbf d)}
\mathcal G_{\mathbf d}(z)\frac{dz}{z},
\qquad
r_n^-(\mathbf d)
=\operatorname*{Res}_{z=z_n^-(\mathbf d)}
\mathcal G_{\mathbf d}(z)\frac{dz}{z},
$$
$$
\mathcal T_+(\mathbf d)=\sum_{m=0}^{K-1}r_m^+(\mathbf d),
\qquad
\mathcal T_-(\mathbf d)=\sum_{n=0}^{2K-1}r_n^-(\mathbf d).
\tag{6}
$$

These are actual core-weighted residues, rather than separately estimated binary sheets. A change of a root representative by a power of \(p\) leaves its logarithmic residue unchanged, because the additive term on the right of (4) is regular at that root. The common shell prescription therefore gives every root orbit its required incidence without choosing a new physical contour.

## A bounded condition number for the positive signed sum

Write \(\mathfrak r_1\) for the exact-grid positive torsion residue in [the signed strip-residue calculation](finite-beta-binary-core-strip-bethe-residue.md). The \(\rho=p^{1/K}\) primitive is the sum of the \(K\) translates of (4), divided by the constant \(\mathcal C(0)\). Therefore

$$
\boxed{\mathcal T_+(0)=\mathcal C(0)\mathfrak r_1.}
\tag{7}
$$

That calculation proves

$$
\mathfrak r_1
=\frac{4L}{\pi i}\mathcal A_N^K
\sqrt{\frac{2\pi}{-K D_N}}\,[1+O(K^{-1})],
\qquad
\operatorname{Re}D_N\le-2\pi\epsilon<0,
\tag{8}
$$

where \(\epsilon=e^{-\pi\sqrt{15}/2}\), and \(\mathcal A_N,D_N\) retain the complete regulated source. The square root has the Gaussian branch fixed there. Both \(|D_N|\) and its inverse are uniformly bounded.

To use a pointwise perturbation estimate in the signed sum, one also needs its absolute orbit norm. This norm has the same scale as (8). Indeed, the exact-grid factorization from [the binary strip theorem](finite-beta-binary-core-strip-saddle.md) gives at \(u=m/K\)

$$
|H_0(p^{m/K})|
\le C|\mathcal A_N|^K
\exp\left[-K\left(\operatorname{Re}P_N(1/2)
-\operatorname{Re}P_N(m/K)\right)\right].
\tag{9}
$$

The strict real-part gap is

$$
\operatorname{Re}P_N(1/2)-\operatorname{Re}P_N(u)
\ge\frac{\epsilon}{2\pi}[1+\cos(2\pi u)]
\qquad (u\in\mathbb R).
\tag{10}
$$

On one unit interval, the discrete Gaussian bound consequently yields

$$
\sum_{m=0}^{K-1}|H_0(p^{m/K})|
\le C\sqrt K\,|\mathcal A_N|^K.
\tag{11}
$$

The common derivative of the Bethe denominator is \(2\pi iK[1+O(e^{-cK})]\) in additive coordinates. Thus

$$
\sum_m|r_m^+(0)|
\le C|\mathcal C(0)|\frac{|\mathcal A_N|^K}{\sqrt K}.
\tag{12}
$$

The nonzero signed asymptotic (8) supplies the matching lower scale. Combining (7), (8), and (12) proves

$$
\boxed{
\sum_m|r_m^+(0)|\le C_*|\mathcal T_+(0)|,
}
\tag{13}
$$

with a constant independent of \(K\). This is the needed condition number for the actual signed positive group. It comes from its evaluated discrete saddle, not from positivity of the individual residues.

## Relative stability and centered averaging

The off-grid kernel note proves, with the full factor \(\mathcal C\) included,

$$
\left|\log\frac{r_m^+(\mathbf d)}{r_m^+(0)}\right|
\le CK^2\eta\log(2K),
\tag{14}
$$

uniformly in \(m\). The estimate retains \(\log A_j^{\rm core}=O(K\eta)\). Its possible inverse distances are the actual positive-grid vector and binary distances, bounded below by \(c/K\); their first inverse sum is \(O(K\log K)\). No cap norm enters (14).

For \(K^2\eta\log(2K)\ll1\), summing (14) and then using (13) gives the genuinely relative statement

$$
\boxed{
\mathcal T_+(\mathbf d)
=\mathcal T_+(0)
\left[1+O(K^2\eta\log(2K))\right].
}
\tag{15}
$$

At width \(N^{-5}\), its error is \(O(N^{-3}\log N)\). In particular, the signed positive group remains nonzero throughout every sufficiently large core box.

The sharper centered-box estimate uses the second-order kernel bound

$$
\left|r_m^+(\mathbf d)-r_m^+(0)
-Dr_m^+(0)[\mathbf d]\right|
\le C|r_m^+(0)|K^4\eta^2[\log(2K)]^2.
\tag{16}
$$

Let \(\langle\cdot\rangle_{\mathcal Q}\) denote the normalized integral over the folded centered product box. Its core tangent measure is constant, and every coordinate interval is symmetric about its midpoint. Hence the linear term in (16) integrates to zero. Equations (13) and (16) prove

$$
\boxed{
\left\langle\mathcal T_+\right\rangle_{\mathcal Q}
=\mathcal T_+(0)
\left[1+O\left(K^4\eta^2[\log(2K)]^2\right)\right].
}
\tag{17}
$$

The box error is \(O(N^{-6}(\log N)^2)\) when \(\eta=O(N^{-5})\). The dimension of the box has already been included in the directional estimates leading to (16); no dimension-dependent Cauchy-volume bound is being introduced after averaging.

## The negative group remains negligible off the grid

The [negative-torsion calculation](finite-beta-negative-torsion-bound.md) gives a fixed complex tube around all negative-row pair arguments. On that tube, with the physical regulator retained,

$$
|W(-p^x)[1+e^{-a_j}R(-p^x)]|
\le |\widehat c_N|e^{2.1},
\qquad a_j=O(K\eta).
\tag{18}
$$

Here \(\log|\widehat c_N|\to-147\beta/16\), whereas the positive source scalar has \(\log|c_N|\to3\beta\). The quantitative gap in that note is strict by more than seven per particle before harmless polynomial factors. The continued negative roots and perturbed core coordinates stay in the same fixed tube, by their \(O(\eta)\) displacement. Their Bethe derivatives remain comparable to \(K\).

The core factor has relative logarithmic change \(O(K^2\eta\log K)\). Bounding the already summed binary bracket in (18), rather than its individual lift terms, therefore gives for some fixed \(c_->0\)

$$
\boxed{
\sum_{n=0}^{2K-1}|r_n^-(\mathbf d)|
\le C e^{-c_-K}|\mathcal T_+(0)|
}
\tag{19}
$$

uniformly over the full boxes. This is a norm bound on a strictly subdominant residue family. It does not replace the positive signed comparison (13).

Combining (15), (17), and (19) gives the pointwise and averaged total Bethe bulk:

$$
\mathcal T_+(\mathbf d)+\mathcal T_-(\mathbf d)
=\mathcal C(0)\mathfrak r_1
\left[1+O(K^2\eta\log K)+O(e^{-c_-K})\right],
\tag{20}
$$
$$
\boxed{
\left\langle\mathcal T_++\mathcal T_-\right\rangle_{\mathcal Q}
=\mathcal C(0)\mathfrak r_1
\left[1+O(K^4\eta^2(\log K)^2)+O(e^{-c_-K})\right].
}
\tag{21}
$$

## Exact physical scalar cancellation

The [physical scalar-cancellation identity](finite-beta-physical-scalar-source-cancellation.md) applies throughout the same boxes. Its one-period shell has only the scalar source poles corresponding to the actual left and right fusion sets. The residues at \(z=tw_j\) and \(z=w_j/t\) match the transported left fusion and the right fusion, respectively, with their full off-grid hole factors. Thus no approximate cancellation of exponentially large source terms is needed.

Let \(\mu\) be the increasing-angle folded-core measure, and let \(\mathfrak b\) and \(\mathfrak e\) be respectively the original contact connector and the radial left-fusion connector of that identity. With only the unchanged global fugacity and Weyl factor omitted,

$$
\boxed{
\mathcal I_{\rm phys}(\mathcal Q)
=-\int_{\mathcal Q}
\left(\mathcal T_++\mathcal T_-\right)\mu
+\int_{\partial\mathcal Q}(\mathfrak b-\mathfrak e).
}
\tag{22}
$$

For centered angle intervals of length \(\varepsilon_N=N^{-5}\), put

$$
V_{\mathcal Q}=\int_{\mathcal Q}\mu
=\left(\frac{\varepsilon_N T_J}{2\pi i}\right)^K,
\qquad T_J=-L/\gamma,\quad \gamma=\pi/5.
\tag{23}
$$

The actual bulk in (22) is therefore

$$
\boxed{
-\int_{\mathcal Q}
\left(\mathcal T_++\mathcal T_-\right)\mu
=-V_{\mathcal Q}\mathcal C(0)
\frac{4L}{\pi i}\mathcal A_N^K
\sqrt{\frac{2\pi}{-K D_N}}\,[1+O(K^{-1})].
}
\tag{24}
$$

The smaller centered-box and negative-family errors have been absorbed into the existing discrete-saddle error. Restoring the common original normalization does not affect the relative statement. The known core weight has quadratic rate \(3\beta/2\); the displayed one-outlier factor and polynomial box volumes change its logarithm by at most \(O(N\log N)\). This is a rate statement for the bulk term in the exact physical decomposition (22).

## Radial fusion and the actual endpoint source

For a left scalar label, the radial connector is

$$
E_j(x)=\frac{r_\delta}{2\pi i}
\int_{z_c(x)}^{z_t(x)}\Psi_j(z)\,d\log z,
\qquad
z_t=t e^{(b+i)x},\quad z_c=z_D(x+2\gamma),
\tag{25}
$$

and its actual derivative is

$$
E_j'(x)=\frac{r_\delta}{2\pi i}
\left[(b+i)\Psi_j(z_t)-(a+i)\Psi_j(z_c)\right].
\tag{26}
$$

Here \(a=-b/4\), \(b=\beta/\gamma\), and the exact fusion source \(\Psi_j\) retains every spectator lift. The boundary term \(-\int_{\partial\mathcal Q}\mathfrak e\) can equivalently be integrated over the box using (26). Its density is

$$
-r_\delta\sum_{j\in J_L}
\left[\Psi_j(z_t)-\frac{a+i}{b+i}\Psi_j(z_c)\right].
\tag{27}
$$

This term is independent of the contact steepness. At the midpoint, its top sum is \(\mathcal C(0)\mathfrak r_s\). The [scalar-residue asymptotic](finite-beta-binary-scalar-residue-asymptotic.md) proves that this scalar contribution is exponentially larger than \(\mathfrak r_1\). Thus the final comparison must use the top and cap combination in (27).

Put

$$
c=\frac{5\beta}{4},\qquad
q_*=\frac25-\frac{4\delta}{5\beta},\qquad
M=\left\lfloor\frac{2K}{5}+\frac12\right\rfloor,\qquad
J=M-1.
\tag{28}
$$

The active left labels are \(j=0,\ldots,J\), throughout the boxes. Their midpoint clearance from the threshold is at least \(c_0/K\). In terms of the actual folded coordinate,

$$
z_{t,j}=tp^{-1}w_j,\qquad
z_{c,j}=z_{t,j}e^{-r_j},\qquad
r_j=c(q_*-q_j)>0.
\tag{29}
$$

For \(j=J-\ell\) with \(\ell\le D\log K\), the radial distance is \(O((\log K)/K)\). The exact endpoint offset

$$
\xi_N=K(q_*-s_J)
=\frac{2K}{5}+\frac12-M-\frac{4K\delta}{5\beta}
\tag{30}
$$

tends, on each rank class, to one of
\(\{1/10,3/10,1/2,7/10,9/10\}\).

To control the actual fusion source, write

$$
x_{jk}=q_j-q_k,\qquad
v_{jk}^{\,t}=x_{jk},\qquad
v_{jk}^{\,c}=x_{jk}-r_j/L,\qquad
y=p^{v_{jk}}.
\tag{31}
$$

For either the top or cap source, the two physical fused particles have ratios \(tp^{-1}y\) and \(p^{-1}y\) to spectator \(k\). The exact transport identity gives

$$
\begin{aligned}
& W(tp^{-1}y)W(p^{-1}y)
\left[1+\frac{R(ty)R(y)}{A_k^S}\right]\\
&\hspace{12mm}
=\frac{W(ty)W(y)}{A_k^S}
\left[1+\frac{A_k^S}{R(ty)R(y)}\right].
\end{aligned}
\tag{32}
$$

The product of the hole multipliers is exactly one:
\(\prod_{k\ne j}A_k^S=1\). Therefore the full source has the useful rootless factorization

$$
\boxed{
\Psi_j(z_{t,j})\ \text{or}\ \Psi_j(z_{c,j})
=\mathcal W_S
\prod_{k\ne j}
2\sin(\pi v_{jk})\,E_\delta(v_{jk})
\left[1+\frac{A_k^S}
{R(tp^{v_{jk}})R(p^{v_{jk}})}\right],
}
\tag{33}
$$
$$
E_\delta(v)=
\frac{W(tp^v)W(p^v)}{2\sin(\pi v)}.
\tag{34}
$$

On a fixed complex neighborhood of \([-0.65,0.45]\), the function \(E_\delta\) is analytic and nonzero, uniformly along the regulator sequence. At \(v=0\), the vector double zero of \(W(p^v)\) and the scalar simple pole of \(W(tp^v)\) leave the single zero displayed in (33). Every other physical gamma divisor stays a fixed distance from this compact interval, also at the limiting regulator. Extracting that single zero leaves a uniformly controlled analytic unit. No division by a moving binary zero has been used.

The scalar-row estimate of the scalar-residue note gives \(|R(tp^v)^{-1}|\le1/50\) on the real row and bounded fixed derivatives in a common complex strip. On the endpoint neighborhoods in (31), it is consequently at most \(1/40\) for sufficiently large \(K\). Also,

$$
A_k^S=A_k^{\rm core}R(p^{x_{jk}}),\qquad
\frac{A_k^S}{R(p^{v_{jk}})}
=\exp[O(K\eta+r_j)].
\tag{35}
$$

The bracket in (33) therefore has modulus at least \(0.9\), uniformly over the endpoint window and the complete core boxes. This is an estimate for the actual off-grid hole factor.

## Endpoint first and second jet

Consider a direction \(q(t)=s+t\mathbf d\), with \(\|\mathbf d\|_\infty\le\eta\). For the top and cap variables in (31),

$$
\frac{d}{dt}v_{jk}^{\,t}=d_j-d_k,\qquad
\frac{d}{dt}v_{jk}^{\,c}=\kappa_{\rm geo}d_j-d_k,
\qquad
\kappa_{\rm geo}=1+\frac cL=\frac{a+i}{b+i},
\tag{36}
$$

and their second derivatives vanish. At the grid, the real direction \(x_{jk}\) and the radial direction \(-r_j/L\) are not parallel. Hence

$$
|v_{jk}^{\,c}(0)|
\ge c_1\left(\frac{|j-k|}{K}+r_j(0)\right),
\qquad
|v_{jk}^{\,t}(0)|=\frac{|j-k|}{K}.
\tag{37}
$$

Only \(v=0\) is near an integer in the endpoint interval. Perturbations of size \(N^{-5}\) preserve half these lower bounds. Thus

$$
\sum_{k\ne j}|\sin(\pi v_{jk})|^{-1}
\le CK\log(2K),\qquad
\sum_{k\ne j}|\sin(\pi v_{jk})|^{-2}\le CK^2.
\tag{38}
$$

The explicit sine product in (33) contributes at most \(CK\eta\log(2K)\) to its first directional logarithmic derivative and \(CK^2\eta^2\) to its second. The units \(E_\delta\) contribute \(O(K\eta)\) and \(O(K\eta^2)\). For the last bracket, the exact core logarithms obey \(a_k'=O(K\eta)\), \(a_k''=O(K\eta^2)\). Its uniform lower bound and (35) then give total contributions \(O(K^2\eta)\) and \(O(K^3\eta^2)\). Finally, the complete spectator core weight \(\mathcal W_S\) has logarithmic derivative bounds \(CK^2\eta\log(2K)\) and \(CK^3\eta^2\), by its actual folded-grid vector distances.

Consequently, for both full endpoint sources,

$$
\boxed{
\left|\partial_t\log\Psi_j\right|
\le CK^2\eta\log(2K),\qquad
\left|\partial_t^2\log\Psi_j\right|
\le CK^3\eta^2.
}
\tag{39}
$$

The estimates hold along the entire segment \(0\le t\le1\) and uniformly for \(\ell\le D\log K\). Returning from logarithmic to ordinary derivatives gives

$$
\Psi_j(\mathbf d)
=\Psi_j(0)\left[1+O(K^2\eta\log(2K))\right],
\tag{40}
$$
$$
\boxed{
|\Psi_j(\mathbf d)-\Psi_j(0)-D\Psi_j(0)[\mathbf d]|
\le C|\Psi_j(0)|K^4\eta^2[\log(2K)]^2.
}
\tag{41}
$$

The factors \(r_\delta\) and \(\kappa_{\rm geo}\) are independent of the core perturbation. The centered core measure annihilates the linear term in (41).

## Uniform tail after core perturbation

The [fusion boundary-layer calculation](finite-beta-binary-fusion-boundary-layer.md) proves a full-source grid envelope of the form

$$
\frac{|\Psi_{J-\ell}(z_{c,J-\ell})|}
{|\Psi_J(z_{t,J})|}
\le K^{A_0}e^{-\ell/3},
\tag{42}
$$

with fixed \(A_0\). Its top counterpart follows from the scalar-residue ratio bound. To use (42) on the boxes, it is necessary to control the actual perturbed factors, not only the location of their cap arguments.

Throughout the full left cap, each remaining spectator has angular clearance at least \(c\min(|j-k|,K-|j-k|)/K\) from a physical divisor. The contacted label is absent, and radial motion does not change that separation. These clearances persist under complex perturbations of size \(N^{-5}\). On the fixed radial range, only finitely many gamma divisor translates can be relevant, and their orders are bounded. The logarithmic derivatives of the physical factors are therefore controlled by the same inverse-distance sums used above.

The boundary-layer analysis also gives throughout this cap

$$
|R(tp^v)^{-1}|<0.0063,\qquad
|R(p^v)|\ge e^{-0.11},\qquad
|A_k^S|\le e^{0.04}
\tag{43}
$$

at the grid, with strict margins. Thus the fused lift ratio \(Y=R(tp^v)R(p^v)/A_k^S\) has modulus greater than \(100\). The exact hole variation is \(O(K\eta)\), so these strict inequalities persist on the boxes, and \(Y/(1+Y)\) remains bounded. The binary bracket creates no new small denominator.

Summing the actual logarithmic derivatives gives \(O(K^2\eta\log(2K))\) from \(\mathcal W_S\), \(O(K\eta\log(2K))\) from the two inserted particles, and \(O(K^2\eta)\) from the hole factors. Consequently,

$$
\left|\log\frac{\Psi_j(\mathbf d)}{\Psi_j(0)}\right|
\le CK^2\eta\log(2K),
\qquad j\in J_L,
\tag{44}
$$

uniformly on the entire cap and on the actual complex core polydiscs. The same bound holds for the top sources. At \(\eta=O(N^{-5})\), this changes the global grid envelope (42) by only a factor \(1+O(N^{-3}\log N)\).

Choose the fixed constant \(D\) large enough that \(D/3>A_0+13\). The total contribution of labels with \(\ell>D\log K\), on every perturbed box and in its centered average, is then \(O(K^{-12})\) times the endpoint scale. This tail estimate retains all source factors and the off-grid holes. It does not introduce an absolute cap scale larger than that of the evaluated endpoint.

## Transfer to the complete signed period

Define the effective physical density after the radial fusion faces are written as a core integral:

$$
\mathcal F(\mathbf d)
=-\mathcal T_+(\mathbf d)-\mathcal T_-(\mathbf d)
-r_\delta\sum_{j\in J_L}
\left[\Psi_j(z_{t,j})-\kappa_{\rm geo}\Psi_j(z_{c,j})\right].
\tag{45}
$$

The exact physical identity is now

$$
\mathcal I_{\rm phys}(\mathcal Q;C)
=\int_{\mathcal Q}\mathcal F(\mathbf d)\,\mu
+\int_{\partial\mathcal Q}\mathfrak b_C.
\tag{46}
$$

The fusion boundary-layer calculation evaluates the grid combination in (45):

$$
\boxed{
\mathcal F(0)
=-\mathcal C(0)C_\xi\mathfrak r_s
\left[1+O\left(\frac{(\log K)^2}{K}\right)\right].
}
\tag{47}
$$

Here \(\xi\) is the limiting class in (30), and \(C_\xi\) is the complete signed top-minus-cap coefficient defined there. The [five-class gap certificate](finite-beta-activation-class-gap.md) proves \(|C_\xi|>0.3\) for all five actual classes, retaining the full-source branches and phases. The two endpoint ratios have modulus below \(0.46\). Together with the top scalar-residue estimate, this gives

$$
\sum_{\ell\le D\log K}
|r_\delta|
\left(
|\Psi_{J-\ell}(z_{t,J-\ell})|
+|\kappa_{\rm geo}\Psi_{J-\ell}(z_{c,J-\ell})|
\right)
\le C|\mathcal C(0)\mathfrak r_s|.
\tag{48}
$$

The lower bound for \(C_\xi\) makes (48) a bounded condition number for the actual combined signed endpoint. This is the second place, after (13), where evaluated noncancellation is needed. It is supplied by the actual five-class coefficient, not by an assertion that analytic perturbations preserve an unknown nonzero period.

The scalar-residue result also gives exponential dominance over the Bethe scale in (8). Thus (20)–(21), (40)–(44), and (48) imply

$$
\mathcal F(\mathbf d)
=\mathcal F(0)
\left[1+O(K^2\eta\log(2K))+O(K^{-12})\right],
\tag{49}
$$
$$
\boxed{
\left\langle\mathcal F\right\rangle_{\mathcal Q}
=\mathcal F(0)
\left[1+O(K^4\eta^2[\log(2K)]^2)+O(K^{-12})\right].
}
\tag{50}
$$

In (50), the endpoint and Bethe linear variations cancel under the centered measure; the full label tail was bounded uniformly before averaging. All core weights and actual hole multipliers are already part of these estimates.

Finally choose the legal contact steepness

$$
C_N=\exp[K(\log K)^2].
\tag{51}
$$

The [connector steepness estimate](finite-beta-binary-core-connector-steepness.md) controls the remaining original connector relative to the same physical endpoint scale:

$$
\frac{\left|\int_{\partial\mathcal Q}\mathfrak b_{C_N}\right|}
{|V_{\mathcal Q}\mathcal C(0)\mathfrak r_s|}
\le\exp[-K(\log K)^2+O(K\log K)].
\tag{52}
$$

The contact construction permits every \(C\ge C_0N^4\); (51) satisfies this condition and changes neither the exact current identity nor the folded boxes. This step does not assert a corresponding estimate at a fixed polynomial steepness.

Equations (23), (46)–(52) prove the complete core-box transfer

$$
\boxed{
\mathcal I_{\rm phys}(\mathcal Q;C_N)
=-V_{\mathcal Q}\mathcal C(0)C_\xi\mathfrak r_s
\left[
1+O\left(\frac{(\log K)^2}{K}\right)
+O(N^{-6}(\log N)^2)
\right].
}
\tag{53}
$$

The smaller algebraic tail and original-connector errors have been absorbed. The unchanged global normalization can be restored on both sides. Formula (53) includes the radial fusion boundary term and every binary core lift. It proves stability of this specified complete-angle physical subcurrent; it makes no claim about cancellation with the remaining core configurations in the full index.
