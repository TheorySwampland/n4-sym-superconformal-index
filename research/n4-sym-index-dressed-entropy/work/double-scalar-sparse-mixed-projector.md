# Mixed mean projector and contact budget

Date: 2026-10-20. A genuine mixed-orientation component of the completed closed-mean current has growing-deficit suppression for arbitrary contact configurations through $D\log(N/\beta)\le cN/\beta^2$, subject also to $D\le\kappa N$. If its tangential mixed-contact graph has only $O(D)$ edges, the estimate extends through the full $D\le\kappa N$ range. The component may approach all three first-layer mixed walls at the exterior regulator scale. Its proof keeps the original closed mean-sector cycle, the two raw Cauchy determinants, the physical source, and the original real trace; no captured square is collapsed into an independently estimated coefficient. Each contact edge costs at most three regulator powers. Dense contacts at fixed positive deficit fraction remain unresolved. The new deduction awaits independent review.

The completed current is [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md). The coherent projector is [double-scalar-coherent-mean-projector.md](double-scalar-coherent-mean-projector.md), and the paired-orientation physical core and source input is [double-scalar-mixed-core-source.md](double-scalar-mixed-core-source.md). The exact node identity and full mixed light multiplier are [double-scalar-mixed-node.md](double-scalar-mixed-node.md) and [double-scalar-mixed-external-wall.md](double-scalar-mixed-external-wall.md).

## Radial guard and mixed sector

Let $r=N-D$, retain the original compact offsets $\xi\in[-L_0,L_0]^r$ with $\sum_i\xi_i=0$, and write $\nu_i=e^{2\pi i\xi_i}$. Let

$$
\delta_t=\log|t|>0,\qquad \delta_u=\log|u|>0,\qquad
\delta_{\min}=\min(\delta_t,\delta_u),\qquad \delta_\Sigma=\delta_t+\delta_u.
\tag{1}
$$

Assume $\delta_t,\delta_u\asymp N^{-2}$ with fixed comparison constants. Choose the annular current's radii as

$$
b=e^{-\delta_{\min}/2},\qquad
g=4\delta_\Sigma,\qquad
R_j=e^{g(j+1)}\quad(0\le j\le D),\qquad
R=e^{h_0\beta},
\tag{2}
$$

where $h_0>0$ is fixed and sufficiently small. For $D\le\kappa N$ and large $N$, these are admissible original annular radii, $Rb>\max(|t|,|u|)$, and the whole construction fits within a fixed spare part of the physical source annulus. The stronger spacing in (2) is permitted by the exact annular-current identity.

Every auxiliary circle in the terminal current $R\mathcal P_D$ has radius $Rb$ or $RR_j$. For two auxiliary slots, their logarithmic radial difference is either zero or has absolute value at least $4\delta_\Sigma$. Therefore

$$
\begin{aligned}
\left|\log|x_a/x_b|-\delta_\Sigma\right|&\ge\delta_\Sigma,\\
\left|\log|x_a/x_b|+\delta_t\right|&\ge\delta_{\min},\\
\left|\log|x_a/x_b|+\delta_u\right|&\ge\delta_{\min}.
\end{aligned}
\tag{3}
$$

These are quantitative guards from the product wall $tu$ and the outgoing walls $t^{-1},u^{-1}$, including equal-radius slots. They do not give temperature-scale clearance, but their cost will be charged only to a controlled number of tangential contacts.

Fix a real phase center $\gamma$ and a reference scalar phase $d_*\simeq1/3$. Let $p,q\ge1$ with $p+q=D$. Restrict the auxiliary phases to two short arcs:

$$
\alpha_a=\frac{\arg x_a}{2\pi}\in\gamma+d_*+[-L_X,L_X]
\quad(a\in E_+),
$$
$$
\alpha_b\in\gamma-d_*+[-L_X,L_X]
\quad(b\in E_-),\qquad |E_+|=p,\quad |E_-|=q.
\tag{4}
$$

Choose fixed margins

$$
L_X+L_0+\max_{s=t,u}|\arg s/(2\pi)-d_*|<W,
\qquad W+L_X<L_1\ll1/3.
\tag{5}
$$

The mean cycle is the positive closed boundary

