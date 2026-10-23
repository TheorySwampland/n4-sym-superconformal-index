# Transverse charge support at the Macdonald wall

Date: 2026-10-23. Batch 36. The original charge grading does not force positive second-nome corrections of degree proportional to \(N^2\) outside a bounded original charge box. The exact physical source has a sharp support cone with no rank factor in its first-nome cost. More strongly, at every even rank \(N\ge4\), the complete scalar residue at \(t=-p^{-a}\) has a nonzero coefficient whose transverse degree is \(aN^2/2-aN\), whose second scalar degree is zero, and whose first scalar and first-nome degrees are \(O_a(N)\). This holds for the complete unfiltered \(U(N)\) and \(SU(N)\) residues; lower Laurent orders cannot erase all such coefficients.

This is a support obstruction, not an entropy lower bound. The witness coefficient may be very small, and other scalar walls or the remaining contour can cancel this one wall's contribution to the full original index. No conclusion for either original polynomial filter is inferred by removing its insertion. The new deductions await independent review.

The [entry](../ENTRY.md) was reread in full. Inputs are the [complete physical source](macdonald-complete-source-nilpotent-trace-35.md), [slab insertion](slab.md#macdonald-insertion), [highest antipodal factorization](macdonald-antipodal-aggregate-factorization-34.md), and [complete principal-part theorem](macdonald-complete-antipodal-principal-part-35.md). The derivation below retains the physical relation between the nomes and scalar fugacities throughout.

## Coordinate and exact source

Fix an integer \(a\ge1\) and use

\[
t_0=-p^{-a},\qquad h=1-p^{2a}t^2,\qquad
u=p^av,\qquad q=\frac{tuz}{p}.
\tag{1}
\]

At \(h=0\), the last relation is \(q=-vz/p\). The entropy radii in question are

\[
|p|=|v|=\rho_N=e^{-\beta/N},\qquad \beta>0.
\tag{2}
\]

In particular, \(|q|=|z|\) at these radii; a power of the second nome does not by itself acquire a further small radial factor from \(p\) or \(v\).

Relative to the axis single letter \((t-p)/(1-p)\), the exact physical source alphabet is

\[
f-\frac{t-p}{1-p}=\frac{1-t}{1-p}B,
\qquad
B_n=p_n[B]
=\frac{u^n+z^n-(uz)^n-q^n}{1-q^n}.
\tag{3}
\]

All Adams operations act on all fugacities. The source operator on the homogeneous symmetric-function space \(\Lambda_d\) has diagonal entries \(p_\lambda[B]=\prod_i B_{\lambda_i}\), for \(\lambda\vdash d\). Its contraction with the complete finite-rank operator must still be performed; nilpotence outside the one-flavor eigenvalue band does not mean that this contraction vanishes.

## Sharp source support

For \(\lambda\vdash d\), a nonzero monomial \(p^e v^b z^D\) in \(p_\lambda[B]\) at the wall satisfies

\[
\boxed{
e=ab-(a+1)r,\qquad
\max(0,b-d,D-d)\le r\le\min(b,D,b+D-d)
}
\tag{4}
\]

for an integer \(r\). Consequently

\[
\boxed{|b-D|\le d\le b+D.}
\tag{5}
\]

In particular \(b,D\ge0\), and \(e\ge-b\). The source degrees entering a fixed original scalar coefficient are finite, but a bounded charge box allows \(d\asymp N^2\); (5) supplies no subquadratic cutoff.

To prove (4), expand each factor as

\[
B_n=(u^n+z^n-(uz)^n-q^n)\sum_{k\ge0}q^{kn}.
\tag{6}
\]

Let \(x,y,c,w\) denote the sums of part sizes whose numerator choices are respectively \(u^n,z^n,-(uz)^n,-q^n\), and let \(K\) be the total second-nome degree from the denominators. Then

\[
x+y+c+w=d,\qquad
r=w+K,\qquad
b=x+c+r,\qquad D=y+c+r.
\tag{7}
\]

Substitution of (1) gives \(e=a(x+c)-r=ab-(a+1)r\). The nonnegative quantities in (7) imply \(r\le b,D\), \(r\ge b-d,D-d\), and

\[
b+D-d-r=c+K\ge0,
\]

which proves (4).

The support inequalities are sharp for \(\lambda=(1^d)\). For every integer solution of (4), set \(t=b-r\), \(s=D-r\), and choose an integer

\[
\max(0,t+s-d)\le c\le\min(t,s,r+t+s-d).
\]

This interval is nonempty by (4). Then \(x=t-c\), \(y=s-c\), \(w=d-t-s+c\), and \(K=r-w\) are nonnegative and give a term of \(B_1^d\). Every term with the same \(b,D,r\) has sign

\[
(-1)^{c+w+r}=(-1)^{d-b-D+r},
\]

so these terms do not cancel.

For example, for every \(1\le d\le D\),

\[
\boxed{
[p^{-D}v^Dz^D]B_1^d
=(-1)^{D+d}\binom{D-1}{d-1}\ne0.
}
\tag{8}
\]

Here \(r=D\), all numerator choices are \(-q\), and the remaining \(D-d\) powers of \(q\) are distributed among the \(d\) geometric denominators. Before wall specialization the monomial is \(q^D=(tuz/p)^D\), with original charge vector

\[
(D,D,D,-D).
\tag{9}
\]

Thus \(D\asymp N^2\) lies inside a bounded original charge box, with no first-nome cost proportional to \(ND\). At (2), its joint \(p,v\) radial weight is exactly one. Equation (8) is only a source statement; it does not assume that an individual source degree survives contraction with a nilpotent block.

## Slab grading

The exact slab expansion gives a compatible statement without replacing the insertion by its degree alone:

\[
f-f_0
=\sum_{r\ge1}z^r\frac{(1-t)(1-u)(1-tu/p)}{1-p}
\left(\frac{tu}{p}\right)^{r-1}.
\tag{10}
\]

A plethystic term with multiplicities \(n_{n,r}\) has physical transverse degree and power-sum insertion size

\[
D=\sum_{n,r}nr\,n_{n,r},\qquad
H=\sum_{n,r}n\,n_{n,r}\le D.
\tag{11}
\]

At the wall, the common monomial factor in its scalar coefficient is

\[
(-1)^{D-H}v^{D-H}p^{-(D-H)}.
\tag{12}
\]

The remaining numerator factors, for each occurrence of mode \(n\), are

\[
(1-(-1)^np^{-an})(1-p^{an}v^n)
(1-(-1)^np^{-n}v^n),
\tag{13}
\]

with a denominator \(1-p^n\). Consequently its scalar \(v\)-degree \(b_s\) obeys

\[
D-H\le b_s\le D+H.
\tag{14}
\]

More explicitly, let \(A,C,G\in[0,H]\) be the weighted degrees selected from the nonconstant terms of the three respective factors in (13), and let \(L\ge0\) be the first-nome degree from the geometric denominators. Then

\[
\begin{aligned}
b_s&=D-H+C+G,\\
e_s&=-(D-H)-aA+aC-G+L,\\
e_s+b_s&=-aA+(a+1)C+L\ge-aH.
\end{aligned}
\tag{15}
\]

A thermal background degree \(b_0\ge0\) adds \(b_0\) to the flavor degree and \(ab_0\) to the nome degree. Thus an original coefficient of flavor degree zero forces \(H=D\), \(b_s=b_0=0\). It does not force \(D\) to be small. The exact Macdonald insertion still contains all partitions of size \(D\) allowed by its multiplication and norm factors.

## Complete highest-coefficient witness

Let \(N=2m\ge4\), and define the actual highest coefficient

\[
\mathcal T_N^G(u,z;p)
=\left.h^m I_N^G(t,u,z;p)\right|_{h=0}.
\tag{16}
\]

The original index is symmetric in its scalar flavors. Setting \(u=0\) therefore gives the Macdonald face with remaining scalar \(z\). The complete highest factorization yields

\[
\mathcal T_{2m}^U(0,z;p)
=\frac{z^{D_0}}{m!}R_a(z;p)^m,
\qquad D_0=2am(m-1)=\frac a2N^2-aN,
\tag{17}
\]

where

\[
R_a(0;p)=\frac{p^{2a(a+1)}}{(1+p^a)(p;p)_{2a}}.
\tag{18}
\]

It follows immediately that

\[
\boxed{
[u^0z^{D_0}p^{\ell_U}]\mathcal T_N^U=\frac1{m!},
\qquad \ell_U=a(a+1)N,
}
\tag{19}
\]

and no smaller first-nome degree occurs at this scalar coefficient.

For \(SU(N)\), divide by the complete physical abelian factor once. Because \(D_0\) is the smallest \(z\)-degree in (17), only its value at \(u=z=0\) enters this coefficient. Its reciprocal is

\[
\frac{(-p^{-a};p)_\infty}{(p;p)_\infty}
=p^{-a(a+1)/2}\prod_{r=1}^{a}(1+p^r)
\frac{(-1;p)_\infty}{(p;p)_\infty}
=2p^{-a(a+1)/2}(1+O(p)).
\tag{20}
\]

Therefore

\[
\boxed{
[u^0z^{D_0}p^{\ell_{SU}}]\mathcal T_N^{SU}=\frac2{m!},
\qquad \ell_{SU}=a(a+1)N-\frac{a(a+1)}2.
}
\tag{21}
\]

These are complete aggregate coefficients, not selected summands of the partition trace.

They also are genuine positive second-nome corrections in the independent \((u,q)\) expansion. If \(\widetilde{\mathcal T}_N^G(u,q;p)\) denotes the same highest coefficient in that chart, the physical relation gives

\[
[u^0z^D]\mathcal T_N^G
=\left(\frac{t_0}{p}\right)^D
[u^{-D}q^D]\widetilde{\mathcal T}_N^G.
\tag{22}
\]

Thus the right side of (19) or (21), before conversion to the physical chart, carries a compensating factor \((-1)^Dp^{(a+1)D}\). It cancels the factor from \(q^Du^{-D}\) exactly. Treating \(q^D\) as an independent positive original \(u\)-degree would lose this cancellation. Since \(N\ge4\), \(D_0>0\).

## Complete scalar residue

The highest-coefficient witness also forces a nonzero coefficient of the full local scalar residue, despite possible cancellations among its Laurent orders. Write

\[
J_N^G(h;u,z,p)=h^mI_N^G(t(h),u,z;p)
=\sum_{j\ge0}J_{N,j}^Gh^j.
\tag{23}
\]

For an integer first scalar charge \(k\ge0\), let

\[
\mathscr R_N^G(k;u,z,p)
=\mathop{\rm Res}_{t=t_0}t^{-k-1}I_N^G(t,u,z;p)\,dt.
\]

Since \(dt/t=-dh/[2(1-h)]\), this is exactly

\[
\mathscr R_N^G(k)
=-\frac{(-1)^kp^{ak}}2
[h^{m-1}]J_N^G(h)(1-h)^{-k/2-1}.
\tag{24}
\]

Normalize away its explicit nome monomial:

\[
P_N^G(k)=(-1)^kp^{-ak}\mathscr R_N^G(k)
=-\frac12\sum_{j=0}^{m-1}J_{N,j}^G
\frac{(k/2+1)_{m-1-j}}{(m-1-j)!}.
\tag{25}
\]

Here the rising factorial with subscript zero is one. Equation (25) is a polynomial in \(k\) of degree at most \(m-1\), with leading coefficient

\[
-\frac{J_{N,0}^G}{2^m(m-1)!}.
\]

For the forward difference \(\Delta P(k)=P(k+1)-P(k)\), all lower Laurent orders therefore disappear from the exact identity

\[
\boxed{\Delta^{m-1}P_N^G(0)=-\frac{J_{N,0}^G}{2^m}.}
\tag{26}
\]

Take the coefficient \(u^0z^{D_0}p^{\ell_G}\), where \(\ell_G\) is given by (19) or (21), and put \(c_U=1/m!\), \(c_{SU}=2/m!\). Equation (26) gives

\[
\sum_{k=0}^{m-1}\binom{m-1}{k}
[u^0z^{D_0}p^{\ell_G+ak}]\mathscr R_N^G(k)
=\frac{(-1)^m c_G}{2^m}\ne0.
\tag{27}
\]

Consequently at least one \(k\in\{0,\ldots,m-1\}\) has a nonzero complete scalar-residue coefficient at the original charge vector

\[
\boxed{(k,0,D_0,\ell_G+ak).}
\tag{28}
\]

The first and fourth charges are \(O_a(N)\), while \(D_0=aN^2/2-aN\). For every fixed box constant \(L>a/2\), all four coordinates lie in \([0,LN^2]\) for sufficiently large even \(N\). This rules out a structural argument that would remove every transverse degree of order \(N^2\) from bounded original charge boxes by first-nome or flavor grading.

Equation (27) concerns one complete scalar wall. It does not exclude cancellation with other walls or the remaining physical contour, and it supplies no exponential coefficient lower bound. The prescribed filtered residues require their own retained filter insertion. The useful structural cutoff that remains is the finite source-degree condition (5); quantitative bounds on that degree range still need the complete signed contraction.
