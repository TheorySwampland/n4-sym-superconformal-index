# Sparse root closure at the first nome wall

Date: 2026-10-20. At \(t_0^2=p^{-1}\), the simultaneous two-orientation half-phase light factor folds exactly to a finite theta quotient. Its pole-cleared one-body cost is \(Ch/\beta\), with \(O(h)\) boundary rows. Only the \(u,w\) flavors need hyperbolic light extraction. Their exact heavy-branch scalar remains coercive on the physical sparse cover.

This closes the sparse interface left in [diffuse root bound](double-scalar-nome-diffuse-root-bound.md), in its fixed first-wall radial patch. Together with the compact and diffuse bounds, it gives

$$
\boxed{
\frac{|A_{-2}^{\mathrm{full}}|+
      |A_{-1}^{\mathrm{full}}|}
     {|\mathfrak M_N|}
\le C_\beta N^C e^{C_\beta N}
}
\tag{1}
$$

for the complete deficit-two first-\(p\) principal part on the full original-root torus. The logarithmic scalar polar coefficient is still
\(-\tfrac12(A_{-1}^{\mathrm{full}}+A_{-2}^{\mathrm{full}})\).
The physical source, original Fourier marks, trace fibers, and endpoint currents are retained.

The constants remain specific to this fixed nome layer and its radial gaps. This is not a uniform estimate in nome depth or through a further nome intersection.

## Physical setting and input

Use the parameter patch and the finite global radial nonresonance condition of the diffuse-root note:

$$
t_0=-p^{-1/2},\qquad
\Delta_t=\frac{1-\sigma}{2},\qquad
\Delta_u=a+\epsilon\sigma,\qquad
\Delta_w=\frac12-a+
\left(\frac32-\epsilon\right)\sigma+\tau,
\tag{2}
$$

where \(a\) is in a compact subinterval of \((0.15,0.22)\), \(\epsilon>0\) is small and fixed, and \(|q|<|p|\) with a fixed scaled gap. The periods have the same fixed nonreal ratio and angular sector as the first-layer compact theorem.

The complete principal-part identity is [deficit-two principal part](double-scalar-deficit-two-nome-principal-part.md). Its exact current exposes at most four original roots before the remaining ordinary physical core. The additional exposed factors are a fixed finite list of full gamma, theta, and canceled logarithmic-derivative factors. The global radial condition makes them holomorphic on the actual unit-root contours and a fixed small external tube. Their finite polynomial-clearing degree and fixed-temperature bounds are independent of \(N\).

Apply the exact sparse cover to the remaining \(R=N-q_0\) ordinary roots, with \(q_0\) bounded. For a sparse cell there are \(h\le\kappa R\) ordinary far roots, \(n=R-h\) retained roots, and a real conditional core mean \(c\). Use the physical lifts and notation

$$
d_e^{\mathrm{ext}}=t_e-c,\qquad
r_e=|d_e^{\mathrm{ext}}|\le5/9,\qquad
Q=\sum_e r_e^2,\qquad U=\sum_e d_e^{\mathrm{ext}},
\tag{3}
$$

with the entire conditional core cube section retained. Its centered core offsets satisfy \(\sum_j\xi_j=0\). The cover gives \(r_e\ge L/2\) and core width \(O(L)\), with the fixed geometric ratios of the existing sparse construction.

The preexisting fixed exceptional roots are not counted in \(h\). Their literal interactions with the retained core are kept as a fixed additional one-body insertion. Their interactions with the \(h\) ordinary far roots cost at most \(e^{C_\beta h}\), hence at most \(e^{C_\beta N}\). This bookkeeping avoids assigning an extensive light-flavor count to the fixed deficit-two current.

## Exact folding of the half-phase pair

For any multiplicative ratio \(z\), set \(x=t_0z\). Since \(t_0/z=p^{-1}/x\), the vector and gamma shift identities give

$$
\boxed{
\Gamma(t_0z)\Gamma(t_0/z)
=
\Gamma(x)\Gamma(p^{-1}/x)
=
-\frac{x}
{\theta(x;p)\theta(x;q)\theta(p^{-1}/x;q)}.
}
\tag{4}
$$

Indeed
\(\Gamma(p^{-1}/x)=\Gamma(1/x)/\theta(p^{-1}/x;q)\) and
\(\Gamma(x)\Gamma(1/x)=-x/[\theta(x;p)\theta(x;q)]\).
Equation (4) includes both orientations and their coincident poles. It is an identity of the full physical factors, not an estimate of either factor separately.

Let

