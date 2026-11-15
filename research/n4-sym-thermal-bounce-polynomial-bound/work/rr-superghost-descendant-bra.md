# Superghost-descendant bra at infinity

For four Ramond picture-$-1/2$ insertions at $(y,1,z,0)$, replacing the bra superghost primary by its correctly transported $\partial\phi$ descendant gives the exact chiral factor

\[
\boxed{-\frac{1+z}{2}.}
\tag{1}
\]

With that replacement on both chiral sides, the closed factor is $|1+z|^2/4$. The bra is nonprimary. Its BPZ compensator and local-coordinate second jet must be retained; simply multiplying the finite-position correlator by a primary power at infinity gives an incorrect divergent result.

## Normal ordering and transformation

Use $\phi(u)\phi(v)\sim-\log(u-v)$ and the superghost background charge $Q=2$. Define

\[
V_a=e^{a\phi},\qquad
J_a=:\partial\phi e^{a\phi}:=\frac1a\partial V_a,
\qquad h_a=-\frac12a(a+2).
\tag{2}
\]

The derivative identity is an operator identity with the same normal ordering; it includes the self-contraction subtraction. For $a=-1/2$,

\[
h_a=\frac38,\qquad J_a=-2\partial V_a.
\]

Under a local map $u=f(w)$, differentiating the primary transformation of $V_a$ gives

