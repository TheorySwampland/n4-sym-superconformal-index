# Coarse flux factorization and its seam boundary matrix

Date: 2026-10-25. On the exact pointwise stationary coarse contour, a common displacement factors through its flux \(q=\rho u\). The complete interior linearized operator is the uniform cotangent derivative \(-4\pi^2|D|\) plus an analytic source operator of Euclidean norm below \(3/8\). Color transport adds explicit seam data; omitting it would leave spurious interior kernels.

For zero-trace displacements satisfying the finite-part condition

\[
q(z)-u_j\rho(z)\longrightarrow0
\quad\text{at every seam }z_j,
\]

the kernel is trivial, uniformly for all \(M\ge8\) and the original regulators. In particular this applies to displacements with bounded relative strain near the seams. The seam values obey a finite matrix equation whose bare part is \(I+iB_M\), with \(B_M\) real symmetric. The complete-source perturbation has norm less than one percent of this matrix's minimum singular value, giving a seam-matrix inverse below \(1.02\).

The finite-part condition is an explicit domain hypothesis in the theorem below; continuity or an \(L^2\) trace condition alone does not imply it. The subsequent [global weak Green identity](finite-beta-coarse-weak-green-injectivity-39.md) derives this condition for arbitrary mass-\(L^2\) weak kernels on the exact contour and hence closes that precise domain issue. Neither note treats the optional compact detour or proves the growing-stage particle inverse. The new deductions await separate independent review.

## Exact folded representation

Fix \(M\ge8\) and keep an original regulator \(\delta=\delta_N\) throughout; the bounds are uniform in that allowed regulator family. Let \(\Gamma_M\) be the exact one-period folded coarse contour, divided at the seams

\[
z_j=j/M,\qquad j\in\mathbb Z/M\mathbb Z.
\tag{1}
\]

On arc \(j\), the conditional probability of lift one is \(x_j=(j+1/2)/M\). Define the conditional lifted coordinate

\[
d(z)=z-x_j.
\tag{2}
\]

It is a periodic sawtooth on the folded contour: its jump at every seam, including the wrapped seam, is \(-1/M\). The density satisfies \(\rho(z)\,dz=dt\), where \(t\) is the positive uniform mass parameter. Its mass is one and its mean conditional lifted coordinate is zero. Thus \(\mu:=\int d\rho\,dz=0\).

Write the complete smooth source as

\[
S_\delta(s)=h_\delta(s)+s h_\delta'(s)+v_\delta'(s).
\tag{3}
\]

The functions \(h_\delta,v_\delta\) are the full periodic Fourier series from the preceding physical notes. Integer lift transport in (3) gives the exact conditional averaged force

