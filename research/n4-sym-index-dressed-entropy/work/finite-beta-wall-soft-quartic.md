# Actual quartic coefficient at a wall-mode mass crossing

Date: 2026-10-22. The complete Schur quartic of a dangerous wall-mode pair has an explicitly factored, nonzero nodal leading term. Its bare fourth vertex has a much larger term that cancels against the second-harmonic feedback. The surviving coefficient is of order \(\nu^2\), with nonzero cyclotomic coefficients for all four primitive fifth-root flavors.

For sufficiently deep walls, the finite-nome correction is uniformly smaller at the nearby simple mass crossing. Thus the selected pair has a polynomially bounded nonzero actual quartic coefficient. This concerns the analytic flavor crossing associated with an actual discrete character. It does not assert that the physical regulated parameter lies on that crossing, or finish the complete trace of coupled soft modes. The deductions await independent review.

## Physical transition

Keep the wall notation of [the growing-wall calculation](finite-beta-cyclic-growing-wall-bound.md):

$$
w=m\tau+r,\quad 5\mid m,\quad R=|w|^2,\quad
\omega=w/k,\quad H=k\,\operatorname{Im}\tau/R,\quad P=e^{2\pi i\rho}.
\tag{1}
$$

For the selected character \(n\), write

$$
\ell=\lfloor mn/k\rfloor,\qquad t=(mn-k\ell)/k,\qquad
a=e^{-4\pi ia_{\rm mod}/5},
$$
$$
A=ae^\nu,\qquad B=a^{-\ell}e^{t\nu},\qquad
Z=e^{2\pi i(-a_{\rm mod}n/k+t\rho)},\qquad
\nu_{\rm phys}=-\frac{\beta}{18kw}.
\tag{2}
$$

The dangerous classes are \(\ell\equiv3,4\pmod5\). It suffices to consider

$$
c|\nu_{\rm phys}|^2\le |Z|\le C|\nu_{\rm phys}|^2,
\qquad 0<t\le1/3.
\tag{3}
$$

Outside a fixed enlargement of this radial transition region, comparison of moduli already supplies the polynomial margin in the growing-wall theorem. Increasing the fixed threshold in \(H\ge C_0\log k\) makes the upper bound on \(t\) smaller if needed. Since \(t>0\), these sufficiently deep transition characters have order \(d=k/\gcd(k,n)>4\).

Here \(\nu\) is also allowed to vary holomorphically with \(P,Z,t,a\) fixed. In original parameters this is the balanced variation \(\delta=-2w\nu/k\), with the original nome fixed. A mass crossing is a zero of the actual selected Fourier determinant along that local complex variation. It is an auxiliary analytic parameter, not a new rank regulator.

## Bloch kernel

At \(\lambda=1\), choose effective centers

$$
(X_1,X_2,X_3)=(1,\sqrt P,-\sqrt P).
\tag{4}
$$

Changing the quotient period basis can permute the three two-torsion differences; the physical period units are retained. Conjugate the Fourier block by the diagonal matrix with entries \(X_a^t\), using the actual logarithmic lifts. The multiplier's residues are

$$
c_1=2,\qquad c_{-1}=-2,\qquad c_{-2}=1,\qquad c_2=-1.
\tag{5}
$$

The rational Kronecker function is

$$
\Phi_0(X,Z)=\frac{XZ-1}{(X-1)(Z-1)}
=\frac Z{Z-1}+\frac1{X-1}.
\tag{6}
$$

Consequently the nodal Bloch-gauged kernel of a nonzero character multiple \(j\) is exactly

$$
\boxed{
K_j(X)=C(B^j)\frac{Z^j}{Z^j-1}
+\sum_{h\in\{-2,-1,1,2\}}c_hB^{-hj}\frac{A^h}{X-A^h},
}
$$
$$
C(B)=B^2-2B+2B^{-1}-B^{-2}
=\frac{(B-1)^3(B+1)}{B^2}.
\tag{7}
$$

For \(j=0\), omit the first term, obtaining \(D_0(X)\). The neck limits and the derivative in this gauge are

