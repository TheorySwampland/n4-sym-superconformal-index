# Supported coefficient transport and ordinary pencil restriction

Date: 2026-10-22. The physical coefficient cocycle has a regular local primitive at every finite-target point outside the physical Bethe fiber, including simultaneous root collision and chiral contact. The primitive uses one original equation that is a unit. Its complementary target transform is covered by the one-index case of the existing contact estimate. This is stronger than regularity of the transported source alone.

A complete supported class on the coefficient resolution has an exact route to the ordinary coefficient Koszul complex: supported excision, proper canonical trace, and then derived restriction. This route does not require identifying the ordinary pencil thickening with a thickening of the resolved physical pencil. Once the supported class has been supplied, the scalar-representative theorem of batch 23 applies through ordinary normal order \(2N-5\).

The local primitive proved here does not yet supply the coherent higher overlap primitives needed to localize the entire transported class on the physical fiber. That remaining issue is explicit: two local choices of unit physical equation require a two-index primitive, and the existing contact bound does not control two selected indices in the same contact component. No selected-group collar, normal multiplicity, or norm bound is obtained. The deductions await independent review.

## Complex and canonical line

Use the full rank-\(N\) coefficient construction of [the theta source class](finite-beta-theta-coefficient-source-class.md). Put

$$
\mathcal B=\mathbb P(V_1),\qquad d=N-1,\qquad
\mathcal E=\det\mathcal C_*\otimes K(\sigma_*),
$$
$$
\mathcal P_{\mathcal B}=K_{\mathcal B}\otimes\mathcal E,
\qquad
\mathcal S=K_{\mathcal B}\otimes\det\mathcal C_*
\simeq\mathcal O(4N-3).
\tag{1}
$$

The Koszul complex has generators in degree \(-1\), so \(\mathcal E\) and \(\mathcal P_{\mathcal B}\) are bounded complexes of locally free sheaves. Let \(\pi:Y\to\mathcal B\) be a proper smooth common coefficient resolution, and let \(Y_U\) denote its finite-target region over a sufficiently small target neighborhood of \(\mathbf1\). If ordered roots are retained on an intermediate finite cover, first use the inherited finite canonical trace; none of the following steps changes the Weyl or center normalization.

The complex used for canonical pushforward is

$$
\boxed{\mathcal A_Y=K_Y\otimes\pi^*\mathcal E.}
\tag{2}
$$

It is important to retain \(K_Y\) in (2). A coefficient-valued representative in \(\pi^*\mathcal P_{\mathcal B}\) maps into (2) by the natural differential map \(\pi^*K_{\mathcal B}\to K_Y\). This map includes the canonical discrepancy along a modification. The stronger coefficient regularity of the theta-source construction does not remove that map from the trace construction.

On the original resolved physical model, write

$$
f_i=1-A_i,\qquad Z=\{f_1=\cdots=f_d=0\}\subset Y_U.
\tag{3}
$$

On an ordered cover, (3) has its literal meaning; on the coefficient resolution, use its proper finite image together with the transported support data. The entire physical fiber is compact in a compact resolution of the target graph. This fact alone does not identify a separately chosen pencil with a complete physical group.

## One-index primitive at finite-target contact

Choose an adapted contact chart as in the theta-source construction. Locally flatten its physical period gauge to constants, chosen equal within every contact component. The resulting local physical cocycle is the holomorphic core \(\Omega\), with no positive Dolbeault component. The existing adapted gauge homotopy compares it to the original local complete cocycle and remains regular after coefficient transport.

Fix a point outside \(Z\). Some original equation \(f_i\) is a unit on a smaller chart. In the original Koszul complex,

$$
h_i=\Omega\,\frac{e_i}{f_i},\qquad
D h_i=\Omega,
\tag{4}
$$

where \(D=\bar\partial+(-1)^q\delta_f\). The coefficient in (4) is holomorphic because both \(\Omega\) and \(f_i^{-1}\) are holomorphic there.

Let \(\mathsf C\) denote the actual complementary target and coordinate transport of the theta-source construction, including its off-shell target matrix. Away from the collision and contact divisor, it is a chain map and hence

$$
D\bigl(\mathsf C h_i\bigr)=\mathsf C\Omega.
\tag{5}
$$

The substantive point is that \(\mathsf C h_i\) extends regularly through the finite-target contact locus. For any divisorial valuation there, use the notation of the coefficient-source contact estimate:

$$
\nu(\mathcal H_\chi)=-S_2,\qquad
\sum_j b_j=3S_2,\qquad
0\le b_j\le S_2,
\tag{6}
$$

where \(b_j=\nu(B_j)\). The complementary minor for (4) selects precisely one original equation index. The mixed-minor bound therefore gives

$$
\begin{aligned}
\nu\bigl(\text{transported coefficient of }h_i\bigr)
&\ge -S_2+\sum_j b_j-b_i-\max_j b_j\\
&=2S_2-b_i-\max_j b_j\ge0.
\end{aligned}
\tag{7}
$$

