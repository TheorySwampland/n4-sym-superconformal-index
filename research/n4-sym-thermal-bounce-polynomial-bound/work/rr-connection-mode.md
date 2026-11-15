# Ramond same-chirality connection mode

**Completed restricted Ward test:** [rr-analytic-preimage-ward.md](rr-analytic-preimage-ward.md) computes the analytic ghost cancellation in the full metric/preimage pairing. This closes that specific test while preserving the nonzero isolated matter defect below. The actual quadratic-source/shifted-field reconstruction is still required.

**Subsequent picture reconstruction:** [rr-picture-relocation.md](rr-picture-relocation.md) retains the nonzero Ramond radial/Jordan $\gamma_0B$ ghost term. [rr-preimage-gauge-lift.md](rr-preimage-gauge-lift.md) now constructs an allowed full BRST lift for the on-shell positive-mode-constrained subclass of preimage variations. The arbitrary matter shift considered below remains more general. The resulting restricted Ward identity is a test on the complete metric source; it does not make this isolated connection component a physical mass.

The picture-zero metric connection has a level-preserving contribution that was omitted from the earlier zero-mode current reduction. In the canonical inverse-picture RR pairing, its full product-TT physical image is

\[
\boxed{\delta Y_R^{\rm connection}
=k\left[\frac{16}{9}|R\rangle+\frac{\sqrt{70}}{45}|W\rangle\right].}
\tag{1}
\]

The contribution comes from an $A\to B$ conversion within one Ramond chiral factor. Its complete oscillator output also contains temporal/gamma-trace auxiliary components and has a nonzero $G_0$ defect. Thus (1) is a newly calculated physical projection, not a complete BRST fluctuation or an independent physical mass correction.

This result supersedes the claim that all level-preserving connection terms had already reduced to $HJJ$. The previously calculated $HJJ$ matrix entries remain entries of that separate term; they do not include (1).

## Exact mode coefficient

Use the metric vertex and mass-shell normalization in [konishi-background-insertion.md](konishi-background-insertion.md). After multiplication by $4/\alpha'^2$, its left connection term is