$$
K_j(0)=\frac{C(B^j)}{Z^j-1},\qquad
K_j(\infty)=\frac{Z^jC(B^j)}{Z^j-1},\qquad
\nabla_j=X\partial_X+jt.
\tag{8}
$$

The zero-character kernel and its derivatives vanish at the two neck limits. Only \(j=0,\pm1,\pm2\) and at most two derivatives occur below. These formulas follow from the actual pole residues and the Bloch character. In particular, \(B\) has not been replaced by an arbitrary power of \(A\).

## Exact nodal mass surface

Put \(U=D_0(1)-K_1(1)\) and \(D_-=D_0(-1)\). On vectors \((p,1,1)\), the even block is

$$
M_1^{\rm ev}=
\begin{pmatrix}
U&-2K_1(\infty)\\
-K_1(0)&U+D_--K_1(-1)
\end{pmatrix}.
\tag{9}
$$

Its exact determinant is

$$
\det M_1^{\rm ev}
=-\frac{2(B-1)^4[(B-A)^2(B-A^2)^2-Z(AB-1)^2(A^2B-1)^2]}
{B^4(A-1)^2(A+1)^2(A^2+1)(Z-1)}.
\tag{10}
$$

Thus the nodal mass surface and its kernel frames are

$$
\boxed{
Z=\mathcal R(A,B)=
\left[\frac{(B-A)(B-A^2)}{(AB-1)(A^2B-1)}\right]^2,
}
\tag{11}
$$
$$
v_+=(p_+,1,1),\qquad v_-=(p_-,1,1),
$$
$$
\boxed{
p_+=\frac{2(A^2-B)^2}{(A^2+1)(AB-1)^2},\qquad
p_-=\frac{2(A^2B-1)^2}{(A-B)^2(A^2+1)}.
}
\tag{12}
$$

All identities retain their complex signs.

## Complete Schur factor

Use [the actual Fourier vertex normalization](finite-beta-cyclic-soft-mode-vertex.md). At this inversion-fixed fiber the cubic vertex with charges \(n,-n,0\) vanishes identically. The complete normalized quartic is

$$
\mathscr B=
\frac14T_4(v_+,v_+,v_-,v_-)
-\frac14a_-^TM_2^{-1}a_+.
\tag{13}
$$

The vertices include every ordered packet pair and every binomial term in their differences. Its physical scale in these Bloch frames is

$$
\beta_{\rm phys}=\frac1{k\omega^3}\mathscr B.
\tag{14}
$$

Indeed the fourth vertex scales as \(k^{-1}\omega^{-3}\); each third vertex scales as \(k^{-1/2}\omega^{-2}\), and the intervening inverse block contributes \(\omega\).

Define

$$
\begin{aligned}
\Psi(A,B)={}&A^6B^2-4A^4B^3-A^4B^2-4A^4B\\
&+A^3B^4+4A^3B^3+6A^3B^2+4A^3B+A^3\\
&-4A^2B^3-A^2B^2-4A^2B+B^2.
\end{aligned}
\tag{15}
$$

On (11), direct evaluation of the complete combination (13) gives

$$
\boxed{
\mathscr B_3=
\frac{16A(A^2-B)^2(B-1)^2(A^2B-1)^2(A^2+A+1)\Psi(A,B)}
{B^3(A-1)^3(A+1)^3(A-B)^2(A^2+1)^4(AB-1)^2}.
}
\tag{16}
$$

Every explicit \(t\) in the covariant derivatives cancels; its physical dependence remains through \(B\). The larger leading terms of the bare vertex and feedback cancel. Keeping only the bare vertex would not give (16).

For the class approaching \(B=A\), use \(v_+/p_+\) and \(v_-/p_-\). The corresponding regular-frame quartic is

$$
\mathscr B_4=\frac{\mathscr B_3}{(p_+p_-)^2},
$$
$$
\boxed{
\mathscr B_4=
\frac{A(A-B)^2(B-1)^2(AB-1)^2(A^2+A+1)\Psi(A,B)}
{B^3(A-1)^3(A+1)^3(A^2-B)^2(A^2B-1)^2}.
}
\tag{17}
$$