The factor \(f_i^{-1}\) is a unit and does not alter this estimate. Formula (33) of the theta-source construction already combines the mark denominator with the mixed determinant; there is no separate inverse mark factor to estimate. The root/evaluation ratio \(\Gamma_*\) is the extended holomorphic unit of that construction, and the remaining evaluation factors are forward evaluations. Thus (7) includes simultaneous root collision and chiral contact. It does not rely on a discrepancy gain from \(K_Y\).

The valuation argument applies to every prime divisor of the chosen smooth finite-target resolution. The transported coefficient is therefore holomorphic there, including at divisor intersections. Equation (5), first valid on the dense regular locus, extends as an identity of regular representatives. We have proved

$$
\boxed{
\text{At every finite-target point outside }Z,
\ \mathsf C\Omega\text{ has a regular local degree-}(-1)
\text{ primitive.}}
\tag{8}
$$

For descent at a collision, use an equivariant common resolution and the finite stabilizer of the actual resolved point. Let \(I\) be its orbit of the selected unit equation \(f_i\). The equations in this orbit have the same nonzero value at that resolved point. Therefore \(\sum_{i\in I}f_i\) is a unit on a smaller chart, and the local primitive can instead be chosen as

$$
h_I=\Omega\,
\frac{\sum_{i\in I}e_i}{\sum_{i\in I}f_i},
\qquad Dh_I=\Omega.
$$

Its equation direction is invariant under that stabilizer. Each summand still selects only one original index and satisfies (7), while the denominator is an invariant holomorphic unit. Use the translates of this chart for the other finite-cover branches. This supplies a permutation-compatible local cover before the inherited finite canonical trace, which commutes with \(D\). The conclusion therefore descends to the coefficient resolution without choosing a labeled root there or inserting a new stabilizer factorial. At mixed contact, particles whose roots coincide downstairs can have different resolved multiplier values; the averaging is over the stabilizer orbit of the resolved point, not over their entire coincident-root cluster.

Adding the already regular adapted gauge homotopy to the primitive in (8) gives a regular local primitive for the complete transported cocycle as well. The assertion is local; the choices of unit equation and period flattening have not yet been made coherently over the complement of \(Z\).

## Supported trace theorem

Suppose a complete supported class has been constructed:

$$
\widetilde\beta_Z\in
\mathbb H_Z^0(Y_U,\mathcal A_Y|_{Y_U}),
\tag{9}
$$

where \(Z\) is closed in \(Y\), lies inside \(Y_U\), and is proper over \(\mathcal B\). A specified relative class can be used instead if its boundary nullhomotopy is retained. A bare cocycle on \(Y_U\) is not the datum (9).

Supported excision first extends (9) to \(\mathbb H_Z^0(Y,\mathcal A_Y)\). Proper canonical trace then induces

$$
\boxed{
\operatorname{Tr}_\pi:
R\pi_*\bigl(K_Y\otimes\pi^*\mathcal E\bigr)
\longrightarrow K_{\mathcal B}\otimes\mathcal E.
}
\tag{10}
$$

