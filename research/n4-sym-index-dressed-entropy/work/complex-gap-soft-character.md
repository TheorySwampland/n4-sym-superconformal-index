# Monodromy character of the soft four-cusp connection

This note fixes the topology and the independent global character conditions for the [soft four-cusp system](complex-gap-soft-fuchsian.md). It separates local residue information from the based monodromy matrices and explains an apparent ambiguity between two orderings of the modular target.

Write \(q=e^{-\pi a}\), with \(q\ne0,\pm1\), and

$$
\psi'=A(u)\psi,\qquad
A(u)=g
\begin{pmatrix}
0&\displaystyle\frac1{u-1}-\frac1{u+q}\\[5pt]
\displaystyle\frac1{u-q}-\frac1{u+1}&0
\end{pmatrix}.
$$

The discussion assumes \(g\ne0\), as holds for a regular soft moment curve. All four local monodromies are nonidentity unipotents with trace \(+2\). Their matrices in one common basis still depend on the global connection.

## Marking of the covering

First take \(0<q<1\) to specify paths, then transport the marking when \(q\) is continued without a pole collision. On the original sphere the ordered points are

$$
0,\quad q,\quad q^{-1},\quad\infty.
$$

Choose positive peripheral generators \(a,b,c,d\), respectively, with

$$
abcd=1,\qquad
\rho(a)=T,\quad \rho(b)=S,\quad
\rho(c)=-S,\quad \rho(d)=T^{-1},
$$

where

$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
L=STS^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
$$

The cover

$$
z=\frac{q^{-1}u^2-q}{u^2-1}
$$

branches over \(q,q^{-1}\). Its sheet character takes \(b,c\) to the nontrivial element of \(\mathbb Z/2\), and \(a,d\) to the identity.

Use coset representatives \(1,b\). The relevant subgroup generators are

$$
\alpha=bab^{-1},\qquad
\beta=bdb^{-1},\qquad
h=b^2,\qquad
k=cb^{-1},\qquad
\ell=bc.
$$

Rewriting the sphere relation and its \(b\)-conjugate gives

$$
a\ell d=1,\qquad \alpha hk\beta=1,
$$

while the two ramification loops are \(h=b^2\) and \(k\ell=c^2\). Their spin holonomies are both \(-I\). The scalar twist used to remove them has sign \(-1\) on these two loops and \(+1\) on the four cusp loops. After twisting and filling the two ordinary branch preimages,

$$
h=1,\qquad k\ell=1.
$$

It follows that \(\ell=\beta\alpha\), and the four-cusp relation becomes

$$
\boxed{\quad a\,\beta\,\alpha\,d=1.\quad}
$$

Choose the first sheet so that \(a,d\) correspond to \(u=q,1\). Then \(\alpha,\beta\) correspond to \(u=-q,-1\). The resulting marking and target matrices are

$$
\begin{array}{c|cccc}
\text{pole order}&q&-1&-q&1\\
\hline
\text{matrix}&T&L^{-1}&L&T^{-1}.
\end{array}
$$

This tuple is valid, but its pole order is not \((-1,-q,q,1)\).

To reach the latter order, carry the first cusp past the next two by the Hurwitz operation

$$
(A,B)\longmapsto(B,B^{-1}AB).
$$

The two steps are

$$
\begin{aligned}
(T,L^{-1},L,T^{-1})
&\longmapsto
(L^{-1},LTL^{-1},L,T^{-1})\\
&\longmapsto
(L^{-1},L,T,T^{-1}).
\end{aligned}
$$

Thus a consistent real-line marking is

$$
\boxed{
(M_{-1},M_{-q},M_q,M_1)
=(L^{-1},L,T,T^{-1}).
}
$$

In this marking the inverse partners are \((-1,-q)\) and \((q,1)\), each consisting of one lift of zero and one lift of infinity. The two lifts of the same original cusp are not inverse partners:

$$
\operatorname{tr}(M_{-q}M_q)
=\operatorname{tr}(LT)=1,
\qquad
\operatorname{tr}(M_{-1}M_1)=1.
$$

This also has a geometric check. A circle \(q<|u|<1\) encloses the two zero-cusp lifts and one filled branch point. Its image traverses twice a base loop surrounding zero and one half-exponent point. Including the scalar twist, its target holonomy is conjugate to \(-(TS)^2=TL\), whose trace is \(1\).

For complex \(q\), the displayed matrices refer to the continued marking. Replacing that continuation by a fresh collection of paths can braid the tuple. A comparison of numerical or analytic monodromies must use the same transported marking.

## Exact character conditions

For the ordered tuple \((M_1,M_2,M_3,M_4)\) associated with \((-1,-q,q,1)\), put