$$
\Gamma_\gamma=\partial\{1<|z|<R:\ |\arg z/(2\pi)-\gamma|<W\}.
\tag{6}
$$

It encloses exactly the forward mean nodes $z=x_a/(s\nu_i)$ associated with inner-circle auxiliaries in $E_+$. The forward nodes associated with $E_-$ have angles outside this sector. Some inverse nodes associated with $E_-$ have angles inside the sector, but all have radius $|s||x_b|>R$ and are excluded. Outer-auxiliary forward nodes likewise lie above $R$. Thus (6) is an exact component of the grouped annular mean-residue operator, including mean-node collisions inside its boundary. It is not a sum of independently prescribed simple residues.

The original relative-root section is held fixed, and the sector is independent of those relative roots. No root endpoint face is introduced. This construction does not identify the entire two-arc auxiliary configuration with this one mean sector: its other forward mean nodes belong to other sectors, which retain their own contributions.

## Tangential contact count

For $a\in E_+$ and $b\in E_-$, put $w_{ab}=x_a/x_b$. Fix a sufficiently small constant $a_0>0$. Call $(a,b)$ a contact edge if

$$
\min\left\{
\operatorname{dist}_{2\pi}(\arg w_{ab}-\arg(tu)),\
\operatorname{dist}_{2\pi}(\arg w_{ab}+\arg t),\
\operatorname{dist}_{2\pi}(\arg w_{ab}+\arg u)
\right\}<a_0\beta.
\tag{7}
$$

Here $\operatorname{dist}_{2\pi}$ is angular distance to $2\pi\mathbb Z$. Let $E(X)$ be the number of such pairs. A pair close to more than one wall is still one edge. The definition is invariant under the common mean rescaling and depends only on the auxiliary parameters.

Let $\chi(X)$ be any measurable multiplier of modulus at most one, supported on (4) and

$$
E(X)\le E_*.
\tag{8}
$$

It may be symmetrized over all assignments of the two arcs. That sum costs at most $2^D$, absorbed below. The phase and contact restrictions are inserted only after the complete mean-current identity has been formed; they are not separately asserted to obey the terminal unanchored cancellation.

Define the actual sector contribution

$$
\mathcal I_{D,p,q,\gamma}[\chi]
=\frac{\sqrt r\,c^N}{r!D!\,\mathcal A_{\rm ab}}
\int_{T_0^{(r)}}\mathscr Q_r(\nu)
\int_{R\mathcal P_D}\chi(X)
\oint_{\Gamma_\gamma}\mathscr L_D(z,X;\nu)\,d\mu(z)\,d\mu(X)\,dH_{r-1}(\xi).
\tag{9}
$$

The notation and exact abelian divisor are those of the closed-mean note. In particular, $\mathscr L_D$ contains the full auxiliary pair kernel, every root–auxiliary interaction, and $F=e^{R_N}B_N$ on the complete physical alphabet. The source can have $B_N=1$ or the established central collective filter $C_K(Q_N)$.

## Paired orientation and signed core

For fixed $(z,X)$ on (9), rescale by the common mean and put $A_a=x_a/z$. Its positive and negative representatives remain within $L_1$ of $+1/3$ and $-1/3$, respectively. Every auxiliary radial logarithm satisfies $|\log|A_a||\le2h_0\beta$ for large $N$. The physical light normals, before the period shifts, are

$$
\frac{\rho_a-\delta_v}{2\pi|s_{\rm phys}|}
\quad\hbox{for a positive slot},
\qquad
-\frac{\rho_a+\delta_v}{2\pi|s_{\rm phys}|}
\quad\hbox{for a negative slot},
\tag{10}
$$

where $\rho_a=\log|A_a|$. With $h_0$ small, the paired $ib$ and $i/b$ shifts of the mixed-node identity place the shifted light weights in the same fixed pole-normal strips as the coherent proof. Nonzero nome layers retain fixed margins. The retained third family uses the same pole-only extension. All dependence on the complete source is kept before exposing any core rows.

Apply the two rectangular Cauchy–Vandermonde identities to the combined positive and negative node lists. For overlap $\ell$, set

$$
d=D-\ell,\qquad k=2D-\ell,\qquad m=r-k=N-3D+\ell.
\tag{11}
$$

