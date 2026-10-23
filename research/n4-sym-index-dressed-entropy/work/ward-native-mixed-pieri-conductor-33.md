# Mixed Pieri conductor and Euler cancellation

Date: 2026-10-23. The first mixed coefficient has an exact cancellation between distinct Pieri sections. For rank at least three, the relevant parameter module is the normalization of a two-line curve; its conductor sequence removes an apparent odd term which would survive on the associated graded. At rank two, the determinant section changes the quotient of that sequence from a point to a third line. Equal speeds then leave an explicit odd module, but multiplication by the square of the line coordinate embeds it into the even module. These are finite local structural results, conditional only on the completed batch-32 equivariant Pieri and one-flavor current results. The deductions are new and await separate review.

## Setup

Write

$$
X_a=\operatorname{End}(V)[t],\qquad
Tt^m\cdot(Xt^n)=(TX-a^mXT)t^{m+n},\qquad V=\mathbb C^N.
\tag{1}
$$

The second flavor is $Y_b$ with the analogous action, and the mixed odd sector is $\Theta_{ab}$. Its bracket map is

$$
\beta_\kappa:X_a\otimes Y_b\longrightarrow\Theta_{ab},\qquad
X_i\otimes Y_j\longmapsto(a^jXY-\kappa b^iYX)_{i+j}.
\tag{2}
$$

Use relative current homology for $\mathfrak{sl}_N[t]$ relative to $\mathfrak{sl}_N$, followed by constant $GL_N$ invariants, as in [the exact skew-current complex](ward-native-skew-current-complex-31.md). Denote this functor by $H_i^{\mathrm{cur}}$. All polynomial coordinates below have degree one, recorded by $h$. The notation $B(-d)$ means that the generator degree increases by $d$.

Let

$$
S=\mathbb C[z,w],\qquad
E_1=S\otimes V\otimes V^*,\qquad
M=H_0^{\mathrm{cur}}(X_a\otimes E_1).
\tag{3}
$$

