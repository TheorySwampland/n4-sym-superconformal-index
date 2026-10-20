# Sheet braid of the four-cusp target

This note computes the change of marking under \(a\mapsto a+2i\), assuming \(\operatorname{Re}a>0\). Then \(q=e^{-\pi a}\) makes one clockwise circuit around zero, and the two poles \(-q,q\) make a full clockwise twist inside the fixed poles \(-1,1\).

The rational connection returns to the same coefficients when \(q\) returns. Its based monodromy conditions do not return to the same reference marking after one circuit. The modular target has a three-cycle under this braid, and the resulting necessary conditions can be written as three unsquared determinant equations. These statements concern marking and monodromy; they do not by themselves establish existence of a higher-sheet moment curve.

## Convention for the clockwise twist

Use the reference pole order

$$
(-1,-q,q,1)
$$

and write its positive peripheral monodromies as

$$
(A,B,C,D),\qquad DCBA=I,\qquad
P=CB.
$$

Choose the common basepoint outside a disk containing \(-q,q\) and no other pole. Use the upper peripheral stems from a basepoint in the right interval, as specified explicitly below. Monodromy matrices act on column values at the basepoint: transport along two consecutively traversed paths multiplies the second transport matrix on the left. In this convention the positively oriented central boundary has matrix \(P=CB\), and the full peripheral relation is \(DCBA=I\). All matrices and canonical vectors below use this same convention.

For an explicit clockwise isotopy, rotate the inner disk by \(-2\pi t\), keep the exterior fixed, and interpolate in the intervening annulus. At the end, each outbound stem, from the basepoint to an inner pole, acquires one negative winding around the central boundary. If its original transport is \(U_\sigma\), the new transport is \(U_\sigma P^{-1}\). A positive based lasso has matrix \(U_\sigma^{-1}e^{2\pi iR_j}U_\sigma\), so the transported peripheral matrices are

$$
A\longmapsto A,\qquad
B\longmapsto PBP^{-1},\qquad
C\longmapsto PCP^{-1},\qquad
D\longmapsto D.
$$

Denote this loop-transport operation by \(\mathcal F\):

$$
\boxed{
\mathcal F(A,B,C,D)
=(A,PBP^{-1},PCP^{-1},D).
}
\tag{1}
$$

It preserves \(P\). In the Hurwitz convention

$$
\mathcal H(A,B,C,D)=(A,C,CBC^{-1},D),
$$

one has \(\mathcal F=\mathcal H^2\). This specifies the orientation without relying on an unspecified meaning of “positive braid.”

There is a necessary inverse in the matching problem. If the physical target is prescribed in the transported loops, then its expression in the original reference loops is \(\mathcal F^{-1}\) of that target. Loop transport and resetting a prescribed target to the reference marking are opposite operations.

## General trace action

Put

$$
x=\operatorname{tr}(AB),\qquad
y=\operatorname{tr}(BC),\qquad
z=\operatorname{tr}(AC),
$$

with all four local traces equal to \(2\). The half twist acts as

$$
\mathcal H:(x,y,z)\longmapsto(z,y,8-x-yz).
$$

For example,

$$
\operatorname{tr}(ACBC^{-1})
=2\operatorname{tr}(ACB)-\operatorname{tr}(ACBC)
=8-x-yz,
$$

using \(C^{-1}=2I-C\), \(\operatorname{tr}(ACB)=\operatorname{tr}(CBA)=2\), and the elementary \(SL_2\) trace identity.

Therefore the clockwise loop transport is

$$
\boxed{
\mathcal F:(x,y,z)\longmapsto
\bigl(
8-x-yz,\,
y,\,
yx+(y^2-1)z+8(1-y)
\bigr).
}
\tag{2}
$$

Its inverse, used to reset the target, is

$$
\boxed{
\mathcal F^{-1}:(x,y,z)\longmapsto
\bigl(
(y^2-1)x+yz+8(1-y),\,
y,\,
8-z-xy
\bigr).
}
\tag{3}
$$

Both preserve the Fricke equation

$$
x^2+y^2+z^2+xyz-8(x+y+z)+28=0.
$$

On the central trace-one locus, they simplify to

$$
\mathcal F:(x,1,z)\mapsto(8-x-z,1,x),
$$

