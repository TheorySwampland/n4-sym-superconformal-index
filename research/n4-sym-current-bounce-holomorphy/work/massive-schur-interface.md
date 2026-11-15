# A massive-sector Schur criterion for the current EFT

There is a precise operator interface between a gapped proper-mass sector and the exterior current equation. It must use the Euclidean geometric mass form, not a gap in the optical Hamiltonian: horizon redshift puts the latter's continuum threshold at zero even for a massive field.

The criterion below controls the nonlocal Schur complement and retains the current source map and contact term. Under a mass-weighted vertex bound and one additional form-domain bound, a mixing of sufficient size \(hV_0\), with \(h=\lambda^{-1/2}\), has a local \(h^3\) Schur term and an \(O(h^{7/2}\operatorname{poly}|n|)\) remainder. This is enough on the logarithmic vertical window. The scaling \(V_h=hV_0\) is an explicit sufficient assumption, not a deduction from the mass gap or from the existence of an \(R^4\) interaction.

A second, weaker criterion only matches the action on the reference current solution. It can remain useful when derivative mixing prevents uniform local matching on the full energy space. Neither criterion has yet been verified for the complete physical type-IIB string field system on the RR black-brane background.

Two subsequent results sharpen the interface. [A horizon cutoff argument](horizon-source-cutoff.md) replaces the full source form-domain condition by a positive cutoff regularity exponent for a common positive scalar-form pencil. [The physical pole norm](invariant-current-source.md) obtains the expected mass-reduced norm from full flat-string residues, while showing that a formal equation-of-motion map to such reduced sources can be unbounded over the tower. Neither addition supplies the complete curved IIB source map assumed here.

## The geometric mass form survives horizon redshift

For an explicit scalar channel, use \(L=r_h=1\),

\[
f(r)=r^2-r^{-2},\qquad r>1,
\qquad Q=2n,
\]

and the Euclidean radial form

\[
\mathfrak a_M(n)[\phi]
=\int_1^\infty dr\,r^3
\left[f|\phi'|^2+M^2|\phi|^2
+\frac{4n^2}{f}|\phi|^2\right].
\tag{1}
\]

The source/response boundary conditions are normalizability at the AdS boundary and the analytic incoming/finite-form-energy condition at the horizon. If \(n=\sigma+it\), \(\sigma>0\), then