These identities first hold where the Schur directions are invertible and then give meromorphic continuations. A continued coefficient alone does not authorize eliminating a singular direction.

The [symbolic helper](finite_beta_wall_soft_quartic.py) constructs the vertices from (7)–(8), computes both terms in (13), and verifies (10), (12), (16), and the cancellation of explicit \(t\). It uses the factored determinant (10) for the second harmonic, avoiding expansion of a large denominator. The [certificate](finite-beta-wall-soft-quartic-certificate.json) records the exact output and cyclotomic reductions. Reproduce it with

    uv run --with sympy python research/n4-sym-index-dressed-entropy/work/finite_beta_wall_soft_quartic.py --output <certificate.json>

## Fifth-root leading term

For \(a^5=1\), \(a\ne1\), substitute \(A=ae^\nu,\ B=a^2e^{t\nu}\) into (16), and \(A=ae^\nu,\ B=ae^{t\nu}\) into (17). Uniformly for \(0\le t\le1/3\),

$$
\boxed{\mathscr B_3=
16(1+2a+2a^2)(2-t)^2\nu^2+O(\nu^3),}
\tag{18}
$$
$$
\boxed{\mathscr B_4=
(1+2a+2a^3)(1-t)^2\nu^2+O(\nu^3).}
\tag{19}
$$

For (18), divide (16) by \((B-A^2)^2\), put \(B=A^2\), multiply by \(a^4\), and reduce modulo \(a^4+a^3+a^2+a+1\). Equation (19) follows in the same way using \((B-A)^2\) and the factor \(a^2\). The exact norms are

$$
N_{\mathbb Q(a)/\mathbb Q}\!\left(16(1+2a+2a^2)\right)=327680,
\qquad
N_{\mathbb Q(a)/\mathbb Q}(1+2a+2a^3)=5.
\tag{20}
$$

Thus all four conjugates are nonzero. Since \(2-t\) and \(1-t\) are uniformly separated from zero,

$$
c|\nu|^2\le|\mathscr B_\ell|\le C|\nu|^2,\qquad \ell=3,4,
\tag{21}
$$

for every sufficiently small nonzero complex \(\nu\), without a phase restriction. For \(a=e^{-4\pi i/5}\), the two cyclotomic constants are respectively \(16i\sqrt{5-2\sqrt5}\) and \(-i\sqrt{5+2\sqrt5}\).

## Finite-nome transfer

This transfer uses finitely many exact Kronecker kernels and fixed derivatives, so its constants do not grow with the order \(d\). On (3), all \(A^h\), \(1\le|h|\le4\), stay away from one. The other small denominators in the matrices, regular pivots, and vertices are fixed powers of \(\nu\) and \(Z\), with \(|Z|\asymp|\nu|^2\). The normally convergent theta products at \(X=\pm\sqrt P\) differ from (7)–(8), including their first two derivatives, by

$$
O\!\left(|P|^{1/2}|\nu|^{-C}\right)
\tag{22}
$$

for a fixed \(C\). The square-root nome error is retained. At \(X=\pm1\) an integer-nome expansion is available.

The needed Schur pivots have polynomial lower bounds. The regular zero mode is controlled by

$$
D_0(-1)=-\frac{(A-1)^3}{(A+1)(A^2+1)},
\tag{23}
$$

which has a nonzero limit at every primitive fifth root. For the second harmonic substitute \((B,Z,t)\mapsto(B^2,Z^2,2t)\). In class \(3\), its small factor is \(AB^2-1\asymp\nu\) and its two-term bracket is a unit. In class \(4\), \(B^2-A^2\asymp\nu\), while \(|Z|^2\asymp|\nu|^4\), so its bracket has size comparable to \(|\nu|^2\). The determinant is therefore bounded below by a fixed power of \(|\nu|\), and fixed-size adjugates give inverse-power bounds. The regular directions of the selected block have such bounds directly from (9), (12), and the complementary odd block. This is quantitative input, not an inference from qualitative nonvanishing.

More explicitly, that odd eigenvalue is

