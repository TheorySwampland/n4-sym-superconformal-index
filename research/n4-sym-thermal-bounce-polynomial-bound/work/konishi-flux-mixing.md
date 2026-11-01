# Konishi mixing from a constant five-form

A constant Ramond–Ramond five-form has a nonzero cubic coupling between the physical first-level Konishi RR component and its NS–NS component. The full tensor projection, rather than only a scalar overlap, determines the resulting massive-exchange contribution to the process with one massive RR state, one five-form, and two AdS gravitons. This is a genuine flux-assisted contribution. It is a reducible source mechanism, not the coefficient of an isolated local $K F_5 W^2$ vertex.

The calculation uses the zero-momentum background vertex itself. It does not replace the Freund–Rubin field by one inadmissible on-shell soft polarization. Its immediate thermal implication is that a small ratio $F_5/m$ in the local kinetic operator does not imply a small relative correction to the heavy normalizable response. The complete black-brane response still requires the other curvature and flux interactions.

## Background insertion

In a local Lorentz frame write $A=\{0,1,2,3,4\}$ and $S=\{5,6,7,8,9\}$. Choose the Hodge orientation so that the conventional Freund–Rubin field is

\[
F_0=f(e^{01234}+e^{56789}),\qquad f=4/L.
\tag{1}
\]

It is closed, self-dual, and covariantly constant on the classical product black brane. Its metric backreaction starts at quadratic order in $f$. A first-order RR insertion is therefore well defined about a local flat background.