$$
\mathscr C(z)=-\pi iQ_{\!N}(z-1;\tau,\sigma),
\qquad P=\sigma\tau,\quad S=\sigma+\tau,
\tag{5}
$$

with the exact modular polynomial convention of [physical sparse light interface](squashed-light-interface.md). Define the folded remainder

$$
\mathcal T_t(v)=
\Gamma_e(\Delta_t+v)\Gamma_e(\Delta_t-v)
\exp[-\mathscr C(\Delta_t+v)-\mathscr C(\Delta_t-v)].
\tag{6}
$$

Thus the usual balanced baseline polynomial is kept unchanged. The half-phase branch behavior is entirely in the exact weight \(\mathcal T_t\).

The polynomial subtracted in (6) is only of order \(\beta^{-1}\) on the relevant bounded physical difference range:

$$
\begin{aligned}
\mathscr C(\Delta_t+v)+\mathscr C(\Delta_t-v)
&=2\mathscr C(\Delta_t)+\mathscr C''(\Delta_t)v^2,\\
\mathscr C''(\Delta_t)
&=\frac{\pi i(2\sigma+\tau)}{\sigma\tau},
\qquad
\mathscr C(\Delta_t)=O(\beta^{-1}).
\end{aligned}
\tag{7}
$$

The last assertion follows directly from the modular polynomial: its possible \(\beta^{-2}\) constant is proportional to \(B_3(1/2)=0\). Thus (7) is uniform for
\(|\operatorname{Re}v|\le5/9+O(L)\) and
\(|\operatorname{Im}v|\le C\beta\).

On the actual root line, all three theta denominators in (4) have the same logarithmic radial scale \(\beta_p/2\), measured against their respective positive periods. It stays a fixed fraction of a period away from every radial zero. The theta product bounds therefore imply

$$
|\mathcal T_t(v)|\le e^{C/\beta}
\tag{8}
$$

on the actual segment and sufficiently narrow endpoint rectangles, uniformly in the far-root angle.

## Fixed clearing for a growing number of folded pairs

The enlarged saddle box can meet poles of (4), so (8) alone is not an analytic-numerator hypothesis. Clear those poles first.

For \(v=d_e^{\mathrm{ext}}-\xi\), \(\xi=-isx\), use the existing moment alphabet \(Z=e^{2\pi bx}\). Each theta divisor in the fixed enlarged box has an additive equation

$$
\Delta_t+d_e^{\mathrm{ext}}+isx=k\alpha+m
\quad\text{or its reflected version},
\qquad \alpha\in\{\sigma,\tau\}.
\tag{9}
$$

Only a fixed number of integers \(m\) can enter the bounded physical real range. The positive period normals bound the relevant \(k\) in the enlarged box by a fixed constant. A \(\tau\)-lattice is cleared by one Laurent factor in \(Z\). The finitely many relevant \(\sigma\)-lattice points can each be cleared by such a factor as well; its surplus \(\tau\)-translates cause no difficulty. Include multiplicities when two divisors coincide.

The resulting one-sided Laurent polynomials have degree at most \(C_t\) per far root and coefficient norm at most \(e^{C/\beta}\). After multiplying (6) by them, the theta product formula with its canceled finite zero factors gives the same \(e^{C/\beta}\) bound on the entire enlarged box. This is also obtained by the Jacobi modular product after removing its finite sine zero factors. No cleared factor is inverted.

For the product over all \(h\) far roots, therefore,

$$
d_t\le C_t h,\qquad
B_t\le Ch/\beta.
\tag{10}
$$

The raw weight stays pole-free on the physical endpoint rectangles, by the half-period radial gap. These are exactly the inputs used by the triangular moment proof. The finite-clearing extension in [first-layer signed bound](double-scalar-deficit-two-nome-signed-bound.md) consequently applies with \(O(h)\) extra boundary directions and deterministic cost \(CNh/\beta+CNh\).

This is the step that eliminates the apparent need to treat the two negative-normal \(t\) light factors independently. They would lie in the either-sign mass theorem, but their exact fold gives a more direct scalar allowance.

## The remaining light list

Only the \(u,w\) negative arguments require the standard heavy/light split. Their leading phases are

$$
d_u=a,\qquad d_w=b_0:=1/2-a.
\tag{11}
$$

Fix \(\Gamma=C_*L\), with the usual large fixed geometric ratio \(C_*\), and let

$$
\mathscr L=
\{(e,i):i\in\{u,w\},\ |r_e-d_i|\le\Gamma\},
\qquad
\mathscr H=
\{(e,i):i\in\{u,w\},\ r_e-d_i>\Gamma\}.
\tag{12}
$$