\[
\boxed{J_a(w)
=(f')^{h_a+1}\left[J_a(u)
+\frac{h_a}{a}\frac{f''}{(f')^2}V_a(u)\right].}
\tag{3}
\]

For the picture-$-1/2$ descendant, $h_a/a=-3/4$. Equation (3) is the appropriate nonprimary transformation; it is not a transformation law for $\partial\phi$ as a free scalar without background charge.

Take the specified infinity chart $u=1/w$, so $f'=-u^2$ and $f''/(f')^2=2/u$. The bracket in (3) becomes

\[
\boxed{J_{-1/2}(u)-\frac{3}{2u}V_{-1/2}(u).}
\tag{4}
\]

This is the BPZ compensator in this chart. The relative Jacobian between descendant and primary is $f'=-u^2$; its minus sign must be retained with the chosen inversion convention.

## Exact four-superghost factor

Let

\[
G(y;z)=\langle V_{-1/2}(y)V_{-1/2}(1)V_{-1/2}(z)V_{-1/2}(0)\rangle.
\]

The total charge is $-2$, as required on the sphere. Direct normal ordering gives

\[
\frac{\langle J_{-1/2}(y)V_{-1/2}(1)V_{-1/2}(z)V_{-1/2}(0)\rangle}{G(y;z)}
=\frac12\left(\frac1{y-1}+\frac1{y-z}+\frac1y\right).
\tag{5}
\]

Equivalently, (5) follows from $(1/a)\partial_y\log G$; the own-insertion contraction is already excluded by the normal ordering in (2). Its expansion is

\[
\frac{3}{2y}+\frac{1+z}{2y^2}+O(y^{-3}).
\]

Using (4) and the relative Jacobian gives

\[
\begin{aligned}
\lim_{y\to\infty}(-y^2)
\left[\frac12\left(\frac1{y-1}+\frac1{y-z}+\frac1y\right)-\frac3{2y}\right]
=-\frac{1+z}{2},
\end{aligned}
\tag{6}
\]

which proves (1). The bra factor on the right chiral side is $-(1+\bar z)/2$. The two signs multiply to a positive closed factor. This calculation does not insert a picture-changing operator: $\partial\phi$ leaves the superghost charge unchanged, and four picture-$-1/2$ legs already have total picture $-2$ in each chirality.

## Local-coordinate dependence of the full test state

The complete chiral test operator is

\[
\mathcal T=cJ_{-1/2}S_{\rm ground}e^{ipX},
\qquad
\mathcal U=cV_{-1/2}S_{\rm ground}e^{ipX}.
\tag{7}
\]

At first-massive shell offset $\ell=1+\alpha'p^2/4$, their weights are $\ell$ and $\ell-1$. For two puncture coordinates related by $w=g(\widehat w)$, the exact transformed insertion at the puncture is

\[
\boxed{
\mathcal T_{\widehat w}
=(g'(0))^{\ell}\left[
\mathcal T_w-\frac34\frac{g''(0)}{(g'(0))^2}\mathcal U_w
\right].}
\tag{8}
\]

The other factors in (7) are primary and independent of the $\phi$ system; hence the inhomogeneous term comes only from (3). On shell, a pure linear rescaling leaves $\mathcal T$ unchanged, but a nonzero quadratic coordinate jet mixes it with the lower-weight test $\mathcal U$.

For example, write a general infinity chart as

\[
u=\frac a{\widehat w}+b+O(\widehat w),\qquad a\ne0.
\]

Relative to the standard $w=1/u$ chart, $g'(0)=1/a$ and $g''(0)/(g'(0))^2=-2b$. Thus on shell

\[
\boxed{\mathcal T_{\widehat w}=\mathcal T_w+\frac{3b}{2}\mathcal U_w.}
\tag{9}
\]

The full on-shell operator has weight zero; the dependence on the leading scale $a$ cancels after all sectors are included. Its superghost factor alone, relative to the primary superghost in the same chart, instead reads $-(1+z-3b)/(2a)$. These statements are consistent because the lower full operator $\mathcal U$ has weight $-1$.

Consequently a component amplitude tested by (7) is not invariant under arbitrary puncture-coordinate changes by itself. A complete source reconstruction must transport its companion lower-weight component according to (8). This nonprimary mixing is separate from changing the radii of round plumbing cutoffs.

## Rational-kernel conversion

Suppose the remaining matter contraction, with ordinary four-primary superghost factors stripped in the same convention, has rational basis

\[
f(z)=(1,z^{-1},z^{-2},(z-1)^{-1}),
\qquad K_{\rm mat}=f(z)^{\mathsf T}Mf(\bar z).
\]

Multiplication by (1) on each side gives a finite basis conversion. Set

\[
g(z)=(z,1,z^{-1},z^{-2},(z-1)^{-1}),
\qquad
T=\begin{pmatrix}
1&0&0&0\\
1&1&0&1\\
0&1&1&0\\
0&0&1&0\\
0&0&0&2
\end{pmatrix}.
\tag{10}
\]

The identity $(1+z)f_j(z)=\sum_ig_i(z)T_{ij}$ gives

\[
\boxed{K_{\rm desc}=g(z)^{\mathsf T}\left(\frac14TMT^{\mathsf T}\right)g(\bar z).}
\tag{11}
\]

This formula is only a superghost conversion of a supplied matter kernel. It does not assume that every entry of the extended matrix survives the complete Clifford contraction.

## Round finite integral

For the standard measure $d^2z=2\,d\Re z\,d\Im z$ and the three-disc domain used in the preceding four-point notes, the general monomial-pole finite integral is

\[
\boxed{\operatorname{FP}\int\frac{z^n}{\bar z-1}d^2z
=-\frac{2\pi}{n+1},\qquad n\in\mathbb Z\setminus\{-1\}.}
\tag{12}
\]

For $n\geq0$, expand $(\bar z-1)^{-1}$ inside the unit circle: its matching angular mode is $-r^{2n}$. For $n\leq-2$, expand outside: its matching mode is $r^{2n}$. The elementary radial integrals give (12). At $n=-1$, the integral has an outer logarithm and zero round finite constant. The deleted disk about one has no finite contribution to these locally integrable cross terms.

All pure monomial products and the diagonal $|z-1|^{-2}$ term have zero finite constant after the required power/logarithmic subtraction. Thus for the extended coefficient matrix $N$ in (11),

\[
\boxed{\operatorname{FP}\int K_{\rm desc}d^2z
=\pi[-N_{04}-N_{40}-2(N_{14}+N_{41})+2(N_{34}+N_{43})].}
\tag{13}
\]

Here indices follow the order in (10). The new $z$-pole cross integral is $-\pi$; the previously used $1$-pole and $z^{-2}$-pole values are $-2\pi$ and $2\pi$. The local power and logarithmic residues still have to be extracted from the actual completed kernel, not inferred from its finite constant.

Equations (6), (8), (11) and (13) are exact normal-ordering, coordinate and integration identities. No previous source or Clifford check was rerun. An actual numerical source coefficient requires the independent matter contraction and the common external-state and flux normalization. In particular, this ghost-component pairing is not a physical four-point eigenvalue or a scalar mass.

## Lower test block for the calculated source

The independently calculated one-ket-current source supplies, in the basis $b=(z^{-1},z^{-2},(z-1)^{-1})$, the exact matrix

\[
N_3=\begin{pmatrix}-112&0&56\\0&-64&8\\56&8&-64\end{pmatrix}.
\tag{14}
\]

Its overall unit-$\Gamma^0A$ normalization is $1/\sqrt2$. Let $D$ denote the descendant test above and $G$ its lower primary companion $\mathcal U$. In the common basis $f=(1,z^{-1},z^{-2},(z-1)^{-1})$, their maps from $b$ are

\[
T_D=\begin{pmatrix}-1/2&0&-1/2\\-1/2&-1/2&0\\0&-1/2&0\\0&0&-1\end{pmatrix},
\qquad
T_G=\begin{pmatrix}0&0&0\\1&0&0\\0&1&0\\0&0&1\end{pmatrix}.
\tag{15}
\]

Thus $M_{XY}=T_XN_3T_Y^{\mathsf T}$ and $K_{XY}=f^{\mathsf T}M_{XY}\bar f/\sqrt2$. In particular,

\[
M_{DD}=\begin{pmatrix}
-16&-12&2&-4\\-12&-44&-16&32\\2&-16&-16&4\\-4&32&4&-64
\end{pmatrix},
\]

\[
\boxed{M_{DG}=\begin{pmatrix}
0&28&-4&4\\0&56&32&-32\\0&0&32&-4\\0&-56&-8&64
\end{pmatrix},\qquad M_{GD}=M_{DG}^{\mathsf T},}
\]

\[
\boxed{M_{GG}=\begin{pmatrix}
0&0&0&0\\0&-112&0&56\\0&0&-64&8\\0&56&8&-64
\end{pmatrix}.}
\tag{16}
\]

These lower-test matrices are algebraic consequences of the supplied source matrix (14) and the directly derived superghost maps (15). No second Clifford contraction has been performed. Their round finite parts, in units of $\pi/\sqrt2$, are

\[
(\operatorname{FP}_{DD},\operatorname{FP}_{DG},\operatorname{FP}_{GD},\operatorname{FP}_{GG})=(32,-32,-32,32).
\tag{17}
\]

## Constant and varying section

The local change generated by $e^{-sL_1}$ obeys

\[
e^{-sL_1}D=D+\frac{3s}{2}G,
\tag{18}
\]

since $L_1D=-3G/2$ and $L_1G=0$. For two constant parameters $s_L,s_R$, the actual component kernel is therefore

\[
M(s_L,s_R)=M_{DD}+\frac32s_LM_{GD}
+\frac32s_RM_{DG}+\frac94s_Ls_RM_{GG}.
\tag{19}
\]

Equation (17) gives

\[
\boxed{\operatorname{FP}_{\rm round}K(s_L,s_R)
=\frac\pi{\sqrt2}\left[32-48(s_L+s_R)+72s_Ls_R\right].}
\tag{20}
\]

The full Freund–Rubin source $K_++K_-$ doubles (16)–(20) relative to this unit-$\Gamma^0A$ source convention.

A general string-field local-coordinate section has $s_L=s_L(z,\bar z)$ and $s_R=s_R(z,\bar z)$. Equation (19) then remains a **pointwise kernel identity**, but (20) is not its integral. The correct statement is

\[
\boxed{\operatorname{FP}\int\frac1{\sqrt2}f(z)^{\mathsf T}
M\bigl(s_L(z,\bar z),s_R(z,\bar z)\bigr)f(\bar z)\,d^2z,}
\tag{21}
\]

with local counterterms derived in that same section. Neither parameters evaluated at one modulus nor their averages can be substituted into (20). If a section change has compact support away from all three collisions, the difference is simply the ordinary integral of the corresponding pointwise kernel difference and leaves all collision counterterms unchanged. If the section varies near a power-divergent collision, its Taylor jets can change the logarithmic counterterm as well as the finite component. The values of the section at the punctures alone are then insufficient.

The nonconstant functional (21) has not been evaluated for a specified global SFT section. This is the unfinished local-coordinate allocation at the batch stop. The constant polynomial (20) and the fixed-chart kernel are explicit component data; they are not a section-independent source coefficient or a physical eigenvalue.