$$
\mathcal F^{-1}:(x,1,z)\mapsto(z,1,8-x-z).
\tag{4}
$$

## Three target classes

The reference modular tuple is

$$
\mathcal M_0=(L^{-1},L,T,T^{-1}),
$$

where

$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
L=\begin{pmatrix}1&0\\-1&1\end{pmatrix},
\qquad
P_0=TL=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
$$

Its central product obeys

$$
P_0^2-P_0+I=0,\qquad P_0^3=-I.
$$

After \(n\) clockwise circuits, requiring the same tuple in the transported marking is equivalent to the following target in the reference marking:

$$
\boxed{
\mathcal M_n=\mathcal F^{-n}\mathcal M_0
=\bigl(
L^{-1},P_0^{-n}LP_0^n,P_0^{-n}TP_0^n,T^{-1}
\bigr).
}
\tag{5}
$$

Let

$$
\widetilde K=\begin{pmatrix}0&1\\-1&2\end{pmatrix}.
$$

The complete list is

$$
\begin{array}{c|c|c}
n\bmod3&\mathcal M_n&(x,y,z)\\
\hline
0&(L^{-1},L,T,T^{-1})&(2,1,3)\\
1&(L^{-1},T,\widetilde K,T^{-1})&(3,1,3)\\
2&(L^{-1},\widetilde K,L,T^{-1})&(3,1,2).
\end{array}
\tag{6}
$$

The period is three because conjugation by \(P_0^3=-I\) is trivial. Reversing the winding direction exchanges the two nonzero residue classes. The literal upper-stem convention changes \(P_0\) and the representative \(\widetilde K\) from the opposite matrix-order convention, but the character cycle in (6) is unchanged.

At trace level, two equations that select these three classes without ambiguity are

$$
\begin{array}{c|c}
n\bmod3&\text{reference character condition}\\
\hline
0&y=1,\quad x=2\\
1&y=1,\quad x+z=6\\
2&y=1,\quad z=2.
\end{array}
\tag{7}
$$

For the middle row, the Fricke relation with \(y=1\) and \(x+z=6\) forces \(xz=9\), hence \(x=z=3\). Merely asking for \(x=3,y=1\) would leave both \(z=2\) and \(z=3\), and would confuse the two higher-sheet targets.

Each second condition in (7) is a squared trace description of a transported fixed-line condition. An unsquared determinant is preferable.

## Transported right determinant

Use the \(h=g^2\) gauge and canonical analytic columns of [complex-gap-soft-matching.md](complex-gap-soft-matching.md), continued to one common basepoint in the reference marking. In particular,

$$
Cf_q=f_q,\qquad Df_1=f_1,
$$

and the local monodromy formulas are

$$
B=I-2\pi i f_{-q}f_{-q}^{\mathsf T}\Omega,\qquad
C=I-2\pi i h f_qf_q^{\mathsf T}\Omega,\qquad
D=I+2\pi i f_1f_1^{\mathsf T}\Omega,
$$

with

$$
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

The right fixed-line condition in the \(n\)-times transported marking is

$$
\boxed{
D_{\mathrm r}^{(n)}
=\det[P^nf_q,f_1]=0.
}
\tag{8}
$$

Indeed, the transported \(q\)-cusp matrix is \(P^nCP^{-n}\), whose fixed line is spanned by \(P^nf_q\). Its outer partner remains \(D\). The exact trace formula is

$$
\operatorname{tr}(P^nCP^{-n}D)
=2-4\pi^2h\bigl(D_{\mathrm r}^{(n)}\bigr)^2.
$$

The central condition is unchanged:

$$
\boxed{
y=1
\quad\Longleftrightarrow\quad
4\pi^2hD_{\mathrm c}^2+1=0,
\qquad
D_{\mathrm c}=\det[f_{-q},f_q].
}
\tag{9}
$$

Together, (8) and (9) are sufficient for the specified rank-two monodromy conjugacy class: apply \(\mathcal F^n\) and use the reference matching theorem. This sufficiency remains only a monodromy statement.

For arbitrary \(y=\operatorname{tr}P\), Cayley–Hamilton gives the exact recurrence

$$
D_{\mathrm r}^{(n+2)}
=yD_{\mathrm r}^{(n+1)}-D_{\mathrm r}^{(n)}.
$$

On (9), let

