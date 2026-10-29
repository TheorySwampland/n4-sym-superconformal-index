# Native contact operator

Date: 2026-10-28. Fourteenth analytic batch, baseline `937bbcf`. **The actual canonically weighted contact correction now has an exact complete resolvent and a four-gauge integral, giving a full quadratic upper cap with every hole and Gaussian field included. A separate exact reflection keeps the original single-rank index and exhibits the unbounded wall multiplier that a proposed dual contraction would have to control.** The original native signed pressure is still unresolved; the cap below is for the actual fourth-power canonical correction, not for the original index at four times the rank. New derivations await independent review.

The unit entry was reread in full, together with the fourteenth coordination record. The Markdown style skill remains in use. The determinant reference and clock-energy criterion are inputs, not substitutes for the weighted operator. There is no new field, return, degree, trace, or quartet cutoff. No report, commit, numerical scan, or unchanged-proof review was performed.

## Exact target

Retain the native physical family
\[
x=ir,\quad r=e^{-\delta},\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
g_m=(1-x^m)h_m,\qquad f_m=x^m+g_m.
\tag{1}
\]
Every scalar and regular mode remains. With the original standard complex Gaussians,
\[
V(z)=\sum_{m\ge1}\sqrt{g_m/m}
(Z_mz^m+\overline Z_mz^{-m}),\quad
K_Z=D_xT(e^V),\quad X=x^4=r^4,
\]
\[
W=\sum_{j=0}^3V(x^{-j}z),\qquad
\mathcal C_4=
T(e^{V(x^{-3}z)})T(e^{V(x^{-2}z)})
T(e^{V(x^{-1}z)})T(e^V)T(e^W)^{-1}.
\tag{2}
\]
The complete Hardy identity is \(K_Z^4=D_X\mathcal C_4T(e^W)\). Put
\[
\mathcal N_n=(X;X)_nX^{-n(n-1)/2}.
\]
The target from the preceding batch is
\[
\boxed{
\mathfrak E_n=\mathcal N_n\int
\left[e_n(K_Z^4)-\det\mathcal C_4\,
e_n(D_XT(e^W))\right]d\gamma(Z).
}
\tag{3}
\]
The coefficient \(e_n\) is taken before the Gaussian integral. The second term is the already evaluated reference
\[
\mathfrak B_n=\prod_m(1-4h_m)^{-1}
+O_t(\delta^{-1}e^{-2n\delta}+e^{-cn}).
\tag{4}
\]
The first term \(\mathfrak A_n^{(4)}=\mathfrak B_n+\mathfrak E_n\) contains the full contact operator.

The original one-rank observable instead remains
\[
I_N=e^{-\sum_mf_m/m}\,
x^{-N(N-1)/2}\int e_N(K_Z)d\gamma.
\tag{5}
\]
Its original \(SU(N)\) subtraction is displayed explicitly. Neither (3) nor (4) is identified with (5) by changing rank labels.

## Complete hole resolvent

The [Hardy-resolvent companion](native-hardy-resolvent.md) sets
\[
Q_Z=T(e^W)D_X,\qquad L_Z=\mathcal C_4^{-1}-I.
\]
Both are trace class. At every fixed field,
\[
\boxed{
\det(I+sK_Z^4)
=\det\mathcal C_4\,
\det(I+L_Z+sQ_Z).
}
\tag{6}
\]
Where the resolvent exists, this is
\[
\det\mathcal C_4\,
\det(I+sQ_Z)
\det[I+L_Z(I+sQ_Z)^{-1}].
\tag{7}
\]
The whole product extends through every zero of \(\det(I+sQ_Z)\), by (6). Its zeros are not excluded by choosing an unproved common charge circle.

Consequently (3) is exactly
\[
\boxed{
\mathfrak E_n=\mathcal N_n\int[s^n]\,
\det\mathcal C_4
\{\det(I+L_Z+sQ_Z)-\det(I+sQ_Z)\}\,d\gamma.
}
\tag{8}
\]
This contains every inverse-minor or thermal-hole term. The finite Hardy-section identity is taken first, then its fixed-field canonical limit. No unrestricted hole expansion is averaged termwise.

## Actual four-gauge completion

The resolvent has a complete finite-rank interpretation. Let \(P_n\) be the orthogonal length-at-most-\(n\) projection in ordinary Schur Fock space. If \(V_m=a_m/m\), \(V_{-m}=b_m/m\), the exact Toeplitz minor contains
\[
\Gamma_+(b)P_n\Gamma_-(a),
\]
including its middle rank wall. Its fourth power gives four such walls on one cyclic Fock trace with one shared Gaussian field.

