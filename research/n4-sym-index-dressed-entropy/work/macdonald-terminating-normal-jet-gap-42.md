# Normal information missing from the terminating highest current

Date: 2026-10-25. Batch 42, starting from baseline `7e217b7`. The [complete terminating-current theorem](macdonald-terminating-highest-current-42.md) determines the highest normal coefficient for arbitrary finite insertions. Its matched terminating slices, even when all depths are used, do not by themselves determine the lower normal coefficients at a fixed wall. All matched wall points satisfy the same relation \(tu+p=0\). Multiplication by a power of this scalar polynomial is invisible to every such highest observation but changes a prescribed lower normal coefficient.

This is an exact information loss within the module of scalar-polynomial insertions of the actual physical current. It is not a lower bound on the physical current or a claim that additional index identities cannot recover its missing coefficients. A separate rank-two calculation below records a nonzero lower coefficient of the actual source on the terminating slice.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. All calculations are analytic; no numerical computation is used. The deductions await independent review.

## The common vanishing factor

At depth \(a\), use

\[
t_a(s)=-p^{-a}s,\qquad u_a=p^{a+1},\qquad h=1-s^2,
\qquad m=\lfloor N/2\rfloor.
\tag{1}
\]

Every matched highest-current point has

\[
t_a(1)u_a=-p.
\tag{2}
\]

For a physical current \(J_N(t,u;p)\) with the established pole ceiling, define its cleared germ on this slice by

\[
V_a(h)=h^mJ_N(t_a(s),u_a;p).
\tag{3}
\]

This applies in particular to the complete face index with any fixed finite gauge insertion, coefficientwise for the physical transverse source. Multiplication by a scalar polynomial in the fugacities remains an allowed insertion into that same physical functional.

For every integer \(r\ge1\), the identity

\[
\boxed{
(tu+p)^r\big|_{(t,u)=(t_a(s),u_a)}
=p^r(1-s)^r
=\frac{p^rh^r}{(1+s)^r}
}
\tag{4}
\]

holds throughout the normal coordinate. Consequently the inserted physical current \(J_N^{(r)}=(tu+p)^rJ_N\) obeys

\[
\boxed{
\begin{aligned}
\operatorname{Top}_aJ_N^{(r)}&=0\qquad\text{for every matched depth }a,\\
[h^j]\bigl(h^mJ_N^{(r)}\bigr)&=0\qquad(0\le j<r),\\
[h^r]\bigl(h^mJ_N^{(r)}\bigr)&=\left(\frac p2\right)^r\operatorname{Top}_aJ_N.
\end{aligned}
}
\tag{5}
\]

When the uninserted top coefficient is nonzero, (5) exhibits a nonzero normal jet annihilated by every matched highest observation. The obstruction is present for an arbitrarily large set of matched depths, not merely for an insufficient finite interpolation set. Thus a reconstruction based only on these measurements is noninjective before any estimate of an inverse or its norm is considered.

For \(m\ge2\), take \(r=m-1\). The scalar residue at the fixed wall contracts the cleared germ with

\[
[h^{m-1}](1-h)^{-k/2-1}V_a(h).
\tag{6}
\]

The inserted current in (5) changes (6) by exactly
\((p/2)^{m-1}\operatorname{Top}_aJ_N\), while all its matched highest observations vanish. The scalar prefactor converting (6) into the residue is the same as for the original current. The insertion degree is only \(m-1=O(N)\): expanding \((tu+p)^{m-1}\) shifts original fugacity degrees by at most \(O(N)\). Hence this missing normal information is not associated with a degree larger than the prescribed quadratic charge scale.

These facts do not assert nonuniqueness of the original index as a physical object. They say that its highest-current data on the matched terminating slices do not alone provide a bounded inverse for the missing normal-jet map. Additional equations or off-slice information would be needed to remove the kernel (5).

## Keeping the wall fixed changes the contact problem

One may instead fix the wall depth \(a\) and vary the integer terminating scalar \(u=p^{b+1}\). The face kernel is still finite:

\[
K_{a,b,s}(r)
=\frac{(r;p)_{b+1}}{(-p^{-a}sr;p)_{b+1}}
=\prod_{j=0}^b\frac{1-p^jr}{1+sp^{j-a}r}.
\tag{7}
\]