$$
\Delta_0=\det[f_q,f_1]=D_{\mathrm r},\qquad
\Delta_P=\det[Pf_q,f_1].
$$

Since \(P^2=P-I\) and \(P^3=-I\),

$$
D_{\mathrm r}^{(0)}=\Delta_0,\qquad
D_{\mathrm r}^{(1)}=\Delta_P,\qquad
D_{\mathrm r}^{(2)}=\Delta_P-\Delta_0,\qquad
D_{\mathrm r}^{(n+3)}=-D_{\mathrm r}^{(n)}.
\tag{10}
$$

The three-cycle is conditional on central trace one; it is not an unconditional periodicity of the connection as a function of its spectral parameter.

There is also an explicit cross determinant. Define

$$
D_{\mathrm s}=\det[f_{-q},f_1]
$$

using the following precise common-base paths. Initially let \(0<q<1\), set \(b=(1+q)/2\), and choose \(0<\epsilon<\min(q,b-q)\). Continue \(f_1\) from \(1\) to \(b\) along the real interval, and \(f_q\) from \(q\) to \(b\) along the real interval. Continue \(f_{-q}\) from \(-q\) to \(q-\epsilon\) along the real interval, around the upper semicircle

$$
u=q+\epsilon e^{i\theta},\qquad \theta:\pi\longrightarrow0,
$$

and then from \(q+\epsilon\) to \(b\) along the real interval. Evaluate the determinant at \(b\). This is the upper-detour marking with positive central boundary matrix \(P=CB\). Changing \(\epsilon\) within the stated range does not change the continuation class.

The canonical central columns from \(u=0\) can be transported to \(b\) along the same upper detour; \(f_q\) is analytic at \(q\), so this gives the same right-interval column \(f_q(b)\), and their determinant remains \(D_{\mathrm c}\). For complex \(q\in\mathcal Q\), continue this marked path system from the positive interval. Do not replace it by a newly chosen lower detour.

Since \(C^{-1}f_q=f_q\),

$$
P^{-1}f_q=B^{-1}f_q=f_q+2\pi iD_{\mathrm c}f_{-q}.
$$

On the central trace-one locus, \(P=I-P^{-1}\), hence

$$
Pf_q=-2\pi iD_{\mathrm c}f_{-q},
\qquad
\Delta_P=-2\pi iD_{\mathrm c}D_{\mathrm s}.
$$

The higher-sheet conditions become

$$
\boxed{
\begin{array}{c|c}
n\bmod3&\text{unsquared condition, in addition to (9)}\\
\hline
0&D_{\mathrm r}=0\\
1&D_{\mathrm s}=0\\
2&D_{\mathrm r}+2\pi iD_{\mathrm c}D_{\mathrm s}=0.
\end{array}
}
\tag{11}
$$

Here \(D_{\mathrm c}\ne0\) on (9). The cross determinant \(D_{\mathrm s}\) is marked: its continuation from one side of \(q\) to the other must use the chosen detour. Replacing it by an unmarked straight-path expression would lose precisely the sheet information being computed. In particular the plus sign in the final row is required by the literal upper detour and the value-space convention \(P=CB\). The character conditions (7), their sheet labels, and the excluded bands below are unchanged by this convention correction.

## Consequence and remaining scope

The [winding-connection construction](complex-gap-winding-connection.md) supplies the same four-cusp matrix throughout \(\operatorname{Re}a>0\), with the transported marking and no additional local spin sign. The [first-strip coercivity theorem](complex-gap-central-coercivity.md) excludes the first row of (11). Therefore the same monodromy obstruction excludes all winding classes \(n\equiv0\pmod3\), giving the open bands

$$
\boxed{
\operatorname{Re}a>0,\qquad
|\operatorname{Im}a-6j|<1,\qquad j\in\mathbb Z.
}
$$

The odd-imaginary boundary lines are not included in this application of the energy proof.

The other two rows are different matching problems. They are not covered by the right-interval coercivity proof, and this braid calculation does not assert that they have solutions. The central trace-one condition survives every winding, but the right fixed-line condition changes.

In particular, periodicity of \(q=e^{-\pi a}\) does not justify identifying \(a\) and \(a+2i\). The weaker three-cycle of the prescribed character follows from the finite order of the particular target product \(TL\), not from periodicity of the inverse kernel or of the full moment problem.