Completing the Gaussian only after the rank coefficient gives the exact integral
\[
\boxed{
\begin{split}
\mathfrak A_n^{(4)}=(X;X)_n\int_{U(n)^4}
\exp\Bigg[\sum_{m\ge1}\frac1m
\Big\{x^m\sum_{a=0}^3P_{a,m}P_{a+1,-m}
+g_m\left|\sum_{a=0}^3P_{a,m}\right|^2\Big\}\Bigg]
\prod_{a=0}^3dU_a.
\end{split}
}
\tag{9}
\]
The color index is cyclic and \(P_{a,m}=\operatorname{Tr}U_a^m\). A direct derivation uses four scalar Cauchy determinants in the canonical trace; their Vandermonde factors join into the four Haar measures. All scalar denominators are away from zero on these unitary contours at strict \(|x|<1\). The normalization is fixed by the pure-scalar value \((X;X)_n^{-1}\).

Thus (9) is an actual all-contact integral. It is not a determinant approximation, an independently averaged replica product, or an assigned quartet packet.

In each mode the coefficient matrix is
\[
B_m=x^mS+g_mJ,
\tag{10}
\]
where \(S\) cycles four colors and \(J\) is the all-ones matrix. Its Hermitian part has common-color eigenvalue
\[
\mu_m=\operatorname{Re}x^m+4\operatorname{Re}g_m
\]
and three other eigenvalues \(\operatorname{Re}(x^m\omega)\), \(\omega\in\{i,-1,-i\}\). Every color and mode except the common first color has upper eigenvalue at most \(r^{m/2}<1\). In particular,
\[
\mu_2=4\operatorname{Re}f_2+3r^2\le-5/3.
\tag{11}
\]
These bounds retain the complete higher bath and its soft scalar colors.

The matrix-valued character estimate is
\[
\int_{U(n)^4}
e^{\sum_m\mathbf P_m^*R_m\mathbf P_m/m}dU^4
\le\prod_m\det(I-R_m)^{-1}
\qquad(0\le R_m<I).
\tag{12}
\]
It follows by a four-component Gaussian linearization and the complete Haar Cauchy bound in each color. Set the common first and second comparison eigenvalues to \(1-n^{-2}\), keeping every other positive eigenvalue. Their full product costs at most \(n^4e^{4\pi^2/(3\delta)}\).

For
\[
u=\frac{|\sum_aP_{a,1}|}{4n},
\]
the moment relation for all \(4n\) unitary eigenvalues gives
\[
\frac{|\sum_aP_{a,2}|}{4n}\ge(2u^2-1)_+.
\]
After the comparison in (12), the complete remaining energy is bounded by
\[
4cu^2-\frac{16}{3}(2u^2-1)_+^2,
\qquad c=4\operatorname{Re}g_1-1.
\tag{13}
\]
Its maximum is \(2c+3c^2/16\) for the two physical source caps. This proves
\[
\boxed{
|\mathfrak A_n^{(4)}|
\le e^6n^4\exp\left[\frac{4\pi^2}{3\delta}+C_tn^2\right],
\qquad
C_{1/4}=\frac{18163}{1600},\quad
C_{2/9}=\frac{2073603}{250000}.
}
\tag{14}
\]
Since the reference (4) is bounded, the same upper quadratic cap holds for the actual \(\mathfrak E_n\). Every hole order, field, scalar color, and canonical rank is included. The constants are conservative upper caps, not evaluated signed rates. In particular, no zero-pressure assertion follows from (14).

## One-rank projection

The [correlated-rank companion](native-correlated-rank.md) retains the original single rank instead of taking a fourth root after averaging. Its exact positive comparison quantity is
\[
\mathcal T_N=(X;X)_NX^{-N(N-1)/2}
\int\left\|\bigwedge^N(K_Z^4)\right\|_1d\gamma.
\tag{15}
\]
This is the same weighted four-step operator as (3), now with its positive trace norm. Its full Gaussian integral is finite at each rank.

For \(0<q<1\), interpolation between the canonical \(\ell^q\) and \(\ell^4\) eigenvalue sums gives
\[
\int|e_N(K_Z)|d\gamma
\le
\left[e_N(D_{r^{q/2}})\int e^{qN B(Z)}d\gamma\right]^{3/(4-q)}
\left[\int\|\bigwedge^N(K_Z^4)\|_1d\gamma\right]^{(1-q)/(4-q)},
\tag{16}
\]
where \(B(Z)=2\sum_m\sqrt{|g_m|/m}|Z_m|\). No Hardy-level cutoff remains. Taking \(q=\sqrt{\delta_N}\), the first bracket and all normalizations left after (5) and (15) have logarithm \(o(N^2)\). Hence
\[
\boxed{
\frac1{N^2}\log(1+|I_N|)
\le\left(\frac14+o(1)\right)
\frac1{N^2}\log(1+\mathcal T_N)+o(1).
}
\tag{17}
\]
This is a whole-current bound through every rank and field. The signed cap (14) does not estimate the norm in (15), so it cannot be substituted into (17). The exact correlated quantity still required by this norm route is now specified.