The exact term retains two raw $D\times D$ Cauchy determinants, a signed rank-$m$ core, and the same polynomial insertion of degree $d$ in each modular alphabet as in the coherent proof. Its Weyl coefficient is $(-1)^d/(D!\,\ell!\,d!^2\,m!)$, before multiplying the selected $P_D$ coefficient. In particular, no factorial in the retained rank is estimated by absolute values.

For completeness, the orientation-dependent half-monomial is harmless for a precise algebraic reason. Write $Q_b=b+b^{-1}$, let $T'=-\sum_{\rm raw}x_i$ be the retained trace, and let $q$ denote the negative-slot count. The polynomial determinant conversion supplies

$$
\exp\{\pi(\ell-2q)Q_bT'\}.
\tag{12}
$$

Combining it with the original elementary monomials on the raw rows gives exactly the same residual factor as in the one-orientation proof,

$$
\exp\{-\pi(m-1)Q_b\sum_{\rm raw}x_i\}.
\tag{13}
$$

The extra factor $(\prod_{b\in E_-}B_b^-C_b^-)^r$ stays outside the signed core and has logarithmic allowance $O(ND/\beta)$ on this domain. There is no additional FI shift and no field coefficient proportional to the full core rank.

The real trace and coarea remain exactly

$$
\sum_{i\in K}\xi_i=-\sum_{\rm raw}\xi_i,
\qquad
\frac r{\sqrt m}\,d^k\xi_{\rm raw}\,dH_{m-1}(\xi_K),
\qquad \xi_i\in[-L_0,L_0].
\tag{14}
$$

The complex auxiliary positions are absent from this trace equation. The common mean integral remains outside it.

Each double Leibniz product contains $2D$ raw Cauchy denominators. The mean arcs have the guards from (1)–(3), and the mean radial sides have the fixed angular separation (5). The same exponential-distance estimate as in the coherent proof gives

$$
\prod |\hbox{raw Cauchy factor}|
\le e^{CD(1+L_1/\beta)}
\left(\frac{C\beta}{\delta_{\min}}\right)^{2D}.
\tag{15}
$$

Node coincidences within an orientation are handled by the exact determinant identity before expansion. No inverse within-orientation external Vandermonde is bounded separately.

## Full mixed external multiplier

For each mixed pair, the exact residual first-layer multiplier is

$$
v_b(a_a^+-a_b^-)
e^{-\pi(b+b^{-1})y_{ab}}
\Psi_b(y_{ab})\Psi_b(y_{ab}+\kappa_t)\Psi_b(y_{ab}+\kappa_u),
\tag{16}
$$

with $y,\kappa_t,\kappa_u$ as in the mixed-external-wall note. Its three first-layer poles correspond precisely to $w_{ab}=tu,t^{-1},u^{-1}$. Every other physical external factor, the modular polynomial, and the regular remainder is retained. Formula (16) is not substituted for the full exceptional interaction by itself.

If $(a,b)$ is not a contact edge, (7) supplies a fixed scaled tangential clearance for all three first-layer poles. Nonzero layers have their fixed normal margin. Uniform hyperbolic-gamma estimates on the permitted compact normal range therefore bound the three factors by

$$
\exp\{C(1+\beta^{-2})\}.
\tag{17}
$$

If it is a contact edge, (3) instead supplies scaled radial clearance at least $c\delta_{\min}/\beta$. A first-layer pole of each $\Psi_b$ is simple, while nonzero layers remain separated. Keeping all three factors, including a possible coincident pair or triple, gives

$$
\left|\Psi_b(y_{ab})\Psi_b(y_{ab}+\kappa_t)\Psi_b(y_{ab}+\kappa_u)\right|
\le
\exp\{C(1+\beta^{-2})\}
\left(\frac{C\beta}{\delta_{\min}}\right)^3.
\tag{18}
$$

The entire multiplier $v_b(a_a^+-a_b^-)e^{-\pi Q_by_{ab}}$ and the remaining external factors add only $CD^2/\beta^2$ to the logarithmic allowance. Consequently the full mixed external factor after the exact vector cancellation is bounded by

$$
\boxed{
\exp\{CD^2/\beta^2\}
\left(\frac{C\beta}{\delta_{\min}}\right)^{3E_*}.
}
\tag{19}
$$

This step charges a regulator loss only to actual mixed contact pairs. In particular, it does not apply a total-variation bound to the complete $D$-slot scalar kernel. The same-orientation zeros have already been consumed exactly by the two determinant identities, and the signed retained core is still present.

## Estimate and limitation

The shifted core weights have $O(D)$ flavors and the same compact pole-free domains as the coherent theorem. Decoupling the original quadratic source before the overlap expansion gives a linear-field coefficient $O(D)$ and Gaussian cost $O(1+D^2\epsilon_\beta)$. The polynomial insertion and analytic heavy factors satisfy the same signed-core allowance. Both positive and negative real representatives stay a fixed distance from the central arc throughout $\Gamma_\gamma$, so all $D$ auxiliary slots contribute the physical far-slot coercivity. The small common radial displacement changes its heavy action by only $O(ND/\beta)$.

For $B_N=C_K(Q_N)$, the exceptional count after exposing the raw rows is $D+k\le3D$. Retaining every one of these coordinates in the original collective numerator gives the same collective-polydisk condition as in the coherent projector. The filter multiplies the allowance by at most $1+144e^{-c_0K/2}$; its removal difference has the factor $144e^{-c_0K/2}$. No cutoff degree enters the regulator exponent.

Combining this signed core estimate, (15), (19), the bounded mean-cycle lengths, and the normalized $P_D$ coefficient bound gives, relative to the same physical $SU$ Cardy reference $\mathcal M_N$,

$$
\boxed{\begin{aligned}
\log\left|\frac{\mathcal I_{D,p,q,\gamma}[\chi]}{\mathcal M_N}\right|
\le{}&-\frac{cND}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}+CND
+\frac{CD^2}{\beta^2}\\
&+CD\log(N/\beta)
+3E_*\log\left(\frac{C\beta}{\delta_{\min}}\right).
\end{aligned}}
\tag{20}
$$

