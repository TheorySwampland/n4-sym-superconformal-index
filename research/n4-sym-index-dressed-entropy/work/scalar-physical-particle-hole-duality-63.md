# Physical particle–hole duality at the coefficient level

Date: 2026-10-27. Batch 63. The finite-head particle–hole transformation is an exact involution of the original physical fugacities. Its bath factor simplifies to a ratio of four Euler products. Including the SU correction, both the resulting coefficient map and its inverse have subquadratic logarithmic cost through original transverse degree \(K=O(N^2)\).

Consequently complementary finite-head packets have equal original coefficient-prefix pressure. After an explicit invertible Euler dressing, their signed coefficients satisfy exact reflection in two centered charge coordinates. This is a macroscopic constraint on the packet rate, rather than another coarse coefficient upper bound.

The statement is confined to the finite-head packets. For a head of length \(L\asymp N^2\), complementation sends the physical sectors with at most \(N\) occupied levels to sectors with at least \(L-N\) occupied levels. Neither a rank-\(N\) canonical-trace identity nor capture for the assembled index follows from the packet identity alone.

## Physical involution and source degree

Keep
\[
h=1-\frac{(1-u)(1-v)}{(1-p)(1-q)},
\qquad
g=(1-x)h,
\qquad
pq=xuv.
\tag{1}
\]
Define the physical transformation
\[
\boxed{
\mathscr T:(x,u,v,p,q)\longmapsto
(x^{-1},p,q,u,v).
}
\tag{2}
\]
It preserves the balance relation and satisfies \(\mathscr T^2=1\). Direct substitution gives
\[
\boxed{
\mathscr T h
=1-\frac{(1-p)(1-q)}{(1-u)(1-v)}
=\frac{h}{h-1}.
}
\tag{3}
\]
No additional fugacity has been introduced.

Use \(x,u,v,p\) as the original independent variables, so \(q=xuv/p\). On their integer exponent lattice,
\[
\boxed{
(a,b,c,d)\longmapsto
(c-a,\ c+d,\ c,\ b-c).
}
\tag{4}
\]
This is an involutive unimodular map. In particular,
\[
H=b+c+d,\qquad c
\quad\hbox{are invariant},
\tag{5}
\]
while
\[
a-\frac c2\longmapsto-\left(a-\frac c2\right),
\qquad
b-\frac H2\longmapsto-\left(b-\frac H2\right).
\tag{6}
\]
Thus the transformation preserves the original transverse truncation exactly. It changes an exterior scalar modulus \(R\) to \(R^{-1}\); the coefficient comparison below keeps track of that change rather than identifying two integration contours.

## Complete finite-head packet

Let the head be \(\{0,\ldots,L-1\}\), let \(S\) be any occupation set, and let \(S^c\) be its complement in this head. Use the normalized diagonal coefficients from [batch 62](scalar-full-source-pinched-coefficient-bound-62.md),
\[
r_\nu(S)
=\left\langle S\left|
\frac{\mathsf C_\nu}{\prod_m m^{\nu_m}\nu_m!}
\right|S\right\rangle,
\qquad D(\nu)=\sum_m m\nu_m.
\]
Define the boundary series and its complete SU packet by
\[
\mathscr B_S(h)=\sum_\nu r_\nu(S)\prod_mh_m^{\nu_m},
\qquad
\mathscr O_S=\operatorname{PE}[-g]\,\mathscr B_S(h).
\tag{7}
\]
All identities below involving complementation are taken through \(H\le K\le L\). This is sufficient because every monomial of \(h_m\) has original degree at least \(m\), so terms with \(D(\nu)>L\) cannot enter the prefix.

The exact finite-head binomial identity gives
\[
\mathscr B_S(h)
=\mathcal E_h\,
\mathscr B_{S^c}\!\left(\frac{h}{h-1}\right)
\pmod{H>K},
\qquad
\mathcal E_h=\prod_{m\ge1}(1-h_m)^{-1}.
\tag{8}
\]
Its geometric factor should not be estimated by an unsigned majorant of \(h\) before the physical substitution. Equation (1) gives the exact signed cancellation
\[
\boxed{
\mathcal E_h
=
\frac{(p;p)_\infty(q;q)_\infty}
{(u;u)_\infty(v;v)_\infty},
\qquad
\mathscr T\mathcal E_h=\mathcal E_h^{-1}.
}
\tag{9}
\]
This is a ratio of ordinary Euler products, with no rank dependence.

Restoring the SU factor produces the full physical packet relation
\[
\boxed{
\mathscr O_S
=\mathcal C_{\mathscr T}\,
\mathscr T\mathscr O_{S^c}
\pmod{H>K},
\qquad
\mathcal C_{\mathscr T}
=\mathcal E_h\,
\operatorname{PE}[-g+\mathscr T g].
}
\tag{10}
\]
The scalar factor is an invertible unit of the original \(H\)-graded series ring. It satisfies
\[
\mathscr T\mathcal C_{\mathscr T}
=\mathcal C_{\mathscr T}^{-1}.
\tag{11}
\]
In particular, the SU correction has not been moved into an unspecified normalization.