## Exact reflected wall

The same companion gives a different exact route that keeps one original rank throughout. Put
\[
R_N=(x;x)_N\int_{U(N)}
e^{\sum_mx^m|P_m|^2/m}
e^{\sum_mg_m|P_m|^2/m}dU,
\qquad I_N=\frac{e^{-G}}{D_N}R_N,
\quad D_N=\prod_{j=2}^N(1-x^j).
\tag{18}
\]
Define the reflected source and its actual rank multiplier by
\[
\zeta_m=-\frac{4h_m}{1-4h_m},\qquad
C_m(U)=\frac{1-x^m}{4m}|P_m|^2,
\]
\[
\mathcal D_{N,\mathbf k}(x)=
(x;x)_N\int_{U(N)}e^{\sum_mx^m|P_m|^2/m}
\prod_mL_{k_m}(C_m(U))\,dU,
\tag{19}
\]
where \(L_k\) is the ordinary Laguerre polynomial and \(\mathbf k\) is finitely supported. The full scalar measure and original gauge rank are inside \(\mathcal D_{N,\mathbf k}\).

The generating identity
\[
e^{bC}=(1-b)^{-1}
\sum_{k\ge0}\left(\frac b{b-1}\right)^kL_k(C)
\]
gives the exact full-source equality
\[
\boxed{
R_N=Z_4\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\mathcal D_{N,\mathbf k}(x),
\qquad Z_4=\prod_m(1-4h_m)^{-1}.
}
\tag{20}
\]
No correlated fourth root appears. The rank coefficient was already fixed in the unitary integral before this reflection.

The physical sources satisfy \(\sup_m|\zeta_m|<1\) uniformly for sufficiently small \(\delta\), with geometric decay in \(m\). For the first mode this follows from \(\operatorname{Re}h_1^{(0)}<1/10\), and the exact equivalence
\[
\left|\frac{4h_m}{1-4h_m}\right|<1
\quad\Longleftrightarrow\quad\operatorname{Re}h_m<1/8.
\]
The second mode has negative real part; the higher modes have a complete geometric bound.

The whole weighted series in (20) is absolutely convergent at each original rank. More precisely, put \(\rho_m=\sqrt{|\zeta_m|}\) and
\[
\Lambda_t(r)=\sum_{m\ge1}
\frac{|1-x^m|}{4m}\frac{\rho_m}{1-\rho_m}.
\]
The companion proves
\[
\boxed{
\sum_{\mathbf k}|\boldsymbol\zeta^{\mathbf k}
\mathcal D_{N,\mathbf k}|
\le\frac{|(x;x)_N|}{(r;r)_N}
\prod_m(1-\rho_m)^{-2}
e^{N^2\Lambda_t(r)}.
}
\tag{21}
\]
The products and \(\Lambda_t(r)\) are uniformly finite near the physical root. This proves the full finite-rank identity with every source mode and every reflected degree; it permits a quadratic wall cost and is not a zero-pressure estimate.

The exact renormalized original current also has a single-rank formula. Write \(B_h=\prod_m(1-h_m)^{-1}\) and retain the complete subtraction
\(U_N=I_N-e^{-G}B_h/D_N\). Since
\[
Z_4\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
(3/4)^{\sum_mk_m}=B_h,
\]
equation (20) gives
\[
\boxed{
U_N=\frac{e^{-G}Z_4}{D_N}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\left[\mathcal D_{N,\mathbf k}(x)-(3/4)^{\sum_mk_m}\right].
}
\tag{22}
\]
The subtraction is completed algebraically, not by an exchange of a fixed-degree limit with the whole sum. On the present slow radius, fixed-degree multipliers approach the displayed stable values when \(N\delta_N\to\infty\). That limit is not imported at a different regulator where \(x^N\) stays oscillatory. Equation (22) itself remains an exact fixed-rank identity wherever the full weighted series converges.

## The reflected wall is not a contraction

The obstruction to using a small dual source is now explicit in the actual wall. At every fixed original rank \(N\ge2\) and every strict native \(x=ir\),
\[
\boxed{\sup_{k\ge0}|\mathcal D_{N,(k,0,\ldots)}(x)|=\infty.}
\tag{23}
\]
This statement does not say that (20) diverges; (21) proves its weighted convergence. It excludes carrying an orthogonal-wall norm bound through the reflection unchanged.