Then \(f=|\mathscr L|\le2h\), \(v=|\mathscr H|\le2h\).
All unretained positive arguments remain a fixed distance below the upper integer wall because \(r_e\le5/9\) and \(d_i<0.35\). The negative heavy arguments have the prescribed margin from their lower wall.

The light masses have

$$
|a_e^{\mathrm{light}}|\le C(1+\Gamma/\beta).
\tag{13}
$$

Their normal components are positive and range over a fixed compact set: the \(u\) normal is proportional to \(\epsilon\,\operatorname{Im}\sigma\), and the \(w\) normal to
\((3/2-\epsilon)\operatorname{Im}\sigma+\operatorname{Im}\tau\).
They therefore satisfy the pole-only condition of [fixed-gap core](double-scalar-fixed-gap-core.md), including when a zero layer lies in that range.

Keep the original light convention \(\Psi_b\), including its contact polynomial. The remaining ordinary vector numerator and all heavy/light modular remainders are the literal factors of the physical sparse interface. Their bound is

$$
B_V\le Ch/\beta+Ch\epsilon_{\beta,L},
\qquad
\epsilon_{\beta,L}\le C\beta^{-P_0}e^{-cL/\beta}.
\tag{14}
$$

The folded \(t\) factor adds (10), and the fixed deficit-two insertion adds \(B_\beta\) and a fixed clearing degree. Thus the full clearing degree is

$$
d\le C(h+f)+C_0=O(h+1).
\tag{15}
$$

At fixed source fields, its extra field coefficient is \(C(h+f+1)(F+G)\), not \(CN(F+G)\). The original core quadratic coefficients and every diagonal scalar are unchanged. The same Gaussian source expectation costs
\(C[1+(h+1)^2\epsilon_{\beta,L}]\).
The folded attached factors are already exact physical theta weights; no separate far-slot field evaluation is introduced.

## Exact affine scalar and coercivity

Because (6) retained the unshifted \(t\) baseline, the balanced pair identity of the physical sparse interface still holds exactly. Only the \(u,w\) heavy labels in (12) change its branch. Therefore

$$
\boxed{
M=R-v,\qquad
E_{\mathrm{mix}}
=\frac{\pi i}{P}(RQ-U^2)
+n\sum_{(e,i)\in\mathscr H}j_i(r_e),
}
\tag{16}
$$

where

$$
j_i(r)=
-\frac{\pi i}{P}
\left[
\left(r+\frac S2-\Delta_i\right)^2
-\frac{\sigma^2+\tau^2}{12}
\right].
\tag{17}
$$

The retained Gaussian is \(e^{-\pi iM\sum_jx_j^2}\).
The linear terms vanish on the centered physical core section. On an uncentered section, use the original affine formula (27) of the physical sparse interface, with its same \(U-isT\) and linear trace term. No Fourier contour is moved.

For \(0\le r\le5/9\), put

$$
H_a(r)=r^2-(r-a)_+^2-(r-b_0)_+^2.
\tag{18}
$$

This is positive with a uniform quadratic margin:

$$
\boxed{H_a(r)\ge c_*r^2,\qquad c_*>0.3}
\tag{19}
$$

on the compact \(a\)-range in (2). To see this, it equals \(r^2\) below \(a\), \(2ar-a^2\) between \(a\) and \(b_0\), and
\(-r^2+r-a^2-b_0^2\) above \(b_0\).
Its ratio to \(r^2\) decreases. At \(r=5/9\) it is

$$
\frac45-\frac{81}{25}(a^2+b_0^2)
>\frac45-\frac{81}{25}(0.15^2+0.35^2)
=0.3302.
\tag{20}
$$

Using \(U^2\le hQ\), \(n\le R\), and the fact that the actual heavy list is a subset of the positive-part list gives

$$
RQ-U^2-n\sum_{\mathscr H}(r_e-d_i)^2
\ge(c_*-h/R)RQ.
\tag{21}
$$

The exact complex potentials differ from their leading real phases by \(O(\beta)\). Hence (16)–(21), with the fixed angular sector, imply

$$
\operatorname{Re}E_{\mathrm{mix}}
\le
-\frac{cRQ}{\beta^2}+\frac{CRh}{\beta}
\tag{22}
$$

after taking the fixed sparse fraction small.