## An exact Euler dressing

Let
\[
\mathcal G
=(u;u)_\infty(v;v)_\infty\operatorname{PE}[g].
\tag{12}
\]
Then
\[
\mathcal G\,\mathcal C_{\mathscr T}
=\mathscr T\mathcal G.
\]
The dressed packet therefore has exact coefficient reciprocity:
\[
\boxed{
\widehat{\mathscr O}_S
:=\mathcal G\mathscr O_S
=(u;u)_\infty(v;v)_\infty\,\mathscr B_S(h),
\qquad
\widehat{\mathscr O}_S
=\mathscr T\widehat{\mathscr O}_{S^c}
\pmod{H>K}.
}
\tag{13}
\]
The dressing and its inverse have constant term one. No square root or branch choice is needed. It is a specified change of packet normalization; the raw packet is still (7).

There is also a useful equivalent normalization:
\[
\frac{\operatorname{PE}[g]}
{(p;p)_\infty(q;q)_\infty}\,\mathscr O_S
=\frac{\mathscr B_S(h)}
{(p;p)_\infty(q;q)_\infty}.
\tag{14}
\]
It has the same reciprocity. The two dressings differ by the \(\mathscr T\)-invariant product of all four Euler factors. The remaining formulas use (13).

## Original coefficient cone

An intrinsic monomial in the four transverse letters has the unique form
\[
u^Uv^Vp^Pq^Q
=x^Q u^{U+Q}v^{V+Q}p^{P-Q},
\qquad U,V,P,Q\ge0.
\tag{15}
\]
Thus
\[
(U,V,P,Q)=(b-a,\ c-a,\ d+a,\ a),
\qquad
U+V+P+Q=H.
\tag{16}
\]
Both the boundary series and the dressed packet (13) lie in this cone. In particular,
\[
\boxed{
\max(0,-d)\le a\le\min(b,c),
\qquad
0\le a\le c\le H.
}
\tag{17}
\]
The involution simply permutes the four nonnegative exponents:
\[
(U,V,P,Q)\longmapsto(P,Q,U,V).
\tag{18}
\]
The number of possible original lattice points at fixed \(H\) is exactly
\(\binom{H+3}{3}\). The signed coefficients need not be positive.

The raw SU packet may have additional scalar powers from \(1-x\). Every such extra power costs at least one unit of \(H\). Its support therefore obeys
\[
\max(0,-d)\le a\le\min(b,c)+H.
\tag{19}
\]
After applying \(\mathscr T\), negative scalar powers down to order \(-H\) are allowed. They are part of the coefficient identity, not a new physical scalar-charge sector.

These support statements are \(O(H)\) bounds for a finite-head packet. The scalar thermal polynomial in the assembled numerator can carry much larger powers. Equation (17) is not a capture theorem for that numerator.

## Subquadratic cost of the physical map

For an original series \(F\), use the complete scalar-weighted prefix norm
\[
\|F\|_{R,\le K}
=
\sum_{\substack{a,b,c,d\\0\le b+c+d\le K}}
|[x^au^bv^cp^d]F|\,R^a.
\tag{20}
\]
The same arguments apply to a diagonal packet family, with the maximum over its occupation labels inside the coefficient norm.

First, the Euler bath (9) and its inverse have the bound
\[
\log\|\mathcal E_h^{\pm1}\|_{R,\le K}
\le C\sqrt{K+1}+K\log R,
\qquad R\ge1.
\tag{21}
\]
For example, replacing every numerator factor by its bosonic majorant gives a four-color partition product. The scalar power in any intrinsic monomial is at most \(H\), accounting for the displayed radial factor.

The source letters \(h\) and \(\mathscr T h\) have the same unsigned degree majorant
\[
\overline h(t)=\frac{4t+2t^2}{(1-t)^2}.
\]
The estimate
\[
\sum_{m\ge1}\frac{\overline h(e^{-m\eta})}{m}
\le\frac{6\zeta(3)}{\eta^2}
\]
and transverse-prefix optimization imply
\[
\log\|\operatorname{PE}[\pm g]\|_{R,\le K},
\quad
\log\|\operatorname{PE}[\pm\mathscr T g]\|_{R,\le K}
\le
C(K+1)^{2/3}+2K\log R.
\tag{22}
\]
The scalar exponent contributed by each letter is bounded in absolute value by twice its original degree. Thus the estimate includes both the negative powers in the transformed source and the original relation \(q=xuv/p\).

Equations (21)–(22) give, uniformly in the head and occupation set,
\[
\boxed{
\log\|\mathcal C_{\mathscr T}^{\pm1}\|_{R,\le K}
\le C(K+1)^{2/3}+5K\log R.
}
\tag{23}
\]
More directly, the dressing in (12) and its inverse satisfy
\[
\log\|\mathcal G^{\pm1}\|_{R,\le K}
\le C(K+1)^{2/3}+2K\log R.
\tag{24}
\]
These are original coefficient norms of the signed physical factors, with absolute values taken only for the bound.