\[
\boxed{
\overline f(z)
=2\pi\mathsf H\rho(z)+2\pi i[d(z)-\mu]
+(h_\delta+v_\delta')*\rho(z)
+d(z)h_\delta'*\rho(z)
-h_\delta'*(d\rho)(z)=0.
}
\tag{4}
\]

Here \(\mathsf Hq(z)=\operatorname{PV}\int_{\Gamma_M}\cot\pi(z-w)q(w)\,dw\), and stars denote the corresponding periodic analytic convolution. Equation (4) is the [exact pointwise coarse equilibrium](finite-beta-varying-coupling-cell-continuation-35.md), written with its two transported densities \(\rho\) and \(d\rho\). It includes every source mode; the integer-lift term in \(S_\delta\) is essential for its last two terms.

## Transport and exact interior factorization

Let \(u(z)\) be a common displacement of both lift colors and put

\[
q=\rho u,\qquad \overline q=\int_{\Gamma_M}q(z)\,dz.
\tag{5}
\]

The zero-trace tangent condition is \(\overline q=0\). Since each mass element and its color label are transported together, their Eulerian density variations are exactly

\[
\boxed{
\delta\rho=-q',
\qquad
\delta(d\rho)=q-(dq)',
\qquad
\delta\mu=\overline q.
}
\tag{6}
\]

The second identity includes color-interface transport. It should not be replaced by multiplying a delta-function variation of \(d\) by the logarithmically divergent density.

On the interior of an arc, \(d'(z)=1\). The material evaluation term in the variation of (4) is consequently \(u(z)\overline f'(z)=0\). Insert (6) in the density terms and integrate by parts against the analytic kernels. This gives

\[
\boxed{
\mathcal L_M u
=-2\pi\partial_z\mathsf Hq+\mathcal E_dq-2\pi i\overline q,
\qquad z\ne z_j,
}
\tag{7}
\]

where

\[
\boxed{
\mathcal E_dq
=-(2h_\delta'+v_\delta'')*q
-d\,h_\delta''*q+h_\delta''*(dq).
}
\tag{8}
\]

All derivatives of the singular contour density have disappeared from the interior operator. The actual tangent has not been rotated into a real one; it is present through the complex flux \(q=\rho u\).

The seams are not absent from this calculation. In the periodic Eulerian distribution,

\[
d'=1-\frac1M\sum_j\delta_{z_j},
\qquad
\partial_d\overline f
=2\pi i+h_\delta'*\rho
=2\pi i\mathfrak a(z).
\tag{9}
\]

Thus, for a displacement with seam values \(u_j\), the distributional completion of (7) contains

\[
\boxed{
\frac{2\pi i}{M}\sum_j\mathfrak a(z_j)u_j\delta_{z_j}.
}
\tag{10}
\]

Equation (10) is the transported color-interface term. It accounts for the difference between differentiating the total stationary force, which is zero, and differentiating its explicit position and conditional-coordinate arguments while the color label is held fixed. The distributional identity is used below to identify the logarithmic coefficients and finite parts. It is not an assertion that multiplying a seam delta distribution by \(\rho\) defines the original mass-space force norm.

## Domain and Cauchy transfer

The injectivity theorem assumes a zero-trace kernel displacement with the following properties:

* The flux \(q\) belongs to \(L^2\) on the contour and the interior equation (7) holds.
* It has finite seam displacement values \(u_j\).
* Along both adjacent arcs,
  \[
  q(z)-u_j\rho(z)\longrightarrow0.
  \tag{11}
  \]

The last condition follows, for example, from
\(|u(z)-u_j|\le C|z-z_j|\), because \(\rho\) grows only logarithmically. Hence bounded physical relative strain near the seam is sufficient. Condition (11) is weaker than requiring an analytic displacement at the seam, but stronger than continuity of \(u\).

For completeness, the Cauchy transfer used here preserves the complex contour. The cotangent Cauchy operator on a closed folded contour satisfies

\[
\mathsf H^2=-I+P_0^{\rm mean},
\qquad \mathsf H1=0,
\tag{12}
\]

where \(P_0^{\rm mean}q=(\int q\,dz)\mathbf1\). This follows from the two Plemelj projections after setting \(w=e^{2\pi iz}\): the cotangent operator is \(i\) times the constant projection minus \(i\) times the Cauchy involution. The identities also follow by contour indentation and the residue theorem, with the integrable endpoint logarithms retained.

For an interior kernel, (7) says that \(\partial_z\mathsf Hq\) is analytic on each open arc, because every convolution in (8) is analytic there and \(d\) is affine there. Hence \(\mathsf Hq\) has an analytic continuation on each arc. The Plemelj boundary values then continue \(q\) across that arc: the two Cauchy boundary functions have analytic sum, so one extends through the arc using the other and that sum. The only remaining endpoint singularities are the logarithms prescribed by (11).

The arcs can therefore be straightened to the real intervals \((j/M,(j+1)/M)\), using the same residue/Plemelj continuation as in the [pointwise coarse-contour proof](finite-beta-varying-coupling-cell-continuation-35.md). Analytic source integrals do not change, and the principal-value Cauchy average continues correctly. Endpoint indentation integrals vanish. The finite-part differences in (11) are unchanged: their logarithmic coefficients cancel before the continuation. On the real circle,

\[
\mathsf He^{2\pi inx}=-i\operatorname{sgn}(n)e^{2\pi inx},
\qquad
\mathcal T_0:=-2\pi\partial_x\mathsf H=-4\pi^2|D|.
\tag{13}
\]

This step is a Cauchy transfer of the analytic flux problem, not an unrotated Hermitian coercivity claim for the physical complex-contour Jacobian.

## Complete-source bound on the straightened circle

Use the original uniform majorants

\[
|C_n(\delta)|\le1.02\frac{\varepsilon^n}{n},
\qquad
|V_n(\delta)|\le3.3\frac{\varepsilon^n}{n},
\qquad \varepsilon<1/400.
\tag{14}
\]

Convolution is diagonal on the real-circle Fourier basis. Since \(n\varepsilon^n\le\varepsilon\),

\[
\|(2h_\delta'+v_\delta'')*\|_{2\to2}
\le\frac{4\pi(1.02)+4\pi^2(3.3)}{400},
\qquad
\|h_\delta''*\|_{2\to2}
\le\frac{4\pi^2(1.02)}{400}.
\tag{15}
\]

On the real interval \(\|d\|_\infty\le1/(2M)\). The commutator in (8) therefore gives

\[
\boxed{
e_M:=\|\mathcal E_d\|_{2\to2}
\le
\frac{4\pi(1.02)+4\pi^2(3.3)}{400}
+\frac{4\pi^2(1.02)}{400M}
<\frac38
\quad(M\ge8).
}
\tag{16}
\]

This is a bound for the whole normally convergent source. It does not discard its low harmonics or use only the exponentially small \(M\)-fold coefficient tail.

Let \(P_0\) now denote the orthogonal projection to mean-zero functions. On that space,

\[
\|\mathcal T_0^{-1}\|_{2\to2}=\frac1{4\pi^2},
\qquad
\|\mathcal T_0^{-1}\|_{2\to\infty}
\le\left(\sum_{n\ne0}\frac1{16\pi^4n^2}\right)^{1/2}
=\frac1{4\pi\sqrt3}.
\tag{17}
\]

Thus the analytic source is a strict Neumann perturbation in the flux equation. This does not yet settle the seam data, which are handled next.

## Logarithmic flux and the finite-part matrix

On the real circle, the exact coarse density has the form

\[
\rho(x)=1+b(x)
-\frac{i}{\pi M}\mathfrak a(x)\log|2\sin\pi Mx|.
\tag{18}
\]

The analytic functions \(\mathfrak a,b\) are \(M\)-fold periodic and obey the [complete-source coarse bounds](finite-beta-seam-clearance-optical-scale-35.md)

\[
|\mathfrak a-1|\le K_M,
\qquad |b|\le K_M,
\qquad K_M\le\frac1{1000M^2}.
\tag{19}
\]

Write \(a_*:=\mathfrak a(z_j)\), \(b_*:=b(z_j)\), independent of \(j\), and \(e_*:=1+b_*-a_*\). Then

\[
|a_*-1|\le K_M,
\qquad |e_*|\le2K_M.
\tag{20}
\]

For prescribed seam values \(U=(u_j)_{j=0}^{M-1}\), define the mean-zero logarithmic flux

\[
\boxed{
q_0[U](x)
=-\frac{i a_*}{\pi M}
\sum_{j=0}^{M-1}u_j\log|2\sin\pi(x-z_j)|.
}
\tag{21}
\]

Its logarithmic coefficient at seam \(j\) is the one required by (11). Put \(q=q_0[U]+r\). The remainder is continuous at each seam. The interior kernel equation and the logarithmic coefficients give

\[
\boxed{
r=-\mathcal T_0^{-1}P_0\mathcal E_d q,
\qquad
q=(I+\mathcal T_0^{-1}P_0\mathcal E_d)^{-1}q_0[U].
}
\tag{22}
\]

One way to verify the distributional step in (22) is to note that \(\mathcal T_0q+\mathcal E_dq\) lies in \(H^{-1}\) and vanishes off the seams. Its supported terms can only be delta functions, whose coefficients are fixed by the logarithms in (21); no derivative of a delta belongs to this regularity class. The continuous remainder contributes no additional delta, since \(\mathcal T_0^{-1}\delta\) has a logarithmic singularity. Projecting to mean zero gives (22). The unprojected mean equation must also be retained:

\[
\int_0^1\mathcal E_dq\,dx
=-\frac{2\pi i a_*}{M}\sum_j u_j.
\tag{23}
\]

The finite-part matrix below is already injective without using (23), so retaining it only adds a necessary condition.

Define a real symmetric matrix by

\[
(B_MU)_j
=\frac1{\pi M}\sum_{k\ne j}
\log\left|2\sin\frac{\pi(j-k)}M\right|(u_k-u_j).
\tag{24}
\]

The product formula for sines gives
\(\sum_j\log|2\sin\pi(x-z_j)|=\log|2\sin\pi Mx|\). Therefore the finite part of \(q_0[U]-a_*u_j\rho_{\rm bare}\) at seam \(j\), where
\(\rho_{\rm bare}=1-i\log|2\sin\pi Mx|/(\pi M)\), is
\(-a_*[(I+iB_M)U]_j\). The finite part of \(\rho-a_*\rho_{\rm bare}\) is \(e_*\). Condition (11) consequently becomes the exact matrix equation

\[
\boxed{
\left[a_*(I+iB_M)+e_*I-\mathcal R_M\right]U=0,
\qquad
(\mathcal R_MU)_j=r[U](z_j),
}
\tag{25}
\]

with \(r[U]\) given by (22). This is the promised finite seam matrix. Its source-dependent part is defined by a convergent analytic resolvent, so every physical mode remains included.

## Uniform boundary estimate

The bare matrix is normal and has minimum singular value at least one:

\[
\|(I+iB_M)U\|_2^2
=\|U\|_2^2+\|B_MU\|_2^2,
\qquad
\|(I+iB_M)^{-1}\|_2\le1.
\tag{26}
\]

The normalization \(1/M\) in (21) is important for its source perturbation. Let \(\widehat U_k\) be the unitary length-\(M\) discrete Fourier transform. For \(n\ne0\),

\[
\widehat {q_0}_n
=\frac{i a_*}{2\pi\sqrt M\,|n|}
\widehat U_{n\bmod M}.
\]

Grouping the Parseval sum by residues and using
\(\sum_{n\ne0}n^{-2}=\pi^2/3\) gives

\[
\boxed{
\|q_0[U]\|_2\le\frac{|a_*|}{2\sqrt{3M}}\|U\|_2.
}
\tag{27}
\]

Equations (16), (17), (22), and (27) now imply

\[
\boxed{
\|\mathcal R_M\|_2
\le\sqrt M\,\|r[\cdot]\|_{\ell^2\to L^\infty}
\le
\frac{|a_*|e_M}
{24\pi[1-e_M/(4\pi^2)]}.
}
\tag{28}
\]

The \(\sqrt M\) sampling factor is canceled by the \(M^{-1/2}\) flux bound. There is no uncontrolled sum of \(M\) row bounds.

For \(M\ge8\), (16), (19), and elementary bounds on \(\pi\) give

\[
\frac{\|\mathcal R_M\|_2+|e_*|}{|a_*|}
\le
\frac{e_M}{24\pi[1-e_M/(4\pi^2)]}
+\frac{2K_M}{1-K_M}
<\frac1{100}.
\tag{29}
\]

Hence (25) is invertible, with

\[
\boxed{
\left\|[a_*(I+iB_M)+e_*I-\mathcal R_M]^{-1}\right\|_2
\le\frac1{0.99|a_*|}<1.02.
}
\tag{30}
\]

It follows that \(U=0\), then \(q_0=0\), then \(q=0\) by (22), and finally \(u=0\) since the exact coarse density is nonzero on its contour. This proves injectivity in the stated finite-part domain, with the original regulator and the complete source retained.

## What the boundary condition changes

In the bare case, the interior equation alone permits
\(q=q_0[U]\) for many seam-value vectors, subject to the separate mean equation. The corresponding \(u=q/\rho\) is continuous and square integrable. In general, however,

\[
u(z)-u_j
=\frac{c_j+o(1)}{\rho(z)}
=O\!\left(\frac1{\log|z-z_j|}\right),
\]

with a nonzero finite-part mismatch \(c_j\). Such a displacement need not have bounded relative strain. Equation (25) is exactly what rules out these apparent interior zero modes in the finite-part domain. Merely requiring \(\int q=0\), or merely taking the pointwise equation away from the seams, would not prove the theorem.

The [bounded-force compactness theorem](finite-beta-variable-cell-compactness-39.md) yields an \(L^2\) scalar limit and local half-derivative control. Those regularity properties alone do not imply (11). Its global weak equation supplies the additional information: the subsequent [Green identity](finite-beta-coarse-weak-green-injectivity-39.md) first proves logarithmic flux regularity and then identifies the finite-part mismatches as the complete boundary functional. The folded Fourier tests make that functional vanish and force (11). Thus the exact-contour weak-kernel domain is now covered, without asserting a general graph-domain trace theorem.

The proof also uses the exact equilibrium (4). A compact detour introduces an additional evaluation term \(u\,\overline f'\) and changes the contour Cauchy operator. Establishing a suitable perturbation bound in this flux-and-finite-part domain is separate work. No assertion that an arbitrarily chosen detour is automatically covered is made here.

The advances here are the exact transport factorization (6)–(10), the explicit finite matrix (25), and its complete-source uniform inverse (30) on the stated domain. The linked Green identity extends the injectivity consequence to the exact-contour mass-\(L^2\) weak kernel. A general graph-domain trace theorem, the selected detoured-contour case, and the global all-rank critical-point problem remain open.