Indeed, the perfect projection formula identifies the left side with \(R\pi_*K_Y\otimes^{\mathbf L}\mathcal E\), and the canonical trace \(R\pi_*K_Y\to K_{\mathcal B}\) gives (10). Neither an isomorphism \(R\pi_*K_Y\simeq K_{\mathcal B}\) nor a vanishing theorem for \(R^q\pi_*\mathcal O_Y\) is needed. The projection formula for a perfect factor is [Stacks Project, Lemma 21.50.1](https://stacks.math.columbia.edu/tag/0943).

Equivalently, represent the supported class by Dolbeault currents with support proper over \(\mathcal B\). Pushforward preserves the \((d,q)\) degree, commutes with \(\bar\partial\), and obeys the projection formula for the coefficient targets. It therefore gives a chain map to the current Dolbeault resolution of \(\mathcal P_{\mathcal B}\). This also explains why the result is an honest coherent hypercohomology class even when its convenient pushed representative is a current. The current pushforward and Dolbeault resolution used here are described in [Demailly, *Complex Analytic and Differential Geometry*, Chapter I §2 and Chapter IV §6](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).

Consequently (9) determines

$$
\beta_{\mathcal B}\in
\mathbb H^0\bigl(\mathcal B,\mathcal P_{\mathcal B}\bigr),
\tag{11}
$$

with the image support and its relative data retained if required. The trace is functorial under a further proper resolution. All finite quotient and center factors remain those of the original transported class.

## Ordinary thickening after trace

Let \(\mathscr L\subset\mathcal B\) be the literal full-rank pencil of [the batch-23 source interface](finite-beta-pencil-physical-source-interface-23.md), and let

$$
i_r:\mathscr L_r\hookrightarrow\mathcal B,\qquad
\mathscr L_r=(\mathscr L,\mathcal O_{\mathcal B}/\mathcal I^{r+1}).
\tag{12}
$$

Because \(\mathcal P_{\mathcal B}\) is locally free term by term,

$$
Li_r^*\mathcal P_{\mathcal B}
=\mathcal P_{\mathcal B}\otimes\mathcal O_{\mathscr L_r}.
\tag{13}
$$

Thus the coefficient class (11) has an ordinary derived restriction for every \(r\). Applying the already proved batch-23 vanishing gives

$$
\boxed{
0\le r\le2N-5
\ \Longrightarrow\
Li_r^*\beta_{\mathcal B}
\text{ has a representative in }
H^0(\mathscr L_r,\mathcal S|_{\mathscr L_r}).
}
\tag{14}
$$

This is restriction after proper trace. It does not pull back a singular current to the pencil, and it does not interchange trace with an ordinary fiber product. No flatness or Tor-independence assumption is required for (13). In particular, (14) requires no isomorphism between an ordinary coefficient thickening and a finite-target thickening on \(Y\).

Such thickenings can differ even in the simplest modification. In a blowup chart \(\pi(x,t)=(x,y=xt)\), the strict transform of the line \(y=x\) has ideal \((t-1)\), whereas its ordinary inverse image has ideal \((x(t-1))\). The latter also contains the exceptional divisor. The procedure (9)–(14) preserves the full class before taking its ordinary restriction and makes no assertion that these two inverse-image objects agree.

Neither (10) nor (14) bounds an operator norm. A representative obtained by supported cutoff and a scalar representative obtained by the batch-23 edge map may have large norms.

## Whole-fiber localization and higher overlap

On the original finite-target model, the entire compact physical fiber does admit the usual Koszul localization. Off \(Z\), choose a smooth contraction \(H_f\) of \(K(f)\). For the original complete cocycle \(\alpha\),

$$
D(H_f\alpha)=\alpha\qquad\text{on }Y_U\setminus Z.
\tag{15}
$$

If \(\mathsf C H_f\alpha\), with its coherent overlap data, were a regular primitive of the transported class there, a cutoff \(\chi\) equal to one near the entire compact \(Z\) and supported inside \(Y_U\) would give

$$
\beta_c=
\beta-D\bigl[(1-\chi)\mathsf C H_f\alpha\bigr].
\tag{16}
$$

This is then supported inside \(Y_U\), extends by zero, and supplies (9). The construction concerns the entire physical fiber and needs no collar isolating a selected pencil. It supplies no bound for the cutoff derivatives or the contraction.

The local theorem (8) settles the first primitive in this construction at every finite-target point. It does not settle the following overlap step. If both \(f_i\) and \(f_j\) are units, the difference of their original primitives is filled by

$$
\delta_f\!\left(\Omega\frac{e_i\wedge e_j}{f_if_j}\right)
=\Omega\left(\frac{e_j}{f_j}-\frac{e_i}{f_i}\right).
\tag{17}
$$

After complementary transport, the available valuation bound for this two-index primitive is

$$
2S_2-b_i-b_j-\max_\ell b_\ell.
\tag{18}
$$

If \(i\) and \(j\) belong to different contact components, the componentwise circulation estimate still makes (18) nonnegative. If they belong to the same component, that conclusion no longer follows. A smooth global contraction generally produces this case and higher exterior degrees. Thus (7) cannot simply be reapplied to \(\mathsf C H_f\alpha\).

For a cover of \(Y_U\setminus Z\), choose the regular local primitives supplied by (8). Their differences are closed elements in degree \(-1\); constructing coherent degree-\(-2\) fillers and then higher fillers is exactly the remaining problem. Local exactness of a hypercohomology representative does not by itself construct a global nullhomotopy.

The support triangle makes the distinction precise:

$$
R\Gamma_Z(Y_U,\mathcal A_Y)
\longrightarrow R\Gamma(Y_U,\mathcal A_Y)
\longrightarrow R\Gamma(Y_U\setminus Z,\mathcal A_Y)
\xrightarrow{+1}.
\tag{19}
$$

A supported lift exists precisely when the class restricts to zero in the degree-zero hypercohomology group on the complement; choosing its nullhomotopy supplies the support datum. The obstruction is global hypercohomology on the complement, including its negative Koszul terms, rather than failure of the local primitive (8). This is the standard [cohomology-with-support triangle](https://stacks.math.columbia.edu/tag/0A39).

## Why source extension alone is insufficient

A small algebraic example explains the need to track primitives. On a smooth \((x,y)\)-chart take

$$
f=(1,x^2),\qquad
A=\operatorname{diag}(x,x^{-1}),\qquad
g=Af=(x,x),\qquad
\Omega=dx\wedge dy.
\tag{20}
$$

The physical complex \(K(f)\) is contractible. On \(x\ne0\), complementary transport has degree-zero factor \(\det A=1\), so the transported scalar source is \(\Omega\), which extends regularly across \(x=0\). Its class in \(K_Y\otimes H^0K(g)=K_Y\otimes\mathcal O/(x)\) is nevertheless nonzero. The transported primitive is \(\Omega e_1/x\), which has a pole.

This is not a counterexample to the actual one-index lemma: (7) excludes precisely that pole in the physical model. It shows why regular extension of a cocycle, without corresponding control of its homotopy, cannot establish supported transport. The new physical result here removes this first local obstruction. Coherent higher overlap control remains the step needed to apply the supported trace theorem to the entire physical coefficient class without an additional support hypothesis.