For any fixed $A$, if $E_*\le AD$, the final line is $O_A(D\log(N/\beta))$. Fix the source and period margins, choose $L_1$ small, then $\kappa$ small, then a sufficiently small fixed $\beta$, and finally large $N$. Uniformly for $1\le D\le\kappa N$, (20) gives

$$
\left|\mathcal I_{D,p,q,\gamma}[\chi]/\mathcal M_N\right|
\le e^{-c'ND/\beta^2}.
\tag{21}
$$

There is also an unrestricted-contact consequence. Always $E_*\le pq\le D^2/4$. After the same fixed parameter choices, (20) therefore implies

$$
\log\left|\frac{\mathcal I_{D,p,q,\gamma}[\chi]}{\mathcal M_N}\right|
\le-\frac{c_1ND}{\beta^2}+C_1D^2\log(N/\beta)
\tag{22}
$$

for large $N$, with no restriction on the mixed contact graph. For a sufficiently small fixed $a_1>0$, this gives

$$
\boxed{
D\le\min\left\{\kappa N,\frac{a_1N}{\beta^2\log(N/\beta)}\right\}
\quad\Longrightarrow\quad
\left|\mathcal I_{D,p,q,\gamma}[\chi]/\mathcal M_N\right|
\le e^{-c_2ND/\beta^2}.
}
\tag{23}
$$

At every fixed temperature, the second range is of order $N/\log N$. In (23), $\chi$ may be the entire two-arc sector indicator: all product-wall contacts, outgoing contacts, and color-confluent contacts on the guarded circles are included. Thus the result is not solely a count of sparse configurations.

At every positive regulator, all mean and auxiliary contours in the proof have the explicit guards above. The closed mean cycle retains its entire selected capture content, including any square periods implied by that cycle. The proof never deforms the signed core through a product wall or declares its collapsed output holomorphic there.

The limitation is quantitative and explicit. A dense bipartite contact graph with $D\asymp N$ incurs the prohibited $D^2\log N$ loss in (20). The full exceptional-kernel cancellation or a grouped captured-current estimate is still needed for that range. Nor do (21) or (23) bound the other mean sectors of a general multi-arc configuration, some of which may contain neutral auxiliary slots. Thus the result extends the coherent estimate to a genuine mixed part of the completed current, while leaving the dense-contact completion at linear deficit and its global phase support unresolved.