\[
\operatorname{Re}\frac{\mathfrak a_M(n)[\phi]}n
=\frac{\sigma}{|n|^2}
\int r^3(f|\phi'|^2+M^2|\phi|^2)dr
+\sigma\int\frac{4r^3}{f}|\phi|^2dr.
\tag{2}
\]

This is the same rotated coercivity mechanism as in [the exterior Maxwell estimate](exterior-resolvent-bound.md), now with an additional positive mass term.

In contrast, the optical coordinate \(dx=dr/f\) and field \(\psi=r^{3/2}\phi\) give

\[
H_M=-\partial_x^2+
f\left[M^2+\frac{3f'}{2r}+\frac{3f}{4r^2}\right].
\tag{3}
\]

Its potential tends to zero at the horizon, so one cannot use \(H_M\geq M^2\) or a uniformly gapped optical resolvent. The actual radial barrier and its absorptive kernel are analyzed in [radial string mass barrier](radial-string-mass-barrier.md).

The source norm is part of this distinction. A covariant source \(j\) pairs as \(\int r^3j\phi\,dr\). Its optical source is

\[
J_{\rm opt}=f r^{3/2}j,
\qquad
\|j\|_{L^2(r^3dr)}^2
=\int\frac{|J_{\rm opt}(x)|^2}{f(x)}dx.
\tag{4}
\]

A regular proper-volume source therefore vanishes as \(f\) in the optical equation. The estimate derived from (2) is

\[
\|R_M(n)j\|_{L^2(r^3dr)}
\leq C\frac{|n|}{\sigma M^2}
\|j\|_{L^2(r^3dr)},
\tag{5}
\]

not the corresponding estimate for an arbitrary unweighted optical source. The polynomial suppression of an extended regular source reaching the horizon in [horizon source overlap](horizon-source-overlap.md) is consistent with (5). Fixed-radius exponential attenuation alone would not give this full virtual-response bound.

## Abstract heavy form and the weighted vertex

Let \(\mathcal K_H\) be the proper-volume Hilbert space of physical heavy fields, including any tower index. Let \(D\geq d_*>0\) be the dimensionless proper-mass operator, so the leading mass term is \(h^{-1}D^2\). Write the heavy pencil as

\[
\mathcal M_h(n)=h^{-1}D^2+\mathcal K_h(n).
\tag{6}
\]

Let \(q_H,b_H\) be its positive kinetic and frequency forms. Use

\[
\|w\|_{E_{H,h,n}}^2
=q_H(w)+|n|^2b_H(w)+h^{-1}\|Dw\|_{\mathcal K_H}^2,
\]

\[
\|w\|_{E_{H,0,n}}^2
=q_H(w)+|n|^2b_H(w)+\|Dw\|_{\mathcal K_H}^2.
\tag{7}
\]

The sufficient heavy assumptions, uniformly on the frequency window, are

\[
\operatorname{Re}\frac{\langle w,\mathcal M_h(n)w\rangle}{n}
\geq c\frac{\operatorname{Re}n}{|n|^2}
\|w\|_{E_{H,h,n}}^2,
\tag{8}
\]

and

\[
|\mathfrak k_h(n)(v,w)|
\leq C N^{r_K}\|v\|_{E_{H,0,n}}\|w\|_{E_{H,0,n}},
\qquad N=1+|n|.
\tag{9}
\]

The scalar form (1) satisfies these assumptions with a fixed polynomial bound. For a coupled string tower, (8)–(9) are genuine additional conditions on its curvature couplings, physical projection, and domain. A fixed-level flat-space mass formula does not establish them uniformly over the tower.

Let \(R_h=\mathcal M_h^{-1}\). A source \(j\) need only have finite weighted norm \(\|D^{-1}j\|\); it need not lie in the unweighted proper-volume Hilbert space. The source pairing and (8) give

\[
\boxed{
\|R_hj\|_{E_{H,h,n}}
\leq C\sqrt h\,\frac{|n|}{\operatorname{Re}n}\|D^{-1}j\|,
\qquad
\|DR_hj\|\leq
Ch\,\frac{|n|}{\operatorname{Re}n}\|D^{-1}j\|.
}
\tag{10}
\]

In particular,

\[
|\langle j_1,R_hj_2\rangle|
\leq Ch\,\frac{|n|}{\operatorname{Re}n}
\|D^{-1}j_1\|\|D^{-1}j_2\|.
\tag{11}
\]

This is the appropriate inverse-mass-squared estimate for the Schur complement. For separate modes, its vertex condition contains sums weighted by \(D_a^{-2}\). Convergence of an absorptive sum weighted by \(D_a^{-4}\) is generally weaker. For example, unit weights and \(D_a^2=a\) give a finite fourth-inverse-mass sum but a divergent second-inverse-mass sum. The particular quartic horizon weights already computed in this unit have both sums finite; the distinction matters for a general full vertex.

## Local Schur expansion with a controlled nonlocal remainder

Let \(E_{L,n}\) be the light current energy space from [the exterior estimate](exterior-resolvent-bound.md). Assume, as a sufficient scaling choice,

\[
V_h(n)=hV_0(n)+W_h(n),
\]

\[
\|D^{-1}V_0(n)\|_{E_L\to\mathcal K_H}\leq C N^r,
\qquad
\|D^{-1}W_h(n)\|_{E_L\to\mathcal K_H}
\leq C h^{1+\eta}N^r,
\quad \eta>0.
\tag{12}
\]

For complex frequency, define the analytic adjoint by \(T^\sharp(n)=T(\bar n)^*\). The opposite-frequency bounds are included in (12). The heavy self-energy is

\[
\Sigma_h=V_h^\sharp R_hV_h.
\]

Equation (11) immediately gives

\[
\|\Sigma_h\|_{E_L\to E_L^*}
\leq C h^3N^{2r+1}
\tag{13}
\]

on any vertical strip with \(\operatorname{Re}n\geq\sigma_0>0\). This controls the full nonlocal operator, but does not yet identify its leading local coefficient.

For that additional step, impose the form-range condition

\[
\boxed{
\|D^{-2}V_0(n)u\|_{E_{H,0,n}}
\leq C N^s\|u\|_{E_{L,n}}.}
\tag{14}
\]

The weak resolvent identity follows by testing the heavy equation against \(D^{-2}j_2\):

\[
\langle j_2,(R_h-hD^{-2})j_1\rangle
=-h\,\mathfrak k_h(n)(R_hj_1,D^{-2}j_2),
\tag{15}
\]

with the appropriate analytic adjoint in the first argument at complex \(n\). Equations (9), (10), and (14) yield the operator estimate

\[
\boxed{
\Sigma_h
=h^3V_0^\sharp D^{-2}V_0
+O_{E_L\to E_L^*}
\left(h^{7/2}N^{r+s+r_K+1}
+h^{3+\eta}N^{2r+1}\right).}
\tag{16}
\]

The \(h^{1/2}\) gain only uses a form-domain estimate, rather than a full second-order graph norm. If \(\mathcal K_hD^{-2}V_0\) is bounded directly into the proper source space with polynomial frequency growth, the strong resolvent identity improves the first remainder to \(O(h^4\operatorname{poly}N)\).

A slowly varying mass matrix can also be included. If \(D_h\) is uniformly comparable to \(D\), the form estimates are uniform with \(D_h\), and

\[
\|D(D_h^{-2}-D^{-2})D\|=O(h^{\eta_M}),
\]

then replacing \(D_h\) by \(D\) in the leading coefficient adds \(O(h^{3+\eta_M}\operatorname{poly}N)\). This retains mass renormalization instead of silently identifying the curved-background mass operator with its flat-space leading value.

On \(|\operatorname{Im}n|\leq A\log(1/h)\), every displayed positive power beyond \(h^3\) dominates the polynomial frequency factors. Thus (16) is a concrete sufficient \(o(h^3)\) nonlocal-operator comparison.

## A geometric class satisfying the range condition

For a scalar heavy channel and a transverse Maxwell light field \(A(r)\), the light form has weights \(rf\) and \(4r/f\). Consider a multiplication source \(j=t(r)A(r)\), with any explicit polynomial frequency factor kept outside \(t\). Sufficient radial conditions are

\[
\sup_{r>1}r^2f|t|^2<\infty,
\qquad
\sup_{r>1}r^2|t|^2<\infty,
\qquad
\sup_{r>1}r^2f^2|t'|^2<\infty.
\tag{17}
\]

The first compares its proper-volume norm to the light frequency norm. The second controls both the differentiated-light contribution to the heavy gradient form and its frequency form. The third controls the derivative of the coefficient. Consequently \(t:E_L\to\mathcal K_H\) and \(t:E_L\to E_{H,0,n}\) are bounded with polynomial frequency constants. A smooth horizon-regular \(t\) decaying as \(r^{-2-\epsilon}\), with \(t'=O(r^{-3-\epsilon})\), satisfies these estimates and also makes the boundary-source lift \(t\eta\) a finite proper-volume/form source.

This is not an abstract mass-gap assertion: it displays the needed radial weights. Optical tidal multiplication terms proportional to \(f\) times a sufficiently decaying radial profile have precisely the proper-source conversion (4). The actual fixed-channel radial calculation in [radial string mass barrier](radial-string-mass-barrier.md) provides an example of this structure. Its presence in one channel does not establish (12), its \(h\)-scaling, or a uniform tower bound for all IIB cubic couplings.

For a diagonal scalar tower sharing such a profile, write \(V_hA=v_h(n)t(r)A\,(q_a)_a\). If \(\sum_a|q_a|^2/D_a^2<\infty\), the weighted source bound follows directly; the derivative part of (14) uses \(\sum_a|q_a|^2/D_a^4\), which is then finite as well because \(D_a\geq d_*\). The full Schur contribution is bounded by \(h|v_h(n)|^2\operatorname{poly}N\), and its local approximation has a remainder bounded by \(h^{3/2}|v_h(n)|^2\operatorname{poly}N\). The known first quartic creator weights in [horizon source overlap](horizon-source-overlap.md) meet these mass-sum conditions. This verifies the tower part of the criterion for that restricted diagonal model; it does not identify its actual coupling amplitude with \(h\), remove curvature-induced mixing, or control the complete string vertex.

More explicitly, those already degeneracy-summed weights are

\[
\rho_m=20\frac{2H_{m-1}^2-H_{m-1}^{(2)}}{m^2},
\qquad M_m^2=\frac{4m}{\alpha'}.
\]

Their full virtual-response weight is

\[
\boxed{
\sum_{m\geq2,\alpha}\frac{|q_{m\alpha}|^2}{M_m^2}
=\frac{\alpha'}4\,\mathcal C_{\rm Schur},
\qquad
\mathcal C_{\rm Schur}
=20\left[4\zeta(3,1,1)+\zeta(3,2)\right]<\infty.}
\tag{17a}
\]

This follows by expanding \(2H_{m-1}^2-H_{m-1}^{(2)}=4H_{m-1}(1,1)+H_{m-1}^{(2)}\) in the positive nested sums. Its tail beyond level \(m_0\) is \(O(\alpha'\log^2m_0/m_0^2)\). Thus the relevant inverse-mass-squared norm, not only the absorptive inverse-fourth-mass norm, is finite for this specified creator.

## Retaining the physical current source map

Consider the quadratic block problem after a current boundary lift, written schematically as

\[
\mathcal A_h=
\begin{pmatrix}L_h&V_h^\sharp\\V_h&\mathcal M_h\end{pmatrix},
\qquad
f_h=\binom{f_{L,h}}{f_{H,h}}.
\tag{18}
\]

The renormalized boundary quadratic response has the form

\[
\mathcal G_h=\kappa_h-f_h^\sharp\mathcal A_h^{-1}f_h.
\tag{19}
\]

An overall fixed current normalization is understood. At a radial cutoff, (19) is the ordinary stationary-action formula. One then makes the same local contact subtraction on the exact and reference problems; equivalently the comparison can be made after the contact-free divided difference. The boundary lift, induced heavy source, and normalization are part of the data in (18)–(19).

Eliminating the heavy field gives the exact identities

\[
\begin{aligned}
S_h&=L_h-V_h^\sharp R_hV_h,\\
f_{{\rm eff},h}&=f_{L,h}-V_h^\sharp R_hf_{H,h},\\
\kappa_{{\rm eff},h}&=\kappa_h-f_{H,h}^\sharp R_hf_{H,h},
\end{aligned}
\tag{20}
\]

and

\[
\boxed{\mathcal G_h=
\kappa_{{\rm eff},h}
-f_{{\rm eff},h}^\sharp S_h^{-1}f_{{\rm eff},h}.}
\tag{21}
\]

The operator correction alone is not the current correction. If \(f_{H,h}=h j_\eta+O(h^{1+\eta})\) in the same weighted source norm, with \(D^{-2}j_\eta\) in the heavy form domain, the other terms have the controlled leading pieces

\[
f_{{\rm eff},h}=f_{L,h}-h^3V_0^\sharp D^{-2}j_\eta+o(h^3),
\]

\[
\kappa_{{\rm eff},h}
=\kappa_h-h^3\langle j_\eta,D^{-2}j_\eta\rangle+o(h^3),
\tag{22}
\]

with polynomial frequency remainders of the form already derived. These are the source and contact/Poisson-map partners of the effective bulk operator. A bounded change of bulk field variables, together with its induced changes of \(f_h\) and \(\kappa_h\), leaves (19) unchanged. Discarding either companion in (20) would spoil that invariance. A change of variables must also preserve the physical nonnormalizable current source; otherwise it changes the observable.

The intended local matching condition is consequently a matching of all three effective data in (20) to the strict first-order Maxwell system. In a representative where it is an operator identity, the coefficient obeys

\[
L_{{\rm direct},3}-V_0^\sharp D^{-2}V_0
=\frac{\zeta(3)}8\,L_{{\rm Maxwell},1},
\tag{23}
\]

with the corresponding source and normalization terms retained. Lower-order direct interactions and exchanges may cancel before this form is reached. Equation (23), the vertex scaling in (12), and the bounded field/source map are not implied solely by flat-space fixed-order power counting.

## Two sufficient current-response comparisons

Let \((L_*,f_*,\kappa_*)\) denote the strict exterior Maxwell model, including its boundary normalization, and let \(u_*=L_*^{-1}f_*\). Its inverse and source have polynomial frequency bounds by [the exterior resolvent theorem](exterior-resolvent-bound.md). Work on the fixed logarithmic window and suppose the Schur inverse has the same kind of polynomial bound. This stability follows, for example, if \(\|L_*^{-1}(S_h-L_*)\|<1/2\), which only needs a positive power of \(h\) times a polynomial in frequency.

The strong sufficient comparison is

\[
\|S_h-L_*\|+\|f_{{\rm eff},h}-f_*\|
+|\kappa_{{\rm eff},h}-\kappa_*|
\leq C h^{3+\eta_*}N^R,
\qquad \eta_*>0,
\tag{24}
\]

in the energy/form-dual norms and one common finite contact prescription. The resolvent identity in (21) then gives

\[
\mathcal G_h-\mathcal G_*=O(h^{3+\eta_*}\operatorname{poly}N)
=o(h^3)
\tag{25}
\]

uniformly on the logarithmic window. Equations (12)–(16), matching of the direct light block, and the source conditions in (22) are one explicit way to obtain (24).

A weaker comparison can be better suited to derivative vertices. Put

\[
\delta S=S_h-L_*,\quad
\delta f=f_{{\rm eff},h}-f_*,\quad
\delta\kappa=\kappa_{{\rm eff},h}-\kappa_*,
\qquad
r_h=\delta f-\delta S u_*.
\]

Stationarity gives the exact identity

\[
\boxed{
\mathcal G_h-\mathcal G_*
=\delta\kappa+u_*^\sharp\delta S u_*
-u_*^\sharp\delta f-\delta f^\sharp u_*
-r_h^\sharp S_h^{-1}r_h.}
\tag{26}
\]

Thus it suffices to control the first four terms together as \(O(h^{3+\eta_*}N^R)\), and to have

\[
\|r_h\|\leq C h^pN^R,
\qquad p>\frac32.
\tag{27}
\]

The remaining term is \(O(h^{2p}\operatorname{poly}N)=o(h^3)\). In particular, an \(O(h^2)\) residual is enough. This asks for a controlled action matching on the actual reference current solution, rather than local matching on every high-radial-momentum state. It retains the current source data and is invariant under consistent changes of the field representative.

Once either (25) or (26)–(27) is proved for the exact theory, applying divided differences and [vertical frequency transfer](vertical-frequency-transfer.md) identifies its first physical-strip coefficient. The hypothesis is quantitative; the formal value of an on-shell amplitude or a coefficient at each fixed frequency does not establish its uniform logarithmic-window remainder.

## Why derivative counting and a mass gap do not suffice

There is a simple positive flat-space model showing the issue. At radial Fourier momentum \(p\), take light and heavy symbols

\[
L=p^2+1,\qquad M_h=p^2+h^{-1}+1,
\qquad V_h=hp.
\]

The heavy sector is uniformly massive and the weighted vertex is bounded from the light energy space. Its Schur term is

\[
\Sigma_h(p)=\frac{h^2p^2}{p^2+h^{-1}+1}.
\]

It has an \(O(h^3)\) light-energy form bound. Nevertheless the candidate local term \(h^3p^2\) does not approximate it by \(o(h^3)\) in that norm:

\[
\frac{|\Sigma_h(p)-h^3p^2|}{p^2+1}
\longrightarrow h^3
\quad\text{as }p\to\infty.
\tag{28}
\]

The form-range condition (14) fails because it would require an additional derivative of the light field. On a bounded low-momentum set the usual local expansion works, but it is not uniform over the full energy space. With \(V_h=hp^2\), even the full Schur norm is only \(O(h^2)\): two derivative vertices can remove the expected mass suppression in that stronger norm.

This is why the source-specific criterion (26) matters. Regularity or analytic-weight bounds for the actual Poisson solution may control its high radial momenta even when an all-state operator norm fails. Derivative vertices can also fail the form-range condition at the horizon: a regular mode behaves as \(D^n\) in proper distance, while a derivative source behaves as \(D^{n-1}\). Its proper-volume norm can be finite for \(\operatorname{Re}n>0\), although an additional derivative needed for the form norm requires a stronger endpoint condition. Such factors must be checked in the actual covariant vertex rather than replaced by flat momentum counting.

## Actual string data still required

For the full type-IIB application, the needed inputs are now specific:

* A physical heavy/light decomposition with the massless and other nongapped supergravity modes retained in the light block. Pure gauge or BRST zero modes cannot be inverted as massive fields. The physical projector and constraint solution must be bounded and analytic on the frequency window, and preserve the current boundary source.
* A uniform proper-mass coercivity estimate such as (8), including RR mixing and nonminimal curvature terms. Positivity of each fixed-level flat-space mass does not by itself control all background-induced level mixing.
* Mass-weighted cubic vertex and source bounds, together with the form-range condition or a source-specific replacement. [The flat matter-oscillator estimate with stubs](stubbed-cubic-vertex-bound.md) supplies a concrete weighted level bound, but ghosts, picture-changing, zero modes, and the RR background still have to be included in the actual off-shell operator.
* A controlled match of direct interactions, virtual heavy exchange, physical source normalization, and local contacts to the strict \(\alpha'^3\) current equation. If lower-order pieces cancel, the cancellation and its remainder must be retained in the chosen norm; one cannot simply assign the favorable scaling (12) to every individual vertex.

The known smooth exterior geometry supplies the scalar norm conversion and the coercivity mechanism, and the known first-order current equation supplies the target matching coefficient. The complete IIB vertex, domain, and remainder estimates are not currently available in this unit. These are the remaining dynamical conditions, rather than an assumed positive optical mass gap or an unspecified need for all-order control.