For an intrinsic series in the cone (17), the exponent change in (4) is
\[
a'-a=c-2a=V-Q,
\qquad |a'-a|\le H.
\]
Consequently the exact dressed reciprocity gives
\[
R^{-K}\|\widehat{\mathscr O}_{S^c}\|_{R,\le K}
\le
\|\widehat{\mathscr O}_{S}\|_{R,\le K}
\le
R^{K}\|\widehat{\mathscr O}_{S^c}\|_{R,\le K}.
\tag{25}
\]
Apply (24) in both directions to recover the raw packets. Enlarging the absolute constant if necessary,
\[
\boxed{
e^{-E_{K,R}}\|\mathscr O_{S^c}\|_{R,\le K}
\le
\|\mathscr O_S\|_{R,\le K}
\le
e^{E_{K,R}}\|\mathscr O_{S^c}\|_{R,\le K},
\qquad
E_{K,R}=C(K+1)^{2/3}+5K\log R.
}
\tag{26}
\]
This is an invertible comparison in the quotient by \(H>K\), not a lower bound obtained by reversing a gauge projection.

At the original scale \(R_N=e^{\kappa/N^2}\) and \(K_N=O(N^2)\),
\[
E_{K_N,R_N}=o(N^2).
\]
Hence any sequences of complementary packets with \(L_N\ge K_N\) have equal coefficient-prefix pressure:
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\|\mathscr O_{S_N}\|_{R_N,\le K_N}
=
\limsup_{N\to\infty}\frac1{N^2}
\log\|\mathscr O_{S_N^c}\|_{R_N,\le K_N}.
}
\tag{27}
\]
The constants are uniform, so (26)–(27) also hold for a whole occupation family and its complementary family. The number of available original coefficients is polynomial in \(K\); replacing the coefficient \(\ell^1\) norm by the corresponding \(\ell^2\) norm or largest coefficient does not change this quadratic pressure.

## Exact centered window relation

Write \(\widehat o_S(a,b,c,d)\) for the original coefficient of the dressed packet. The complete signed identity (13) says
\[
\boxed{
\widehat o_S(a,b,c,d)
=
\widehat o_{S^c}(c-a,c+d,c,b-c),
\qquad H\le K\le L.
}
\tag{28}
\]
Fix integers \(H,c\), and let \(I,J\) be arbitrary sets in the respective half-integer centered lattices. Define
\[
\mathcal M_S^{H,c}(I,J;R)
=
\sum_{\substack{a-c/2\in I\\b-H/2\in J}}
\left|\widehat o_S(a,b,c,H-b-c)\right|
R^{a-c/2}.
\tag{29}
\]
Then
\[
\boxed{
\mathcal M_S^{H,c}(I,J;R)
=
\mathcal M_{S^c}^{H,c}(-I,-J;R^{-1}).
}
\tag{30}
\]
The same equality holds for squared coefficient mass with the corresponding squared weight. It also holds without absolute values, as a signed coefficient bijection.

For \(H=O(N^2)\) and \(R_N=e^{\kappa/N^2}\), switching \(R_N\) to \(R_N^{-1}\) in this window changes its mass by at most \(e^{O(1)}\). Thus (30) is an equality of macroscopic window exponents for the two dressed packets.

At the balanced benchmark transverse charge, with \(6N^2\le K\le L\), it specializes to
\[
\boxed{
\widehat o_S(a,3N^2,3N^2,0)
=
\widehat o_{S^c}(3N^2-a,3N^2,3N^2,0).
}
\tag{31}
\]
The reflection center is \(a=3N^2/2\). Both sides are coefficients in the unchanged original variables. The Euler dressing is explicitly specified in (12)–(13).

Multiplication by \(\mathcal G\) can shift a charge by \(O(K)\), even though its total prefix cost is subquadratic. Therefore (30) does not automatically become same-window reciprocity for the raw SU packet. What transfers to the raw packet without an additional convolution argument is the global-prefix pressure equality (27).

## Rank ceiling of the packet argument

Suppose both an occupation set and its complement must lie in sectors with at most \(N\) particles. Then
\[
|S|\le N,\quad |S^c|\le N
\quad\Longrightarrow\quad
L\le2N.
\tag{32}
\]
The finite-head identity is only established through boundary degree \(D\le L\). Thus a use of particle–hole duality that stays inside these two rank-\(N\) sector families reaches only \(D\le2N\). This is already a subquadratic boundary window under [batch 62](scalar-full-source-pinched-coefficient-bound-62.md).

Conversely, when \(D\asymp N^2\) requires \(L\gtrsim N^2\), a packet with \(|S|\le N\) is mapped to \(|S^c|\ge L-N\), well outside the original sector family. The exact physical coefficient transformation and its low-cost inverse do not remove this rank change. A canonical-trace identity involving the complementary bath, or another estimate in that large complementary sector, is needed before the packet relation can imply a signed lower bound or scalar capture for the original index.