Here $z,w$ are the physical positive and negative source evaluation coordinates. The [one-flavor theorem](ward-native-balanced-pieri-parameter-32.md#current-algebra-application) gives

$$
H_i^{\mathrm{cur}}(X_a\otimes E_1)=0\qquad(i>0, a\ne1).
\tag{4}
$$

Imposing

$$
v=w-bz=0
\tag{5}
$$

turns the distinguished source into $Y_b$. Since (5) is regular on the original free source, the current/Koszul double complex and (4) give the exact derived specialization

$$
H_i^{\mathrm{cur}}(X_a\otimes Y_b)
=\operatorname{Tor}_i^S(M,S/(v)).
\tag{6}
$$

Only $i=0,1$ can occur. This equality retains the extension structure of $M$; replacing $M$ by its Pieri associated graded can change both sides' individual homology groups.

## Two Pieri section

The old bath partition is $\lambda=(1)$. There is one added fundamental on each side, so the only matching final partitions are $(2)$ and $(1,1)$. The mixed pairs of final partitions have zero current homology. The equivariant Pieri filtration and bath regularity therefore give a short exact sequence whose submodule is the $(2)$ section and whose quotient is the $(1,1)$ section.

The first section is

$$
R=\mathbb C[z,w]/\bigl((z-w)(z-aw)\bigr).
\tag{7}
$$

For completeness, use the right-side coordinate $w'=w/a$ in the uniformly twisted Pieri convention. If $e_1,e_2$ are the final right-hand elementary symmetric parameters, its equations are

$$
z^2-ae_1z+a^2e_2=0,\qquad
(w')^2-e_1w'+e_2=0,\qquad
(a-1)e_1-z+w'=0.
\tag{8}
$$

For $a\ne1$, eliminating $e_1,e_2$ gives
$(z-aw')(z-a^2w')=0$, which is (7). Thus this formula includes the source-coordinate rescaling; replacing physical $w$ by $w'$ without that rescaling changes the resonance loci incorrectly.

For $N\ge3$, the final column of height two is not a determinant column. Its left and right final roots are matched by the loop twist, while its old bath roots are equal. The root is forced to zero. Both external marks vanish, and the section is $\mathbb C=S/(z,w)$. Hence

$$
0\longrightarrow R\longrightarrow M\longrightarrow\mathbb C\longrightarrow0,
\qquad N\ge3.
\tag{9}
$$

For $N=2$, height two is the determinant color. The two final roots remain independent until the old bath relation identifies them. The physical source marks then satisfy $w=az$, giving

$$
L=S/(w-az),\qquad
0\longrightarrow R\longrightarrow M\longrightarrow L\longrightarrow0.
\tag{10}
$$

Their Hilbert series are

$$
\operatorname{Hilb}M=
\begin{cases}
\displaystyle\frac{2}{1-h},&N\ge3,\\[6pt]
\displaystyle\frac{2+h}{1-h},&N=2.
\end{cases}
\tag{11}
$$

The distinction between (9) and (10) comes entirely from retaining the determinant parameter. Discarding it would erase the rank-two remainder below.

## Explicit degree-one differential

The extension classes in (9) and (10) are determined by the first positive loop degree. The following calculation also includes the odd sector explicitly.

At coefficient $quh$, put

$$
\begin{aligned}
f_1&=\operatorname{tr}X_1\operatorname{tr}Y_0,&
f_2&=\operatorname{tr}X_0\operatorname{tr}Y_1,\\
f_3&=\operatorname{tr}(X_1Y_0),&
f_4&=\operatorname{tr}(X_0Y_1).
\end{aligned}
\tag{12}
$$

For a traceless current ghost $T$, write

$$
c_1=\operatorname{tr}(TX_0)\operatorname{tr}Y_0,\quad
c_2=\operatorname{tr}(TY_0)\operatorname{tr}X_0,\quad
c_3=\operatorname{tr}(TX_0Y_0),\quad
c_4=\operatorname{tr}(TY_0X_0).
\tag{13}
$$

In the cochain gauge convention of the skew-current model,

$$
d_{\mathrm{cur}}(f_1,f_2,f_3,f_4)
=\bigl((1-a)c_1,(1-b)c_2,c_3-ac_4,c_4-bc_3\bigr).
\tag{14}
$$

For $N\ge3$, the four covariants in (13) are independent. The determinant of (14) is

$$
(1-a)(1-b)(1-ab).
\tag{15}
$$

For $N=2$, the unique relation is

$$
c_3+c_4=c_1+c_2.
\tag{16}
$$

At $b=a$ the resulting map has rank three when $a\ne\pm1$. In particular, the current-only $quh$ group has no odd homology in either of the parameter regimes just stated.

The full mixed complex at this coefficient has dimensions $1,5,4$ in cochain degrees $-1,0,1$ when $N\ge3$. Its degree-zero basis is $f_1,f_2,f_3,f_4,e$, with $e=\operatorname{tr}(T\Theta_0)$. Its matrices are

$$
d_{-1}=\begin{pmatrix}0\\0\\1-\kappa b\\a-\kappa\\1-ab\end{pmatrix},\qquad
d_0=\begin{pmatrix}
1-a&0&0&0&0\\
0&1-b&0&0&0\\
0&0&1&-b&-1\\
0&0&-a&1&\kappa
\end{pmatrix}.
\tag{17}
$$

The product is zero. Equation (16) gives the rank-two version by quotienting the last target by that relation. The loop-degree-one cancellation at generic speeds is already present in (14); adding $\Theta$ is not what removes the false odd contribution obtained by splitting (9).

At loop degree zero, set $A=\operatorname{tr}X_0\operatorname{tr}Y_0$ and $B=\operatorname{tr}(X_0Y_0)$. The symmetric and antisymmetric singlets are $f_\pm=(A\pm B)/2$, and

$$
d_K\operatorname{tr}\Theta_0=(1-\kappa)B
=(1-\kappa)(f_+-f_-).
\tag{18}
$$

Thus the odd-sector map itself mixes the $(2)$ and $(1,1)$ labels at loop degree zero. The distinct extension connecting map below accounts for the cancellation at loop degree one.

## Normalization and connecting map

Assume $N\ge3$ and $a\ne0,1$. There is a one-dimensional space of degree-zero graded extensions:

$$
\operatorname{Ext}^1_S(\mathbb C,R)_0\simeq\mathbb C.
\tag{19}
$$

For example, this follows from $0\to S(-2)\to S\to R\to0$ and the Koszul resolution of $\mathbb C$. Its nonzero class is the normalization/conductor sequence

$$
0\longrightarrow R\longrightarrow
\widetilde R:=S/(z-w)\oplus S/(z-aw)
\xrightarrow{\ \epsilon_1-\epsilon_2\ }\mathbb C
\longrightarrow0,
\tag{20}
$$

where $\epsilon_i$ evaluates the branch coordinate at the origin.

The extension (9) is nonzero. Otherwise the point summand would be annihilated by every $v=w-bz$, so (6) would have an odd class in loop degree one. Equation (15) excludes that class whenever $b\ne1$ and $ab\ne1$. Therefore

$$
M\simeq\widetilde R.
\tag{21}
$$

Now specialize by such a $v$. On the associated graded, the point section contributes
$\operatorname{Tor}_1^S(\mathbb C,S/(v))=\mathbb C(-1)$, while

$$
R/vR\simeq\mathbb C[t]/(t^2).
\tag{22}
$$

The connecting map in the specialized conductor sequence is the isomorphism

$$
\mathbb C(-1)\xrightarrow{\ \sim\ }(t)\subset\mathbb C[t]/(t^2).
\tag{23}
$$

It sends the apparent odd term of the $(1,1)$ section into the degree-one even term of the $(2)$ section. This is the requested extension-sensitive cancellation. It is invisible to a proof that demands regularity separately on every already-balanced Pieri section.

Since $v$ is regular on each normalization branch, the actual current homology is

$$
H_0^{\mathrm{cur}}(X_a\otimes Y_b)\simeq\mathbb C^2,
\qquad H_i^{\mathrm{cur}}(X_a\otimes Y_b)=0\quad(i>0)
\tag{24}
$$

for $a,b,ab\ne1$. The one-flavor mixed sector has only one current coinvariant, in loop degree zero. For $\kappa\ne1$, (18) removes one of the two even classes. Thus the full coefficient of $qu$ has one even class at loop degree zero and no other cohomology in this generic vacuum regime.

## Rank-two odd remainder

Assume $N=2$ and $a\ne0,\pm1$. The three lines in (7) and (10) are distinct. Here

$$
\operatorname{Ext}^1_S(L,R)
\simeq(R/(w-az)R)(1)
\simeq\bigl(\mathbb C[t]/(t^2)\bigr)(1),
\tag{25}
$$

whose degree-zero part is one-dimensional. Equation (14) at $b=a$, together with (16), proves that (10) is its nonzero class: a split line summand would produce odd homology already at $h^1$, contrary to the rank-three calculation.

Put $b=a$, so $v$ annihilates $L$. Tensoring (10) with $S/(v)$ gives the connecting map

$$
L(-1)\longrightarrow R/vR\simeq\mathbb C[t]/(t^2),
\qquad 1\longmapsto c t,\quad c\ne0.
\tag{26}
$$

Its image is the degree-one socle, and its kernel is $L(-2)$. Consequently

$$
\operatorname{Hilb}H_0^{\mathrm{cur}}(X_a\otimes Y_a)
=1+\frac1{1-h},\qquad
H_1^{\mathrm{cur}}(X_a\otimes Y_a)\simeq L(-2),
\tag{27}
$$

and every higher current group vanishes. The even group sits in
$0\to\mathbb C\to H_0^{\mathrm{cur}}\to L\to0$, which splits as a module over $S/(v)\simeq\mathbb C[t]$.

Because $a^2\ne1$, the mixed sector again contributes only a loop-zero coinvariant. Its bracket map is nonzero on the $\mathbb C$ submodule inherited from the symmetric section when $\kappa\ne1$. Removing that class leaves the full mixed coefficient with

$$
H_{\mathrm{even}}\simeq L,\qquad
H_{\mathrm{odd}}\simeq L(-2),\qquad
\chi_{qu}=\frac{1-h^2}{1-h}=1+h.
\tag{28}
$$

Here the odd group has current degree one; in the cochain convention it lies in total degree $+1$. The explicit graded injection

$$
L(-2)\hookrightarrow L,\qquad 1\longmapsto t^2
\tag{29}
$$

has cokernel $\mathbb C[t]/(t^2)$. This supplies an actual comparison of the surviving odd and even groups, while confirming that even concentration is false. It identifies the first odd class at $quh^2$ and all its higher loop translates, refining the [determinant-pencil obstruction](ward-native-coupled-current-odd-obstruction-32.md#explicit-equal-speed-obstruction).

For comparison, if $b$ avoids all three branch slopes $1,a,a^{-1}$, then $v$ is regular on $M$: both end terms of (10) are Cohen–Macaulay of dimension one, hence so is its middle term. The generic rank-two coefficient has only even homology with Hilbert series $1+h$. Equal speeds realize the same Euler polynomial through the nonzero odd remainder in (28).

## Exact source comparison criterion

The vacuum normalization does not automatically tensor through additional free-current sources. Current coinvariants are not a monoidal functor. There is, however, an exact all-source reduction at this mixed bidegree.

For $r\ge0$, distinguish one pair in $E_{r+1}$ and write

$$
M_r=H_0^{\mathrm{cur}}(X_a\otimes E_{r+1}),\qquad
T_r=H_0^{\mathrm{cur}}(\Theta_{ab}\otimes E_r),\qquad
v=w-bz.
\tag{30}
$$

Assume $a\ne1$ and $ab\ne1$. The one-flavor theorem gives concentration for both current modules in (30), for every $r$. As in (6),

$$
\begin{aligned}
H_0^{\mathrm{cur}}(X_a\otimes Y_b\otimes E_r)&=M_r/vM_r,\\
H_1^{\mathrm{cur}}(X_a\otimes Y_b\otimes E_r)&=\operatorname{Ann}_{M_r}(v)(-1),\\
H_i^{\mathrm{cur}}(X_a\otimes Y_b\otimes E_r)&=0\qquad(i>1).
\end{aligned}
\tag{31}
$$

A convenient explicit genericity condition for the bracket map is

$$
\kappa\notin\{a^m:m\ge0\}.
\tag{32}
$$

Indeed, (2) sends $I\,t^0\otimes Z\,t^m$ to $(a^m-\kappa)Z\,t^m$, so it is surjective mode by mode. At a fixed loop cutoff only finitely many exclusions in (32) are necessary. Tensoring by $E_r$ and taking coinvariants preserves the surjection. Thus the induced map

$$
\phi_r:M_r/vM_r\twoheadrightarrow T_r
\tag{33}
$$

is onto. The full coefficient of $qu$ has exactly the following even and odd groups, in the homological convention shifted so that $X_aY_b$ has degree zero:

$$
\boxed{\quad
K_r=\ker\phi_r,\qquad
O_r=\operatorname{Ann}_{M_r}(v)(-1).
\quad}
\tag{34}
$$

There are no other groups. Dualizing gives the equivalent cochain cokernel description. Consequently

$$
[qu]\mathcal F_{N,r}
=\operatorname{Hilb}K_r-\operatorname{Hilb}O_r.
\tag{35}
$$

A graded injection $O_r\hookrightarrow K_r$ would prove positivity at this bidegree for that source. Requiring it to respect the remaining source-parameter algebra gives a concrete structural target beyond coefficientwise dimension comparison. The distinguished $z,w$ need not act on $T_r$ compatibly with the bracket, so (33) is asserted to be linear over the remaining source parameters, not over all of $S$.

## Origin-supported obstruction to propagation

Suppose a further source filtration produces a parameter multiplicity module $B$ on which the distinguished marks $z,w$ act. Even if one has identified the relevant comparison with tensoring (20), its ordinary tensor sequence starts with

$$
\operatorname{Tor}_1^S(\mathbb C,B)
\longrightarrow R\otimes_S B
\longrightarrow\widetilde R\otimes_S B
\longrightarrow\mathbb C\otimes_S B
\longrightarrow0.
\tag{36}
$$

The correction is

$$
\operatorname{Tor}_1^S(\mathbb C,B)
=H_1\bigl(K_B(z,w)\bigr),
\tag{37}
$$

and is supported on $z=w=0$. Finite freeness of an equivariant Pieri multiplicity over its final parameter ring does not imply flatness over $S$.

The simplest repeated-column incidence already demonstrates the distinction:

$$
B=\mathbb C[t],\qquad z=ct,\quad w=dt,\quad(c,d)\ne(0,0).
\tag{38}
$$

This module is free over its single final-root parameter, but

$$
\operatorname{Tor}_0^S(\mathbb C,B)=\mathbb C,\qquad
\operatorname{Tor}_1^S(\mathbb C,B)=\mathbb C(-1),\qquad
\operatorname{Tor}_2^S(\mathbb C,B)=0.
\tag{39}
$$

Such equations describe marks attached to one surviving column, precisely the type of coincidence allowed by the Pieri incidence description. Thus extra origin-supported terms cannot be discarded in an attempted source propagation.

An automatic tensor argument would need both a genuine identification of the source functor with the proposed parameter base change and control of (37), for example its vanishing. Without those inputs, the exact criterion is (34): retain the actual extension module $M_r$, compute its $v$-annihilator, and compare it with the bracket kernel.

## Flat pullback before balancing

There is a useful stronger flatness property of a single Pieri incidence, in addition to its freeness over the final parameter algebra. If $\mu=\lambda+\mathbf1_i$, its old-parameter presentation is

$$
B_{\lambda\mu}\simeq
\begin{cases}
A_\lambda[z],&i=1,\\
A_\lambda[z]/\bigl(P_{i-1}^\lambda(z)\bigr),&i>1.
\end{cases}
\tag{40}
$$

The second polynomial is monic of degree $d_{i-1}(\lambda)$. Thus every such pullback is flat over the old $A_\lambda$, and iterating before imposing parameter balances preserves exact sequences. Subsequent derived balancing preserves the resulting exact triangles. This is a valid flat-before-balance criterion.

It does not, by itself, propagate (20) through $E_r$. The two ends of the conductor extension already came from different final labels, with different old parameter algebras $A_{(2)}$ and $A_{(1,1)}$. More decisively, current pairing discarded the two off-diagonal sections before the vacuum conductor module was formed. Those sections can return after adding a source. For example,

$$
H_*^{\mathrm{cur}}\bigl(W(2)\otimes W(1,1)^{\mathrm{op}}\bigr)=0,
\tag{41}
$$

whereas one further fundamental on each side permits the paths

$$
(2)\nearrow(2,1),\qquad
(1,1)\nearrow(2,1).
\tag{42}
$$

Their matching final section has nonzero current coinvariants. When included in the original bath paths from $(1)$, these are two length-two paths to the same $(2,1)$; the bath-balancing regularity theorem still leaves a nonzero parameter quotient. Thus even the first additional paired source can revive information absent from (20).

To use (40) for all sources, one must retain the full four-section diagram before current pairing, including the off-diagonal sections and the extension maps between them. Flatness preserves that full diagram, but it does not make the two-section vacuum conductor model closed under adding sources. The local calculation here therefore proves an explicit Euler cancellation and gives the all-source criterion (34), while leaving its general comparison map open.