The denominator colors in the directed-flow proof are now \(a-j\), \(0\le j\le b\). For \(b>a\), both positive and negative colors occur. A directed cycle can then have zero total color without having only zero-color edges. For example, a two-cycle with colors \(+1\) and \(-1\) has the same divisor \(1-s^2\) and has a radial split at the wall. The one-sign cycle argument of the matched theorem no longer applies.

For \(b<a\), every color is strictly positive, so the finite directed-flow denominator bound has no scalar pole at \(s=1\); its highest coefficient at this wall is zero. The useful nonzero matched datum is \(b=a\). Nearby integer slices above it require a new contact calculation with their radial colors. They are not additional instances of the already-proved free-pair theorem at the same wall.

## An actual first lower source coefficient

The difference between highest and lower normal information occurs in the actual source, without adding a scalar multiplier. Take \(a=1\), \(N=2\), \(u=p^2\), and let

\[
r=Z_1/Z_2,\qquad R=r+r^{-1},\qquad X_1=2+R,
\qquad
c_1(s)=\frac{1-p}{(1+s)(1+s/p)}.
\tag{8}
\]

The directed-root product is

\[
K_{1,s}(r)K_{1,s}(r^{-1})
=\frac{2-R}{1+s^2+sR}\,
\frac{1+p^2-pR}{1+s^2/p^2+(s/p)R}.
\tag{9}
\]

The complete moment \(\mathcal I_{2,1}[X_1]\) has zero highest coefficient by the contact theorem, and is regular at \(s=1\). Its value there can be computed from

\[
X_1\frac{2-R}{1+s^2+sR}
\longrightarrow 2-R.
\tag{10}
\]

Here passage through the complete constant term is legitimate. Subtract the right side of (10); the difference is

\[
\frac{(1-s)(2-R)(1+s+R)}{1+s^2+sR}.
\tag{11}
\]

The continued constant term of (11), including the second factor of (9), has at most a simple zero-color pole. After removing its factor \(1-s\), its residue is the numerator evaluated at \(s=1,r=-1\), which is zero. Thus its entire contribution tends to zero. The positive-color denominator introduces no pole at \(s=1\). This argument retains the original continuation and does not choose the unit torus at the exterior value \(s/p>1\).

For an independent variable \(v\), expansion initially at \(|v|<1\) gives

\[
\operatorname{CT}_{r}\frac{r^j}{(1+vr)(1+v/r)}
=\frac{(-v)^{|j|}}{1-v^2}.
\tag{12}
\]

Its rational continuation yields

\[
\operatorname{CT}_{\mathrm{phys}}
\frac{(2-R)(1+p^2-pR)}{(1+vr)(1+v/r)}
=\frac{2\left(1+p^2+p(1+v)\right)}{1-v}.
\tag{13}
\]

Set \(v=p^{-1}\) after this continuation and include the exact factor \(c_1(1)^2/2\). The result is

\[
\boxed{
\mathcal I_{2,1}[X_1]\big|_{s=1}
=-\frac{p^3(1-p)(p^2+p+2)}{4(1+p)^2}.
}
\tag{14}
\]

It is nonzero for real \(0<p<1\), although the top functional annihilates \(X_1\).

On the balanced physical chart \(q=-sz\), the coefficient of the first transverse source at the wall is

\[
[z]E_{mathrm{relative}}\big|_{s=1}
=2\left(2+p+p^{-1}\right)X_1.
\tag{15}
\]

The scalar multiplier is holomorphic in \(s\), and the moment (14) is regular. Therefore the actual full auxiliary source satisfies

\[
\boxed{
[h^1z^1]\left(h\,\mathcal I_2^U(t=-p^{-1}s,u=p^2,z;p)\right)
=-\frac{p^2(1-p)(p^2+p+2)}2.
}
\tag{16}
\]

Its highest transverse coefficient \([h^0z^1]\) is zero. At rank two the scalar residue uses only the highest normal coefficient; (16) is a concrete lower-normal witness, not a higher-rank residue estimate. The full-rank conclusion about information missing from highest observations is instead the exact insertion identity (5).