[Cho–Collier–Yin, arXiv:1811.00032v4, equations (2.14), (2.24)–(2.29), and section 3.1](https://arxiv.org/html/1811.00032v4#S2.SS3.SSS1) gives the relevant string-field prescription: project the cubic bracket of the RR background and a massive fluctuation onto the degenerate physical level. Its explicit constant five-form example shows that a zero-momentum RR vertex is admissible. No worldsheet modulus or picture-changing insertion is needed for the cubic NS–NS/RR/RR amplitude in the pictures used below. The four-point source requires exchange subtraction and does not share this simplification.

There is an instructive obstruction to using a single nonzero-momentum five-form instead. With all other momenta and graviton indices in $A$, an $SO(5)_S$-invariant amplitude can only see the five-form singlets $a\,\mathrm{vol}_A+b\,\mathrm{vol}_S$. For $q\in A$, $q\ne0$, the physical constraints $\iota_{q^\sharp}F=q\wedge F=0$ force $a=b=0$. The resulting zero concerns that restricted radiative amplitude; it does not annihilate (1).

A local coherent construction makes the distinction explicit. Put

\[
q_\pm=\omega(e^0\pm e^9),\qquad
F_\pm=\frac f2(e^0\pm e^9)\wedge(e^{1234}\pm e^{5678}).
\tag{2}
\]

Each $F_\pm$ is self-dual and obeys $q_\pm\wedge F_\pm=\iota_{q_\pm^\sharp}F_\pm=0$, while $F_++F_-=F_0$. The associated real standing waves converge to $F_0$ locally as $\omega\to0$. Their individual sphere momenta require compensating momenta on the massive leg; they do not lie in the restricted all-AdS configuration above. This is a local tangent-space construction, not a deformation of the quantized global flux sector on $S^5$.

## Cubic component and full forward projection

Use the normalized massive vertices and right-moving AdS reflection of [Bargheer–Minahan–Pereira, arXiv:1311.7461v2, appendix B and appendix C.4](https://arxiv.org/html/1311.7461v2#A3.SS4). In the rest frame set $\alpha'=4$, $m=1$, and define

\[
H=i\Gamma^{01234},\qquad
P_{ij}=\delta_{ij}-\frac19\Gamma_i\Gamma_j,
\qquad
r_i=\begin{cases}-1,&i=1,2,3,4,\\+1,&i=5,\ldots,9.\end{cases}
\]

The dimensionless background bispinor and massive RR polarization are

\[
t_F=\zeta C^\dagger H,\qquad
t_{R,\ell j}=\sqrt2\,r_\ell C^\dagger H P_{\ell j}.
\tag{3}
\]

Here $\zeta$ defines the background in the BMP spin-field convention. It is not silently identified with the coefficient $f$ in (1).

The canonically normalized first-level component states are

\[
|44\rangle=V_1/\sqrt{44},\qquad
|84\rangle=V_2/\sqrt{84},\qquad
|R\rangle=V_3/16.
\]

The right-moving reflection is included in each vertex. Write

\[
|B\rangle=\frac{\sqrt{44}|44\rangle+\sqrt{84}|84\rangle}{\sqrt{128}},
\qquad
|K\rangle=-\frac{|B\rangle+|R\rangle}{\sqrt2}.
\tag{4}
\]

The norms follow from the source's $44+84+128=256$ primary norm; in particular $V_3$ itself has squared norm $256$.

At zero background momentum the two chiral contractions in appendix C.4 reduce to

\[
X_{44}^{ijp}=\delta^{jp}\Gamma^iC,
\qquad
X_{84}^{ijkp}=\frac{3\sqrt2}{2}\delta^{ip}\Gamma^j\Gamma^k\Gamma^0 C,
\tag{5}
\]

inside the symmetric-traceless and three-form contractions, respectively. Performing the chiral trace with sixteen spinor components gives

\[
\langle V_1 F V_3\rangle=352\sqrt2\,\zeta g_c^3,
\qquad
\langle V_2 F V_3\rangle=672\sqrt2\,\zeta g_c^3.
\tag{6}
\]

The relative sign is plus. The time-like Clifford matrix, the transpose in the RR contraction, and the right-moving reflection must all be kept to obtain this sign. After the physical state normalizations,

\[
\boxed{
\frac{\langle44,F,R\rangle}{g_c^3}
=\frac{\sqrt{44}}{\sqrt2}\zeta,
\qquad
\frac{\langle84,F,R\rangle}{g_c^3}
=\frac{\sqrt{84}}{\sqrt2}\zeta,
\qquad
\frac{\langle B,F,R\rangle}{g_c^3}=8\zeta.
}
\tag{7}
\]

This is more than a pair of scalar projections. On the entire $44\otimes44$ polarization space the unnormalized Clifford kernel is minus sixteen times the symmetric-traceless inner product with the right reflection. On the entire $84\otimes84$ space the corresponding ordered-triple kernel is minus thirty-two times the reflected three-form inner product. The mixed $44\otimes84$ and $84\otimes44$ spaces have no $SO(4)_A\times SO(5)_S$ singlet. Consequently the physical RR state in (3) maps to the single NS–NS direction $B$, with no omitted NS–NS scalar direction.

The reverse map has also been calculated. Applying the two gamma-traceless vector-spinor projectors to the RR source generated by $B$ gives exactly the tensor in (3), with coefficient $8\zeta$. Its projection onto every orthogonal RR polarization vanishes. This is a direct tensor identity, not an inference from Hermiticity or a truncation to three initially chosen scalar states. The full first-level linear-flux cubic therefore preserves $\operatorname{span}\{B,R\}$ and has the block

\[
\boxed{\mathcal V_F\big|_{B,R}=8\zeta
\begin{pmatrix}0&1\\1&0\end{pmatrix}.}
\tag{7a}
\]

The diagonal entries vanish by Ramond parity. The eigenstates are $(B\pm R)/\sqrt2$. A separate full reverse-projection check gives zero for

\[
|D\rangle=\frac{\sqrt{84}|44\rangle-\sqrt{44}|84\rangle}{\sqrt{128}}.
\tag{7b}
\]

Thus $\operatorname{span}\{B,R,D\}$ is invariant under this linear-flux cubic, with block $8\zeta\,\sigma_x\oplus0$. The zero result for $D$ includes the projection onto RR states outside $R$; it is not merely a vanishing entry in a chosen $3\times3$ submatrix.

The massless two-flux contraction supplies a useful normalization datum in the same convention:

\[
-\frac12\operatorname{Tr}_{16}
\left[t_F\Gamma_M C\,t_F^{\mathsf T}(\Gamma_N C)^{\mathsf T}\right]
=8\zeta^2\operatorname{diag}(1,-1,-1,-1,-1,1,1,1,1,1)_{MN}.
\tag{8}
\]

Converting this into $f$ requires keeping the string-field kinetic and picture-changing conventions together. The BMP normalized picture-zero NS–NS vertex and the Cho–Collier–Yin picture-raising operator differ by a factor of four across the two chiral sectors. The consistent field conversion and the massless backreaction calculation are derived in [the normalization note](konishi-flux-normalization.md). They give

\[
|\zeta|=\frac{\sqrt{\alpha'}\,|f|}{16\pi},
\qquad
|\delta M^2_{BR}|=\frac{64\pi|\zeta|}{\alpha'}
=2m_0|f|,\qquad m_0=\frac2{\sqrt{\alpha'}}.
\tag{8a}
\]

The magnitude is obtained from the two-flux stress tensor, not fitted to the Konishi dimension. That quadratic backreaction does not fix the remaining relative RR reality/source phase between the analytic vertex convention and the Lorentzian kinetic equation. The unordered mass-squared shifts are $\pm2m_0|f|$. With the physical primary assigned to the lower branch, the two scalar branches have, to first order in the weak background,

\[
m_\pm^2=m_0^2\pm2m_0f+O(L^{-2}),
\qquad
\Delta_\pm=m_0L+2\pm4+O((m_0L)^{-1}).
\tag{8b}
\]

Thus the lower, uncoupled, and upper scalar states have constant terms $-2$, $+2$, and $+6$, respectively. The known Konishi constant term is a check on this calculation. Higher-curvature terms are not determined by the linear-flux block, and $D$ is only asserted to decouple at this order.

## A definite massive-exchange source

For the two unit AdS gravitons used in [the previous cubic anchor](konishi-graviton-source.md), the normalized primary obeys

\[
\langle K,h,h\rangle/g_c^3=1/16.
\]

Ramond parity gives $\langle R,h,h\rangle=0$, so (4) implies

\[
\langle B,h,h\rangle/g_c^3=-\frac1{8\sqrt2}.
\tag{9}
\]

Combining (7), (9), and the complete forward projection gives the nonzero factorization contraction

\[
\boxed{
\sum_{a\in\text{first massive NS--NS level}}
\frac{\langle R,F,a\rangle\langle a,h,h\rangle}{g_c^6}
=-\frac{\zeta}{\sqrt2}.
}
\tag{10}
\]

The common propagator normalization and the conversion from a momentum-squared pole to a dimensionless string invariant must be restored when quoting a four-point amplitude residue. Equation (10) fixes its nonvanishing polarization contraction and relative sign without that convention-dependent factor. It is not an estimate of an arbitrary local coefficient.

For the complete external Konishi primary, only its RR component contributes when the other non-graviton insertion is $F$. Multiplying (10) by the coefficient $-1/\sqrt2$ in (4) gives the corresponding contraction $+\zeta/2$. The NS–NS part has an odd number of RR insertions and vanishes.

In the physical soft-wave construction, one may take $E=\sqrt{1+\omega^2}-\omega$, massless graviton momenta $(E/2,\pm E/2,0,\ldots)$, and $q_\pm=(\omega,0,\ldots,\pm\omega)$. The massive momentum then remains on its $m=1$ shell. The invariant of the two gravitons is $s_{12}=-E^2$, so $s_{12}+1=2E\omega\to0$. This is exactly the degenerate massive exchange represented by (10). A local contact term has no such pole and cannot remove its residue. Extracting a finite contact remainder requires the string-field exchange prescription; setting the soft momentum to zero in the un-subtracted four-point amplitude is not a definition of that remainder.

## Consequence for the radial response

The distinction between a direct source correction and kinetic mixing is quantitative. Let $m_0=2/\sqrt{\alpha'}$, $\Lambda=L/\sqrt{\alpha'}$, and use the known planar dimension

\[
\Delta_K=2\Lambda-2+2\Lambda^{-1}+\cdots.
\]

The physical five-dimensional scalar mass therefore has the expansion

\[
m_K^2L^2=\Delta_K(\Delta_K-4)
=4\Lambda^2-16\Lambda+20+O(\Lambda^{-1}).
\tag{11}
\]

The term linear in $\Lambda$ agrees with the lower eigenvalue $-2m_0|f|$ of the normalized mixing block (8a). Equation (11) checks its magnitude and supplies higher terms which the cubic calculation does not determine. Assigning the analytic BMP plus combination to the negative mass shift requires the consistent RR source phase, as explained after (8a). Pure metric backreaction begins at quadratic flux order.

Even though $|m_K^2-m_0^2|/m_0^2=O(f/m_0)$, the corresponding dimension shift is finite. A minimally coupled scalar of the bare flat mass has

\[
\Delta_0=2+\sqrt{4+4\Lambda^2},\qquad
\Delta_K-\Delta_0=-4+O(\Lambda^{-1}).
\tag{12}
\]

Thus $h=\Delta/4$ shifts by order one. In a fixed-background two-component model with constant off-diagonal mass entry $\kappa$, the exact mixed response is a difference of the two scalar resolvents:

\[
G_{RB}=\frac12\left[G(m_0^2+\kappa)-G(m_0^2-\kappa)\right],
\qquad
G(m^2)=(\Box-m^2)^{-1}.
\tag{13}
\]

Its first-order term is $\kappa\,\partial_{m^2}G$. The factor $\kappa=O(m_0f)$ is divided by $\partial_h(m^2L^2)=16(2h-1)$ in the normalizable coefficient, leaving an order-one coefficient of $\partial_h$. This is the radial form of the massive exchange in (10). Expanding before diagonalizing also produces derivatives of $w^h$, hence logarithmic boundary terms; the mixed packet and its boundary dictionary must be retained.

For the specified $W^2$ source, the classical one-point response at $\beta=1$ has the large-$h$ factor

\[
b_h\propto\operatorname{poly}(h)
\frac{(\pi/\sqrt2)^{4h}}{\sin\pi h}.
\]

Away from resonance its logarithmic derivative is

\[
\partial_h\log b_h
=4\log(\pi/\sqrt2)-\pi\cot\pi h+O(h^{-1}).
\tag{14}
\]

It is not $O(h^{-1})$. Near the real resonance set it is unbounded. Thus a uniform relative $F_5/m$ estimate on the full thermal response fails already as an inference from the leading kinetic power count. A small relative mass-squared perturbation can change the response by order one, and the separated coefficient cannot be treated perturbatively through its mixing poles.

By contrast, an additional direct source of the form $(f/m)w^2j(w/h^2)$ retains the factor $f/m$ under the analytic-source norm hypothesis of [the radial kernel theorem](radial-source-kernel.md). This is a different statement: it assumes a uniformly bounded complete source function and a fixed diagonal kinetic operator. The actual flux-dependent source and kinetic operator have not been shown to obey that hypothesis through the string-curvature region.

The new physical datum is therefore the nonzero constant-flux cubic, its complete forward tensor projection, and the definite massive-exchange contraction (10). The irreducible four-point remainder, higher background multiplicity, and the corrected thermal radial problem remain to be determined. This note does not provide the finite-rank polynomial bound in problem 117.

## Reproduction

The companion script `konishi-flux-mixing.py` evaluates the Clifford contractions with the complete transverse projectors and checks the tensor projection before reducing to the scalar states. It keeps the background parameter $\zeta$ explicit. The calculation has no numerical continuation through a thermal pole.
