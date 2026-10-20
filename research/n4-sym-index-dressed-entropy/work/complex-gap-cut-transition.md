# Marked transition across the negative endpoint cut

Crossing the negative-real \(q\) cut counterclockwise changes the canonical determinant chart by an explicit matrix. It is valid for arbitrary central trace \(y\), not only \(y=1\). The particular continued \(D_{\rm s}=0\) branch from the self-dual anchor resets to the first target class if it reaches \(y=1\) after that crossing. A reciprocal chart extends the bookkeeping when this same continuation leaves the unit disk.

These are exact chart statements. They do not prove that a numerical branch crosses a boundary, remains regular, or attains the target; they also do not exclude either higher class throughout its original principal domain.

## Convention

Use the [upper-stem value-space convention](complex-gap-sheet-braid.md):

$$
(A,B,C,D),\qquad DCBA=I,\qquad P=CB.
$$

Write

$$
R=D_{\rm r},\qquad C_0=D_{\rm c},\qquad S=D_{\rm s},
\qquad \kappa=2\pi i.
$$

The subscript on \(C_0\) distinguishes the scalar determinant from the peripheral matrix \(C\). Then

$$
x=2+\kappa^2hR^2,\qquad
y=2-\kappa^2hC_0^2,\qquad
z=6-xy-\kappa^2S^2.
\tag{1}
$$

The canonical columns obey

$$
B=I-\kappa f_{-q}f_{-q}^{\mathsf T}\Omega,\qquad
C=I-\kappa h f_qf_q^{\mathsf T}\Omega,
\qquad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

When a common evaluation point would move close to another pole, it may be replaced by a fixed point to the right of a disk containing the two moving inner poles. The determinant is unchanged under this common transport. This avoids a spurious collision of a moving midpoint with an unrelated pole.

## Counterclockwise cut matrix

Let \(q\) cross the negative real axis from above to below, with its continued argument increasing through \(\pi\). At the lower-side point, the continued logarithmic lift differs from the principal argument by \(2\pi\).

The clockwise loop transport is conjugation by \(P\). A counterclockwise loop therefore transports both inner canonical columns by \(P^{-1}\). A tilde denotes the continued quantities, while untilded quantities use the principal lower-side marking:

$$
\widetilde f_q=P^{-1}f_q,\qquad
\widetilde f_{-q}=P^{-1}f_{-q}.
$$

The central determinant is unchanged. Using \(C^{-1}f_q=f_q\) and the rank-one formulas gives

$$
P^{-1}f_q
=f_q+\kappa C_0f_{-q},
$$

$$
P^{-1}f_{-q}
=(y-1)f_{-q}-\kappa hC_0f_q.
$$

Thus

$$
\boxed{
\begin{pmatrix}\widetilde R\\ \widetilde S\end{pmatrix}
=
\begin{pmatrix}
1&\kappa C_0\\
-\kappa hC_0&y-1
\end{pmatrix}
\begin{pmatrix}R\\S\end{pmatrix},
\qquad
\widetilde C_0=C_0.
}
\tag{2}
$$

Its determinant is one because \(y=2-\kappa^2hC_0^2\). The inverse transition is

$$
\boxed{
\begin{pmatrix}R\\S\end{pmatrix}
=
\begin{pmatrix}
y-1&-\kappa C_0\\
\kappa hC_0&1
\end{pmatrix}
\begin{pmatrix}\widetilde R\\\widetilde S\end{pmatrix}.
}
\tag{3}
$$

No central trace-one specialization was used. A clockwise crossing of the cut uses the opposite transition.

At \(y=1\), the continued condition \(\widetilde S=0\) becomes

$$
-\kappa hC_0R=0.
$$

Since \(hC_0\ne0\) on the central trace-one locus, this is \(R=0\). Therefore

$$
\boxed{
\widetilde S=0,\quad y=1
\quad\Longrightarrow\quad
R=0,\quad y=1
}
\tag{4}
$$

in the principal lower-side marking. The continued higher target \((3,1,3)\) has reset to the first target \((2,1,3)\). Within the principal unit disk, that target is excluded by [central-circle coercivity](complex-gap-central-coercivity.md).