$$
U+D_-+K_1(-1)
=\frac{2(B-A)^2(AB-1)^2}{B^2(1-A^4)}.
\tag{23a}
$$

It is a unit in class \(3\), and a nonzero unit times \(\nu^2\) in class \(4\). The remaining regular even pivot is a unit: use its upper-left entry in class \(3\), and its lower-right entry in class \(4\). Applying the same factorization to \(B^2,Z^2\) shows that the full second-harmonic determinant is comparable to \(|\nu|^2\) in both classes. Thus its inverse and the selected block's regular inverse cost at most a fixed inverse power, without an unspecified generic pivot.

The analytic mass crossing is simple. Along (2), the small nodal roots of (11) have \(|\nu_*|\asymp\sqrt{|Z|}\). The derivative of the normalized selected determinant at such a root is a nonzero unit times \(\nu_*\) in class \(3\), and a nonzero unit times \(\nu_*^3\) in class \(4\): the latter retains its extra prefactor \((B-A)^2\). The exact Kronecker determinant differs by \(P\) times a fixed inverse power of \(\nu_*\). Rouché's theorem on polynomially small root circles and the implicit-function theorem therefore give the corresponding simple finite-nome roots, with displacements bounded by \(P|\nu_*|^{-C}\). Their regular kernel frames have the analogous controlled perturbation.

Combining these facts with the exact Schur formula gives

$$
\boxed{
\mathscr B_{\ell,P}(\nu_*)=
C_\ell(a)(b_\ell-t)^2\nu_*^2
+O(\nu_*^3)
+O\!\left(|P|^{1/2}|\nu_*|^{-C'}\right),
}
\tag{24}
$$

where \(b_3=2,b_4=1\), \(C_3=16(1+2a+2a^2)\), \(C_4=1+2a+2a^3\). Under (3), \(|\nu_*|\asymp|\nu_{\rm phys}|\), and

$$
c k^{-3/2}\le|\nu_{\rm phys}|\le Ck^{-1}.
\tag{25}
$$

Since \(|P|^{1/2}=e^{-\pi H}\), choosing the fixed constant \(C_0\) in \(H\ge C_0\log k\) sufficiently large makes the last error in (24) smaller than half the leading lower bound, uniformly in the growing cusp and character. Hence

$$
\boxed{
c|\nu_*|^2\le|\mathscr B_{\ell,P}(\nu_*)|
\le C|\nu_*|^2.
}
\tag{26}
$$

Together with (14), this bounds the actual quartic at the auxiliary crossing. In the specified balanced Bloch frames its scale is \(k^{-1}|\omega|^{-3}|\nu_*|^2\), comparable to \(R^{-5/2}\) under (3). Converting to inversion-symmetric unit-size physical eigenvectors has controlled normalization factors and introduces no exponential in \(H\).

## Branch consequence and scope

At a simple mass crossing where the selected pair is the only additional kernel, exact inversion at \(\lambda=1\) reduces each reflection-fixed slice to

$$
V_I(z)=V_0+\mu z^2+\beta z^4+\cdots.
\tag{27}
$$

Equation (26) supplies the missing nonzero quartic. The two small nonzero critical points, and their cyclic reflection images, are genuine nearby Bethe branches, with \(z^2=-\mu/(2\beta)\) to leading order. This does not place the physical parameter on such a branch or prove that the branch is isolated.

If several characters are massless at the auxiliary crossing, (24) remains the pure selected-pair coefficient after elimination of its regular zero and second-harmonic directions. The other retained modes cannot be set to zero without checking their mixed equations. The one-pair branch conclusion retains its stated kernel hypothesis.

A nonzero radial quartic does not itself supply an isolating collar for the complete trace. The terms \(x^d,y^d\), higher cyclic locking terms, and mixed resonances determine whether pure-mode axes or an angular critical set continue out of a neighborhood. Their complete contribution remains in the [toric proper-class model](finite-beta-wall-single-mode-toric-trace.md). The actual quartic nondegeneracy step is now controlled; the complete single-group collar and the several-pair residue bound remain open.