The ordinary external–external factors, including their extracted baselines, cost at most \(Ch^2/\beta^2\). The fixed exceptional alphabet changes the scalar and reference by at most \(C_\beta N\). In particular its contribution to an affine square differs from the ordinary one by \(O(h+1)/\beta^2\), which lies in that allowance; its original Fourier marks are still present.

## Signed conditional estimate and sum

Apply the compact moment theorem with the exact level \(M=R-v\), the \(u,w\) light weight, and the folded finite-cleared multiplier. It accepts either sign of \(M-n=h-v\). Equations (10), (13)–(15), and (22) give the actual sparse conditional bound

$$
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal S_h}{\mathfrak M_N}\right|
\le{}&
-\frac{cNQ}{\beta^2}
+\frac{CNf\Gamma^2}{\beta^2}
+\frac{CNh}{\beta}
+\frac{Ch^2}{\beta^2}\\
&+Ch\log(N/\beta)
+C_\beta N.
\end{aligned}
}
\tag{23}
$$

The inherited factorial, coarea, and cover coefficients are included as in the physical sparse interface. The displayed logarithmic term is a harmless upper allowance for their polynomial rank factors; it does not replace the original \(1/h!\) by a new normalization.

A far root carrying a \(u\) or \(w\) light factor has \(r_e\ge a_-/2\) after \(\Gamma\) is small. Write \(h_{\mathrm{light}}\) for their number. Then

$$
Q\ge c_0 h_{\mathrm{light}}
+c_1L^2(h-h_{\mathrm{light}}),
\qquad f\le2h_{\mathrm{light}}.
\tag{24}
$$

First choose \(L\) small, with \(C_*\) fixed, so the light term in (23) consumes only a fixed fraction of the first budget in (24). Next choose \(\kappa\ll L^2\), and then \(\beta\ll L^2\), also satisfying the diffuse-region hierarchy. For sufficiently large \(N\), the \(h^2\), \(Nh/\beta\), and logarithmic terms are absorbed. Therefore

$$
\left|\frac{\mathcal S_h}{\mathfrak M_N}\right|
\le
N^C e^{C_\beta N}
\frac{(C/\beta)^h}{h!}
\exp\!\left[-\frac{cNL^2h}{\beta^2}\right],
\tag{25}
$$

up to the already inherited fixed-degree trace factors. The exact sparse-cover sum is bounded by the convergent exponential series in
\((C/\beta)e^{-cNL^2/\beta^2}\), so it preserves the \(N^C e^{C_\beta N}\) allowance.

Both endpoint curtains and the high-Fourier part are retained by the same finite-matrix proof. The narrow raw contour shift is available because the folded theta factor and the \(u,w\) light factors have fixed physical pole gaps. The cleared large matrix uses the fixed enlarged saddle domain. These are the two different domains required by that proof.

## Return to the completed principal part

For the fixed deficit-two weights, the required finite-clearing conditions hold uniformly while their original-root anchors vary over the full torus. Their global radial gaps are fixed; only a bounded number of integer images and nome layers can meet the fixed saddle box. Their bound \(B_\beta\) need not be uniform as temperature tends to zero, since it contributes only \(C_\beta N\).

Perform the actual HH Cauchy label exchange before applying this root cover. Expose the exchanged ordinary root, and cover only the roots that remain. The cover predicates then depend on those retained roots. The fixed-sum interpolation of the two exposed coordinates changes no predicate and leaves the original trace target fixed. Its Cauchy derivative can be taken after the signed conditional source estimate on the fixed external tube. Delta contacts retain multiplicity two in the original Fourier marks.

The physical first jet exposes at most two further roots, as in the compact proof, and produces \(O(N^2)\) terms. The HV and H3 principal-part terms are regular at this normal order. All three shape classes therefore satisfy the full weighted-root bound obtained by combining (25), the compact cells, and the diffuse estimate.

Their original combination is

$$
A_{-2}^{\mathrm{full}}=\frac{J_0^{\mathrm{full}}}{2!(N-4)!},
\qquad
A_{-1}^{\mathrm{full}}
=\frac{J_1^{\mathrm{full}}}{2!(N-4)!}
+\frac{L_{H,V}^{\mathrm{full}}}{(N-4)!}
+\frac{L_3^{\mathrm{full}}}{(N-3)!}.
\tag{26}
$$

Keeping these coefficients and \(dt/t=-dh/[2(1-h)]\) proves (1) for the complete physical current. No contact cancellation between the three shape classes is assumed.

This closes the original-root domain at the fixed first nome wall under the stated global radial gaps. A subsequent nome layer changes the folded product, its clearing degree, and possibly the normal-current order. Uniformity in those changes remains outside this result.