## Equation for the anchored branch

The [directed self-dual branch](complex-gap-directed-continuation.md) starts on the factor \(\widetilde R=\widetilde C_0\), \(\widetilde S=0\). If these equations continue through the specified cut crossing, (3) gives

$$
\boxed{
R=(y-1)C_0,\qquad
S=\kappa hC_0^2=\frac{2-y}{\kappa}.
}
\tag{5}
$$

Consequently it can be evaluated below the cut using only the existing principal \(R,C_0\) evaluator:

$$
R(q,h)-(y_{\rm target}-1)C_0(q,h)=0,
\qquad
2+4\pi^2hC_0(q,h)^2=y_{\rm target}.
\tag{6}
$$

This replaces the continued equation \(\widetilde R-\widetilde C_0=0\). It is not permissible to keep imposing \(R-C_0=0\) after resetting the marking.

The principal character along this continued factor is

$$
\boxed{
x=4-5y+4y^2-y^3,\qquad
z=2+y^2(y-2)^2.
}
\tag{7}
$$

At \(y=1\), it gives \((x,y,z)=(2,1,3)\), consistently with (4). The opposite factor \(\widetilde R=-\widetilde C_0\) changes the signs of \(R\) and \(S\) in (5), but not these character formulas.

## Finite-detour chart on the cut

The negative axis is a marking cut, not a collision of the four poles when \(q=-r\), \(0<r<1\). At that point the real order is

$$
(-1,-r,r,1),
$$

where the original \(q\)-pole is \(-r\) and the original \(-q\)-pole is \(r\).

Choose a basepoint \(b\in(r,1)\). Let \(c\) be the canonical \(e_2\)-column at \(-r\), continued to \(b\) with a fixed upper semicircle around \(r\). Let \(b_0\) be the canonical \(e_1\)-column at \(r\), and let \(d\) be the canonical \(e_1\)-column at \(1\), both continued along the right real interval. Define

$$
\widehat R=\det[c,d],\qquad
\widehat C_0=\det[b_0,c],\qquad
\widehat S=\det[b_0,d].
\tag{8}
$$

All paths may keep a fixed positive distance from the other poles. The central determinant in (8) can also be evaluated at zero by the two straight central segments.

Let \(\widehat C,\widehat B\) be the peripheral matrices of \(c,b_0\). Their ordered relation is \(D\widehat B\widehat C A=I\). Approaching the cut from above, the segment from \(q\) to the right interval passes above the pole \(-q\), so \(f_q^+=c\). The upper continuation of the original tuple is

$$
B^+=\widehat C^{-1}\widehat B\widehat C,
\qquad C^+=\widehat C.
$$

Approaching from below gives

$$
B^-=\widehat B,\qquad
C^-=\widehat B\widehat C\widehat B^{-1}.
$$

These are the inverse and forward half-Hurwitz actions, respectively, on the real-sorted pair. The column signs are fixed by the original analytic normalizations; there is no scalar gauge freedom.

Using the rank-one formulas,

$$
f_{-q}^+=\widehat C^{-1}b_0
=b_0-\kappa h\widehat C_0c,
\qquad
f_q^-=\widehat Bc
=c-\kappa\widehat C_0b_0.
$$

Hence the two principal boundary values are

$$
\boxed{
\begin{aligned}
R^+&=\widehat R,&
C_0^+&=\widehat C_0,&
S^+&=\widehat S-\kappa h\widehat C_0\widehat R,\\
R^-&=\widehat R-\kappa\widehat C_0\widehat S,&
C_0^-&=\widehat C_0,&
S^-&=\widehat S.
\end{aligned}
}
\tag{9}
$$

Equations (9) reproduce (2). They also provide a direct evaluator at the cut without shrinking a straight path toward an intermediate pole.

## Reciprocal chart with specified stems

Suppose a continuation enters the lower half-plane outside the unit disk. Set

$$
q'=\frac1q.
$$