$$
x=\operatorname{tr}(M_1M_2),\qquad
y=\operatorname{tr}(M_2M_3),\qquad
z=\operatorname{tr}(M_1M_3).
$$

All four local traces are \(2\), and \(M_1M_2M_3M_4=I\). The elementary \(SL_2\) trace identity

$$
\operatorname{tr}(AB)+\operatorname{tr}(AB^{-1})
=\operatorname{tr}(A)\operatorname{tr}(B)
$$

gives the Fricke relation

$$
\boxed{
F(x,y,z)=x^2+y^2+z^2+xyz-8(x+y+z)+28=0.
}
$$

The modular target is

$$
\boxed{\quad(x,y,z)=(2,1,3).\quad}
$$

Only two scalar character equations are needed, set-theoretically:

$$
\boxed{\quad x=2,\qquad y=1.\quad}
$$

Indeed,

$$
F(2,y,z)=(y+z-4)^2,
$$

so \(z=3\) follows. In the nonidentity unipotent class, these equations also force the actual inverse-pair condition, rather than merely matching traces.

Here is a direct proof. The condition \(\operatorname{tr}(M_1M_2)=2\) forces two nonzero nilpotent parts to have the same kernel. After a simultaneous conjugation, write

$$
M_1=I+aE_{12},\qquad M_2=I+bE_{12},\qquad ab\ne0,
$$

and

$$
M_3=I+\begin{pmatrix}n&r\\s&-n\end{pmatrix},
\qquad n^2+rs=0.
$$

Then \(y=1\) says \(bs=-1\), so \(s\ne0\). The fourth local trace gives

$$
2=\operatorname{tr}(M_4)
=\operatorname{tr}(M_1M_2M_3)
=2+(a+b)s.
$$

Therefore \(a+b=0\), and

$$
M_1M_2=I,\qquad M_4=M_3^{-1}.
$$

The remaining nonzero product \(bs=-1\) fixes the pair of noncommuting unipotents up to simultaneous conjugacy. Concretely, an upper triangular conjugation removes \(n\), and a diagonal conjugation normalizes one off-diagonal entry; the other is then fixed by \(bs=-1\). This gives the displayed modular target. Also,

$$
z=\operatorname{tr}(M_2^{-1}M_3)=4-y=3.
$$

Thus these two equations suffice for the based \(SL_2\) monodromy matching, with the fixed local signs and marking. They do not suffice to reconstruct the original inverse Cauchy transform or its moment normalization.

## The doubled trace condition

Calling \(x=2\) and \(y=1\) two scalar conditions does not mean that their differentials are independent at the target. The character surface is smooth there, but

$$
\nabla F(2,1,3)=(-1,0,0).
$$

Consequently \(dx\) vanishes on its tangent plane. With

$$
X=x-2,\qquad Y=y-1,\qquad Z=z-3,
$$

the exact local equation is

$$
F=-X+X^2+(Y+Z)^2+X(3Y+Z)+XYZ.
$$

Near the target, \(X\) is an analytic unit times \((Y+Z)^2\). The divisor \(x=2\) is therefore doubled in this trace description.

This has a practical implication. If a determinant of canonical local eigenvectors is available and its square is proportional to \(x-2\), the unsquared determinant is the appropriate equation for the first matching condition. A zero derivative of the squared trace condition is forced by the character geometry and does not itself diagnose an additional degeneracy of the connection.

## Exact symmetry and its limit

Let

$$
Q=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

Direct substitution into the rational coefficient matrix gives

$$
(-u)^*(A\,du)=Q(A\,du)Q^{-1},
\qquad
(q/u)^*(A\,du)=P(A\,du)P^{-1}.
$$

The two base involutions commute. Their determinant-one lifts \(Q\) and \(iP\) square to \(-I\) and anticommute. The third base involution is their product \(u\mapsto-q/u\). All these relations hold for arbitrary admissible \(q,g\); they do not require modular monodromy matching.

They permute the four poles by the Klein four double transpositions. On the standard separating-curve character coordinates, these double transpositions preserve the three pair partitions, with the path conjugations included. Since all local traces are equal, they supply no additional scalar character equation beyond the usual trace relation. In particular, the symmetry does not by itself reduce the modular target to a single independent matching condition.

There is also a constant gauge equivalence under \(g\mapsto-g\), obtained with \(\operatorname{diag}(1,-1)\). Thus all unframed monodromy characters depend on \(g^2\), although a chosen local eigenvector determinant can retain a sign.

No local surjectivity of the \((q,g)\)-to-character map has been assumed. The subsequent [central-circle coercivity argument](complex-gap-central-coercivity.md) excludes these two target conditions throughout the regular first-strip marking. Different continuation markings, and the additional inverse-moment and physical contour requirements there, remain outside that result.