For a direct proof, set \(c=(1-x)/4\) and
\[
F_N(b)=(x;x)_N\int_{U(N)}
e^{\sum_mx^m|P_m|^2/m}e^{bc|P_1|^2}dU.
\]
The multiplier generating function is exactly
\[
\sum_{k\ge0}\mathcal D_{N,(k)}\zeta^k
=(1-\zeta)^{-1}F_N(\zeta/(\zeta-1)).
\tag{24}
\]
Choose \(b_T=T(-1+ia)\) with \(a>1/r\), and \(\zeta_T=b_T/(b_T-1)\). Then \(|\zeta_T|<1\), \(1-|\zeta_T|\asymp T^{-1}\), and \(\operatorname{Re}(b_Tc)=(ar-1)T/4>0\). At fixed rank, the full central-set Laplace calculation gives
\[
F_N(b_T)=\mathcal C_N(x)(b_Tc)^{-(N^2-1)/2}
e^{b_TcN^2}\{1+O(T^{-1})\},\qquad\mathcal C_N(x)\ne0.
\tag{25}
\]
The entire scalar source is analytic at that central set and equals \((1-x)^{-N^2}\), so no mode truncation is used. The Haar Gaussian integral supplies the displayed power and a nonzero coefficient. If the coefficients in (24) were bounded, its modulus would grow at most as \(O(T)\), contradicting (25). This proves (23). It is a fixed-rank wall statement, not a large-rank native saddle evaluation.

There is nevertheless a genuinely contractive dual coherent operator: the contact tilt produces the four-slot rank-one matrices
\[
M_m=\frac{h_m}{1-A_m}a_mb_m^{\mathsf T},\quad
a_m=(1,x^{-m},x^{-2m},x^{-3m}),\quad
b_m=(1,x^m,x^{2m},x^{3m}),
\]
whose second-quantized full tensor product has bounded trace norm on the physical family. The companion proves this complete Gaussian norm. It applies to bounded contractions only after an exact representation with those contractions has been obtained.

The actual four-wall model has (10), whose common first eigenvalue is \(x+4g_1\) with real part greater than four. Its unmodified bosonic operator is not trace class. The reflected wall (19), (23) shows concretely where a dual transformation can lose contractivity. A small dual activity or stable Gaussian precision therefore does not estimate the actual wall contribution in (22), the weighted correction in (8), or the norm in (15).

## Complete contact comparison

The constructive route now gives a stronger exact cycle interface than the earlier positive endpoint cap. The [weighted mixed-current theorem](large-singleton-resummation.md), equations (25a)–(25e), absorbs the complete higher physical bath into the scalar Dirichlet energy on the shrinking prefix graph. After every Gaussian field is completed with its sign, the entire reflected endpoint, summed over all occupations and all Poisson degrees, has zero added-one quadratic pressure. The theorem is uniform on both quarter-root arcs and the full transverse phase torus at \(t\le1/4\).

In particular the native physical index has the exact decomposition
\[
\boxed{
I_N=S_N^{\rm all}+E_N^{\rm end},
\qquad \log(1+|E_N^{\rm end}|)=o(N^2).
}
\tag{26}
\]
The saddle \(S_N^{\rm all}\) retains every prefix occupation, scalar contact, and endpoint prescription. Its first-mode factor is
\[
\mathbf1_{\{\operatorname{Re}w>0\}}\sqrt\pi w e^{w^2/4},
\qquad w=\sqrt{g_1}(P_1+P_{-1}),
\]
on the actual complex string alphabet. It is not replaced by an isolated residue or by \(e^{g_1P_1P_{-1}}\).

Equation (26), the already completed original-gauge reassembly, and the exact single-rank subtraction in (22) relate three representations of the same remaining pressure: the original trace-band/odd-wedge gauge current, the full Laguerre wall difference, and this all-occupation unfiltered contact saddle. Their lower and upper added-one native slice pressures agree after the original subquadratic normalizations. No hard gauge, radial, or wedge mask is transported through the graph to obtain this comparison.

This zero-error statement applies to the full saddle \(S_N^{\rm all}\). Restricting it to \(n_1>N/12\) and the middle Poisson packet retains the separate positive occupation and degree error caps; those subtractions are not promoted to zero pressure. No conclusion is made about a complementary scalar phase outside the proved quarter-root arcs.

## Remaining estimate

The new complete bound (14) concerns the actual weighted canonical correction. Equations (8) and (9) preserve all contacts and give two concrete ways to seek a sharper signed estimate. The one-rank bound (17) retains the correct positive correlated operator rather than replacing it by a separately averaged fourth-power trace.

The full native signed pressure remains unknown. Neither the contact determinant, the bounded canonical reference, the all-hole upper cap, nor a small dual activity licenses replacing the rank walls. The full all-occupation saddle now has the exact zero-error comparison (26), while the selected large-singleton/middle-packet current retains its stated additional complements. The signed rate of these remaining complete currents is not evaluated.

No new original-index pressure, four-charge coefficient-window rate, equality region, or counterexample is obtained in this record.