Then \(q'\) is in the upper half-plane inside the unit disk. Under \(u=qv\),

$$
F_1(u;q)\,du=F_2(v;q')\,dv,\qquad
F_2(u;q)\,du=F_1(v;q')\,dv.
$$

The constant gauge

$$
G_h=\begin{pmatrix}0&1\\h&0\end{pmatrix}
$$

restores the same canonical family with \(h\) unchanged. The pole labels are permuted as \((A,B,C,D)\mapsto(B,A,D,C)\), but this bare permutation does not specify the based monodromy. The stem contribution is fixed as follows.

For any nonreal \(q\), evaluate

$$
c=f_q(0),\qquad d=f_1(0),
$$

using the radial segment from \(q\) to zero and the straight segment from \(1\) to zero. Their connecting triangle contains no other pole, so \(R=\det[c,d]\). With

$$
Q_h=\begin{pmatrix}0&1\\-h&0\end{pmatrix},
$$

the reflection \(u\mapsto-u\) gives \(f_{-q}(0)=Q_hc\) and \(f_{-1}(0)=-Q_hd/h\), along the reflected paths. Put

$$
J=\det[Q_hc,d].
$$

The straight segment from \(1\) to zero is above the \(q\)-pole when \(\operatorname{Im}q<0\), and below it when \(\operatorname{Im}q>0\). Relative to the prescribed upper stem,

$$
\boxed{
J=
\begin{cases}
S,&\operatorname{Im}q<0,\\
S+\kappa hC_0R,&\operatorname{Im}q>0.
\end{cases}
}
\tag{10}
$$

The second line follows because the lower continuation of \(f_1\) differs by \(C^{-1}\); its added column is \(\kappa hR f_q\). This is the braid factor missed by an unmarked permutation.

Write primed quantities at \(q'\). The scaling and canonical endpoint normalizations give

$$
c=\frac1hG_hd',\qquad d=G_hc'.
$$

It follows that \(R=R'\), \(J=J'\), and, if \(d'=(U,W)^{\mathsf T}\),

$$
C_0=U^2+\frac{W^2}{h}.
$$

Writing \(c'=(Y,V)^{\mathsf T}\), one also has

$$
C_0'=hY^2+V^2,\qquad
R'=YW-VU,\qquad
J'=hYU+VW,
$$

so

$$
C_0C_0'=R'^2+\frac{J'^2}{h}.
$$

Combine this with (10) and the exact determinant identity

$$
S'^2+\kappa hC_0'R'S'
=h(C_0'^2-R'^2)
$$

to obtain the lower-to-upper reciprocal chart:

$$
\boxed{
\begin{aligned}
R(q,h)&=R(q',h),\\
C_0(q,h)&=(x'-1)C_0(q',h)+\kappa R(q',h)S(q',h),\\
S(q,h)&=S(q',h)+\kappa hC_0(q',h)R(q',h),
\end{aligned}
}
\tag{11}
$$

where \(x'=2+\kappa^2hR(q',h)^2=x\). The derivation initially uses nonzero \(h,C_0'\); removable cases follow by analytic continuation.

The inverse form, useful for resetting an exterior lower-half-plane point into the principal interior upper-half-plane chart, is

$$
\boxed{
R'=R,\qquad
C_0'=C_0-\kappa RS,\qquad
S'=(x-1)S-\kappa hRC_0.
}
\tag{12}
$$

For an exterior point in the upper half-plane, the reciprocal point lies below and the corresponding transition has the inverse orientation.

At character level (12) is

$$
\boxed{
x'=x,\qquad
y'=(x^2-1)y+xz+8(1-x),\qquad
z'=8-z-xy.
}
\tag{13}
$$

It is the inverse full twist fixing \(x\). In the opposite half-plane the character action is

$$
(x,y,z)\longmapsto
\bigl(x,\ 8-y-xz,\ xy+(x^2-1)z+8(1-x)\bigr).
$$

Both orientations fix the first target \((2,1,3)\). More directly, if \(R=0\), (12) gives

$$
R'=0,\qquad C_0'=C_0,\qquad S'=S.
\tag{14}
$$

Thus an exterior first-class target in this chart would map to the same first-class target inside the principal unit disk, where it is excluded. Applied to the particular continued branch, this extends the target obstruction after its specified negative-cut crossing and subsequent exit from the unit disk. It does not identify arbitrary physical sheets or exclude either unresolved principal higher class without that continuation history.