\[
-\frac2{\alpha'}H_{PQMN}Y^Q:\psi^P\psi^M:\bar\partial X^N.
\tag{2}
\]

Select the zero mode $\bar\partial X^N=-i\alpha'p^N/2$ and the left-chiral part of $Y$,

\[
Y_L^Q=i\sqrt{\frac{\alpha'}2}\sum_{n\ne0}\frac{\alpha_n^Q}{n},
\qquad J_F^{PM}(1)=\sum_nJ_n^{PM}.
\tag{3}
\]

The level-preserving product pairs $\alpha_n$ with $J_{-n}$. On the first massive Ramond level only $n=\pm1$ survives. The resulting operator on one chiral factor is

\[
\boxed{\mathsf U_{\rm sc}
=-\sqrt{\frac{\alpha'}2}\,p^N H_{PQMN}
\left(\alpha_1^QJ_{-1}^{PM}-\alpha_{-1}^QJ_1^{PM}\right).}
\tag{4}
\]

The right connection term gives the same expression on the right factor after using symmetry of the metric indices. The total addition is their sum. There is no factor two inside either chiral term.

In particular, a nonzero fermionic-current mode does not necessarily leave the projected level: the bosonic $Y$ mode on the **same** chirality compensates its level change, while the opposite momentum zero mode preserves the other chiral level. Keeping only the opposite-chirality $Y$ contraction misses (4).

## Ramond oscillator action

Let

\[
A(v)=\alpha_{-1}^i|v_i\rangle,
\qquad B(w)=\psi_{-1}^M|w_M\rangle,
\qquad c=\frac{\sqrt{\alpha'}}2,
\qquad cm=1.
\tag{5}
\]

At rest $v_0=0$ and $\sum_i\Gamma^iv_i=0$. The current relations are

\[
J_{-1}^{PM}|v\rangle
=\frac1{\sqrt2}\left(\psi_{-1}^P\Gamma^M-\psi_{-1}^M\Gamma^P\right)|v\rangle,
\tag{6}
\]

\[
[J_1^{PM},\psi_{-1}^i]
=\frac1{\sqrt2}\left(\eta^{Mi}\Gamma^P-\eta^{Pi}\Gamma^M\right).
\tag{7}
\]

Equation (6) follows from the two terms with one Ramond zero mode, using $\psi_0^M=\Gamma^M/\sqrt2$. Equations (4), (6) and (7) fix the coefficient and sign of the conversion without a field-normalization guess.

For the diagonal TT backgrounds at massive rest, define

\[
d_i=H_{0ii0}-H_{ii00},\qquad (Dv)_i=d_iv_i.
\tag{8}
\]

The analytic image ket is $U(v)=G_0B(v)=A(v)+B(\Gamma^0v)$, because $\slashed p=-m\Gamma^0$. Direct evaluation of (4) gives

\[
\begin{aligned}
\mathsf U_{\rm sc}A(v)
&=B_{\rm spatial}(\Gamma^0Dv)+B_0(b_0),\\
b_0&=-\sum_i d_i\Gamma^iv_i,\\
\mathsf U_{\rm sc}B(\Gamma^0v)
&=-A(Dv).
\end{aligned}
\tag{9}
\]

The $A\to B$ sign is positive relative to the $B$ component already present in $U$. The $B\to A$ term has the opposite sign. The latter does not pair with the inverse-picture $B$ dual, but it must be retained in the full oscillator source.

## Canonical physical projection

The rest inverse-picture pairing selects the $B$ output. Its Dirac intertwiner maps $B(\Gamma^0Dv)$ to $Dv$ in the physical transverse coefficient space. The temporal component in (9) is outside that rest transverse space. The final physical one-chiral operator is consequently

\[
PDP,
\qquad P_{ij}=\delta_{ij}-\frac19\gamma_i\gamma_j,
\tag{10}
\]

where no physical projector was inserted before the mode conversion. The closed RR source is the sum of the two such chiral actions.

The unit reflected scalar has an isotropic one-chiral vector marginal. Its new diagonal entry is

\[
\boxed{\langle\widetilde R,\delta Y_R^{\rm connection}\rangle
=\frac29\sum_{i=1}^9d_i.}
\tag{11}
\]

For a TT Hessian, transversality gives $\sum_iH_{0ii0}=H_{0000}$, while $R_{00}=(H_{0000}-\sum_iH_{ii00})/2$. Hence (11) is $4R_{00}/9$ in this rest compression. It vanishes for the mixed TT background, whose $R_{00}=0$, but not for the full product background.

## Product-TT channel

For the product representative,

\[
d_i=\frac{k}{10}(9+j_i),\qquad j_i=(1_4,-1_5).
\tag{12}
\]

Thus $d_i=k$ on the four AdS spatial indices and $d_i=4k/5$ on the five sphere indices. The sum in (11) is $8k$, proving the scalar coefficient $16k/9$.

The [subgroup projectors](rr-subgroup-decomposition.md) also determine the full invariant image. On the $A$ chiral sector the vector index is wholly AdS, while on the $S$ sector it is wholly sphere. In the remaining gamma-traceless spinor sector, write $v_a=u\gamma_a\chi$ and $v_s=v\gamma_s\chi$. The condition $4u+5v=0$ gives AdS and sphere norm fractions $5/9$ and $4/9$. Therefore the one-chiral multipliers of (10) are

\[
\left(k,\frac45k,\frac{41}{45}k\right)_{A,S,0}.
\tag{13}
\]

Adding the two chiral actions yields

\[
\delta Y_R^{\rm connection}/k
=\left(2E_A+\frac85E_S+\frac{82}{45}E_0\right)R.
\tag{14}
\]

Using $\sqrt{70}W=(10E_A-8E_S+2E_0)R$ reduces (14) to (1). For either self-null representative, $d_i=\mu^2$ on its eight transverse indices and zero on the ninth, so (11) gives $16\mu^2/9$. The scalar sum of the two null pieces agrees with $16k/9$ when $\mu^2=k/2$.

## Explicit constraint defect

The additional source is not by itself another physical $G_0$ image. At $cm=1$ the unprojected zero-mode actions are

\[
G_0A(v)=-A(\Gamma^0v)+B(v),
\qquad
G_0B(w)=A(w)+B(\Gamma^0w).
\tag{15}
\]

Applying them to (9) gives

\[
\boxed{
G_0\mathsf U_{\rm sc}U(v)
=2\left[A(\Gamma^0Dv)-B(Dv)\right]
+A_0(b_0)+B_0(\Gamma^0b_0).}
\tag{16}
\]

This is nonzero for generic physical $v$ in the product background. In particular, even an isotropic nonzero $D$ has the first two terms, although its $b_0$ vanishes. The opposite signs of the $A$ and $B$ pieces are essential to this conclusion.

Equation (16) identifies part of the auxiliary reconstruction that the old physical compression had not tested. It does not require this metric term to be separately BRST closed: the NSNS background is itself sourced at quadratic RR order, and the completed fluctuation equation contains additional RR and ghost/descendant contributions. Those terms must be combined in the compatible picture representative. Dropping the defect after recording only $PDP$ would not complete that calculation.

## Matter preimage ambiguity and its qualification

The defect also has a precise interpretation at the level of the matter image map. On the unrestricted first-level $A\oplus B$ coefficient space at rest,

\[
G_0=\begin{pmatrix}-\Gamma^0&1\\1&\Gamma^0\end{pmatrix},
\qquad (\Gamma^0)^2=-1,
\qquad G_0^2=0.
\tag{17}
\]

Both its kernel and its image consist of pairs $(v,\Gamma^0v)$. In particular, a change of preimage $B\mapsto B+G_0\chi$ leaves $U=G_0B$ unchanged. It need not stay within the chosen pure-$B$ preimage section.

For the graded matter BPZ form $\beta$, keep the adjoint convention explicit. One compatible Ramond branch for inversion is

\[
\operatorname{bpz}(G_r)=e^{i\pi(r+3/2)}G_{-r},
\qquad \operatorname{bpz}(G_0)=-iG_0.
\tag{18}
\]

Using the graded transpose rule then gives

\[
\boxed{\beta(B+G_0\chi,S)-\beta(B,S)
=-i(-1)^{|\chi|}\beta(\chi,G_0S).}
\tag{19}
\]

Choosing the other Ramond spin branch changes the nonzero phase in (18)–(19), not the condition for the variation to vanish. Equivalently one may define the BPZ adjoint without choosing a branch and write the right side as $(-1)^{|\chi|}\beta(\chi,G_0^{\rm bpz}S)$. The half-integer matter BPZ phase is accompanied by ghost/picture factors in the full kinetic pairing; it is not an extra phase to insert into the already normalized real coefficient (1).

Since the ambient matter pairing is nondegenerate, the nonzero defect (16) implies that some matter-level $\chi$ makes (19) nonzero. Thus this isolated source does not define a pairing on the quotient of preimages by the kernel of the matter image map. In particular, the number $16/9$ is the component in the specified inverse-picture representative, not a demonstrated cohomology-invariant interaction coefficient.

There is an essential limitation to this conclusion. The full SFT map is $\mathcal X_0$ on each Ramond chirality, not the matter operator $G_0$ alone. Its ghost terms, picture assignment, small-Hilbert-space restriction and gauge constraints must be retained. The arbitrary shift $G_0\chi$ in (19) is not automatically an allowed variation of that full complex. The subsequent [restricted lift](rr-preimage-gauge-lift.md) proves such a lift for on-shell $\chi$ satisfying the stated positive-mode constraints, while retaining the picture, small-Hilbert, GSO and semi-relative conditions. Equation (19) therefore diagnoses the matter-level representative dependence and the missing closure test; it does not assert a full-SFT gauge ambiguity of a completed observable. Establishing the latter requires the completed RR-squared/metric/ghost source and an admissible full-picture variation.

## Reproduction and affected result

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-connection-mode.py`. The new exact coefficient calculation projects the same-chirality source only at its endpoints and verifies its full matrix equality

\[
\texttt{source405}=720\,T+9\,W_{70},
\]

where $T$ represents $R$ and $W_{70}$ represents $\sqrt{70}W$ in the common integer scaling. It obtains scalar $16/9$ and closed channel multipliers $2,8/5,82/45$. The command exits with code zero; no earlier background or four-point calculation is rerun.

The missing mode term changes the completeness claim and numerical subtotal of the former RR raw metric source. It does not invalidate the separately computed zero-mode current, frame, cubic, or four-point entries. Those remain usable with (1) added and with the unprojected defect (16) retained. No shifted scalar mass is inferred from this new projection.
