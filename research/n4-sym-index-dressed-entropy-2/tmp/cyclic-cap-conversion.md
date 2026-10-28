# Moving-orbit cap conversion

Date: 2026-10-28. Status: exact local cofactor and conormal conversion, with a bound for a specified puncture and handle basis of the resulting cap forms. The original cubical incidence and the excess cap terms in the anchor orbit remain unresolved. The unit entry was reread fully; no numerical asymptotic or independent review was performed.

This derivation uses the full physical functions and the completed nonzero Fourier product in [cyclic-bethe-pressure.md](../work/cyclic-bethe-pressure.md), [cyclic-bethe-spectrum.md](../work/cyclic-bethe-spectrum.md), and [cyclic-bethe-current.md](../work/cyclic-bethe-current.md). It does not identify the original excess normal current with the displayed reduced cyclic current.

## Original convention

Let \(N=3m\), label the particles by \(i=am+j\), \(a=0,1,2\), \(0\le j<m\), and fix label zero as the gauge anchor. Put

\[
w_i=\log(z_i/z_0),\qquad
\Omega_N=\bigwedge_{i=1}^{N-1}\frac{dw_i}{2\pi i},\qquad
F_i=1-A_i.
\]

The order of the wedge and of the denominator labels is the displayed increasing order. Write

\[
\mathcal H_N=\frac{\mathcal I_1^{N-1}}{N!}\mathcal W_N,
\qquad
L_{ij}=\partial_{\log z_j}\log A_i.
\]

Thus \(L\) is the full symmetric \(N\times N\) logarithmic Jacobian, with its common-translation null vector retained. For a moving label \(j\ne0\), the actual one-denominator-deleted form appearing in the period cocycle is

\[
\mathcal K_{N,j}
=-\frac{\mathcal H_N\Omega_N}
{\prod_{i\ne0,j}F_i}.
\tag{1}
\]

The minus sign is the one in \((T_j^*-1)\Psi_N\). On the cyclic component, the coefficients multiplying (1) in a telescoped collective translation restrict to one. They do not generate derivative terms in the simple complete-intersection residue considered below.

Use effective coordinates \(U_a=\log(Z_a/Z_0)\), \(a=1,2\). On the lifted component,

\[
dw_i=\frac{dU_a}{m}\quad(i\text{ in orbit }a),
\qquad dw_i=0\quad(i\text{ in orbit }0).
\tag{2}
\]

Let \(B_N\) be \(L\) with row and column zero deleted, and let \(B_{\rm eff}\) be the analogous \(2\times2\) anchored effective Jacobian. On a regular part of the continuous curve, \(B_{\rm eff}\) has rank one. The nonzero Fourier product is exactly

\[
\Delta_{\perp,m}=\prod_{r=1}^{m-1}\det L_r,
\qquad L_0=mL_{\rm eff}.
\tag{3}
\]

The same Fourier basis is used on input and output, as in the spectrum note.

## Exact cofactor

If original labels \(j,k\) belong to moving orbits \(b,c\in\{1,2\}\), respectively, then

\[
\boxed{
\operatorname{cof}(B_N)_{j,k}
=\frac{\Delta_{\perp,m}}{m}
\operatorname{cof}(B_{\rm eff})_{b,c}.
}
\tag{4}
\]

The anchored indices \(j,k\) here are the original positive labels. If either belongs to orbit zero, the corresponding cofactor is zero.

One phase-free proof uses the coefficient of \(st\) in

\[
\det\bigl(L+s e_0e_0^{\mathsf T}+t e_je_k^{\mathsf T}\bigr).
\]

That coefficient is the left side of (4). Projecting onto the three constant orbit vectors sends \(e_i\) to \(m^{-1/2}e_a\). The zero-mode block is \(mL_{\rm eff}\), while the remaining determinant is \(\Delta_{\perp,m}\). Hence the two first-order updates contribute \(s/m\) and \(t/m\), and the one retained zero-mode matrix entry contributes \(m\). Their product gives \(1/m\) times the effective cofactor. The Schur-complement corrections start at second order; they cannot contribute at order \(st\), because the zero-mode matrix has rank one and its first determinant derivative is zero. This proves (4), including its signs, without choosing a phase for a Fourier determinant.

## Original simple-cap residue

For \(j\) in moving orbit \(b=1\) or \(2\), define the normal residue of (1) by ordering its \(N-2\) conormal functions \(F_i\), \(i\ne0,j\), increasingly. This is a regular complete intersection along the generic component. Let \(\nu_b\) be the effective cap form in the convention of the current note:

\[
\nu_1=-C_W\mathfrak n(\xi)v_Av_B\frac{d\log\xi}{2\pi i},
\qquad
\nu_2=-C_W\mathfrak n(\xi)v_Bv_C\frac{d\log\xi}{2\pi i},
\tag{5}
\]

where \(\mathfrak n(\xi)=(\xi+1)^2/\xi\) and \(v_A+v_B+v_C=0\). Then the exact original normal residue is

\[
\boxed{
\operatorname{Res}_{\mathcal C}^{\rm ordered}\mathcal K_{N,j}
=(-1)^{j-b}\frac{\mathcal A_m}{C_W}\nu_b.
}
\tag{6}
\]

All physical Cartan and Weyl factors are contained in \(\mathcal A_m\), exactly as defined in the pressure note.

To check both the factor and orientation, choose a moving label \(k\) whose coordinate is a nonzero tangent parameter. Changing coordinates from \(w\) to the ordered \(F_i\), \(i\ne0,j\), followed by \(w_k\), gives the determinant

\[
(-1)^{N-1+k}(-1)^{N-2}
\det L_{\widehat{0,j},\widehat{0,k}}.
\]

The first sign moves the tangent differential to the last slot; the second uses \(dF_i=-d\log A_i\) on the component. Apply (4) and then (2). The \(1/m\) in the tangent coordinate cancels the \(1/m\) in the cofactor. Comparing with the same calculation in rank three leaves precisely \((-1)^{j-b}\). Finally use the exact identity

\[
\frac{\mathcal H_N}{\Delta_{\perp,m}}
=\mathcal A_m\mathfrak n(\xi),
\qquad
\mathcal W_{\rm eff}=C_W\mathfrak n(\xi).
\]

This fixes a local original orientation convention. A normal orientation transported by cyclic gauge relabeling absorbs the corresponding permutation sign. An original cap chain must retain its actual orientation coefficient; equation (6) does not assign that coefficient. In particular, without an incidence identification the safe collective bound is the sum of the \(m\) cap magnitudes, rather than an asserted common positive multiplicity \(m\).

## Every puncture

Set \(R=R_{P,A}\) and \(K=D_z\log R\), with \(D_z=z\partial_z\). At a simple finite ramification point, write

\[
R(z_c e^w)=\xi_c+\frac12R_c''w^2+O(w^3).
\]

If the pair appearing in a cap is the merging pair, the residue in the ordered-fiber coordinate \(w\), including the original factor in (6), is

\[
\boxed{
(-1)^{j-b}\mathcal A_m
\frac{(\xi_c+1)^2}{R_c''}.
}
\tag{7}
\]

The cap products containing the third inverse branch are regular at that point. Indeed the two merging velocities are \(\pm\xi_c/(R_c''w)+O(1)\), while \(d\log\xi=(R_c''/\xi_c)w\,dw+O(w^2)dw\). This proves (7) for \(\xi_c\ne0,\infty\), and the same expression has the indicated finite limit at the physical doubled-zero fiber.

At that fiber the exact coefficient is

\[
c_A=
\frac{\theta_P(A^3)\theta_P'(1)^2}
{\theta_P(A^{-1})\theta_P(A^2)^2},
\qquad R(Ae^w)=c_Aw^2+O(w^3).
\tag{8}
\]

Thus the nonzero original cap residue there is

\[
(-1)^{j-b}\frac{\mathcal A_m}{2c_A}.
\tag{9}
\]

The reciprocal physical pole has the opposite residue with the corresponding reciprocal orientation. Formula (8) has rational limit

\[
-\frac{A(1+A+A^2)}{(1-A^2)^2}.
\]

Its inverse has at most polynomial size along the actual five residue classes of the regulated family. At the class \(A\to1\), this inverse in fact vanishes quadratically. The full theta corrections are exponentially smaller than the polynomial parameter separations. The vector fiber \(\xi=-1\) is regular for these cap forms at sufficiently large regulated rank; the norm zero cancels its apparent normal-product singularity.

The complete ramification estimates in the current note apply to (7): ordinary inverse second derivatives cost a fixed power of \(m\), while the neck pair costs at most \(m^K|P|^{-1/2}\). Therefore, including all physical and ramification punctures,

\[
\boxed{
\sum_{\text{puncture}}
\left|\operatorname{Res}
\operatorname{Res}_{\mathcal C}^{\rm ordered}\mathcal K_{N,j}\right|
\le C|\mathcal A_m|m^K e^{\beta m/2}.
}
\tag{10}
\]

When passing from the ordered-fiber coordinate to the complementary-point elliptic curve below, a merging-pair loop has local degree two. Its residue is correspondingly halved. This is an ordinary ramification multiplicity, not an omitted conormal factor.

Equation (10) controls puncture caps of the specified regular branch by meromorphic continuation. It does not discard additional exceptional currents that a resolution of the full base locus might attach.

## Elliptic descent of a cap

A cap is symmetric in its selected pair. If \(z\) is the complementary fiber point and \(\pi(z)=R(z)=\xi\), then

\[
v_iv_j=v_k^2-\frac12(v_A^2+v_B^2+v_C^2).
\]

Consequently, after removing the fixed orientation sign in (6), its full original reduced form descends to the degree-three elliptic source curve \(E_P=\mathbb C^*/P^{\mathbb Z}\):

\[
\boxed{
\vartheta_m
=-\pi^*\omega_m
-\mathcal A_m\frac{(R(z)+1)^2}{D_zR(z)}
\frac{d\log z}{2\pi i}.
}
\tag{11}
\]

This is an exact meromorphic identity. It is stronger than treating the cap on the degree-six ordered-fiber cover. The individual cap need not descend to the parameter sphere, so its two elliptic handle periods must still be controlled.

More precisely, over each simple ramification value \(b\), the two terms in (11) cancel at the ramified preimage. The sole cap pole over \(b\) is at the unramified third preimage, with residue \(-\operatorname{Res}_b\omega_m\). This also holds at the doubled-zero and doubled-pole fibers by their local velocity orders. Thus (11) has six punctures on \(E_P\), with the residue norm inherited exactly from the rational cyclic form. The ordered-fiber coordinate at a merging pair maps with degree two to that unramified complementary point, explaining the doubled residue in (7) and (9). There are two further handle generators; puncture residues alone do not determine their periods.

## A controlled handle basis

There is a choice of two handle cycles and the finite puncture circles for (11), depending on the actual parameter class, for which every basis period is bounded by

\[
\boxed{
C|\mathcal A_m|m^K e^{\beta m}
=\exp[O(m\log m)].
}
\tag{12}
\]

The exponent \(\beta m\) is deliberately conservative. The argument below retains the entire theta products and the exponentially close neck pair.

Choose a sufficiently small fixed \(r_0>0\). On the annulus \(|P|/r_0\le|z|\le r_0\), put \(w=P/z\). The theta product is a normally convergent analytic function of the two small variables \(z,w\):

\[
\theta_{zw}(cz)
=(1-cz)\prod_{n\ge1}
(1-cz^{n+1}w^n)(1-c^{-1}z^{n-1}w^n).
\]

Its first terms give, uniformly near every possible fifth-root limit of \(A\),

\[
\log R=c(A)\{z-w+O(r_0(|z|+|w|))\},
\]
\[
D_z\log R=c(A)\{z+w+O(r_0(|z|+|w|))\},
\qquad
c(A)=-\frac{(A-1)^3(A+1)}{A^2}.
\tag{13}
\]

The factor \(c(A)\) in the errors is important when \(A\to1\). It is justified by analytic division: the exact balanced logarithm

\[
\log\theta(A^2z)+2\log\theta(z/A)
-\log\theta(z/A^2)-2\log\theta(Az)
\]

has zero first and second derivatives in \(\log A\) at zero and hence vanishes to third order there. Away from the class \(A=1\), \(c(A)\) is a nonzero bounded factor. Equation (13) therefore has uniform constants after reducing the five fixed parameter neighborhoods.

Take the \(A\)-cycle to be \(|z|=r_0\). Choose \(z_0=r_0e^{i\arg\sqrt P}\). The long part of a \(B\)-cycle is the ray

\[
z=\sqrt P\,s,
\qquad |P|^{1/2}/r_0\le s\le r_0/|P|^{1/2},
\qquad s>0,
\]

oriented from \(z_0\) to \(P/z_0\). Here \(z\) and \(w=P/z\) have the same phase. By (13),

\[
|D_zR|\ge c\,|c(A)|(|z|+|w|),
\qquad |c(A)|\ge c m^{-3}.
\tag{14}
\]

Thus the second term of (11) along this ray has integral at most

\[
C|\mathcal A_m|m^3|P|^{-1/2}
\int_0^\infty\frac{ds}{1+s^2}
\le C|\mathcal A_m|m^3e^{\beta m/2}.
\tag{15}
\]

Close the path by \(P\) times a path from \(1/z_0\) to \(z_0\). There are only finitely many limiting phase classes. For each class, choose one fixed path avoiding the finite rational-limit set of physical divisors, critical points, and preimages of critical values. In the class \(A\to1\), use the nonconstant limiting function \((R_{0,A}-1)/c(A)\) to define this finite set. Choosing \(r_0\) still smaller keeps all such nonzero finite limiting points outside the central annulus and away from its endpoints. These fixed closing paths have polynomial derivative and inverse-derivative bounds under the full elliptic perturbation. Their second-term contribution in (11) is therefore polynomial times \(|\mathcal A_m|\). The completed path has logarithmic displacement \(\log P\), up to a fixed \(A\)-cycle multiple, so it supplies the second handle generator.

For the first term of (11), use the complete rational \(\omega_m\), not a pole-free truncation. Its residue norm is bounded by \(C|\mathcal A_m|m^K|P|^{-1/2}\). The \(A\)-cycle image has polynomial clearance from its poles. Along the central \(B\)-segment the two neck values lie at

\[
1\pm2i c(A)\sqrt P+O(P),
\]

whereas (13) gives a real-\(s\) leading direction \(c(A)\sqrt P(s-s^{-1})\). A sufficiently small fixed \(r_0\) therefore gives clearance at least \(c m^{-K}|P|^{1/2}\); the ordinary critical values are farther away. The fixed closing path has polynomial clearance by its construction. The image lengths are polynomial in \(m\). Since \(\omega_m\) has only simple finite poles and at most a simple pole at infinity, its partial-fraction representation bounds the absolute pullback integral by its residue norm times image length divided by this clearance. This gives the safe bound \(C|\mathcal A_m|m^K|P|^{-1}\), proving (12).

This estimates an explicitly chosen fixed-genus basis, including both handle generators. It is not inferred solely from the rational cyclic residue sum. For a specified projected cap current whose coefficient sum in this basis is \(W_m\), the resulting bound is

\[
\left|\int\vartheta_m\right|
\le C W_m|\mathcal A_m|m^K e^{\beta m}.
\tag{16}
\]

The original cubical current has not been shown to assign \(W_m\le e^{o(m^2)}\). A lift to a labeled-root cover retains its projected integer multiplicities; no bounded winding is silently assigned by the descent (11).

## Anchor-orbit limitation

If \(j\) is in orbit zero with the anchor, (4) gives zero cofactors. The selected \(N-2\) equations then have differential rank \(N-3\), rather than the regular complete-intersection rank used above. These individual original faces remain excess-current terms. A coordinate change or re-anchoring preserves the rank of that selected equation set and cannot turn them into the caps in (6).

There is a collective representative-change relation: shifting all vertices of orbit zero, including the anchor and then regauging, is the inverse of the two collective shifts of orbits one and two. That relation controls the whole collective cocycle through the moving-orbit cocycles. It does not identify the separate original anchor-orbit cubical faces or their coefficients.

The suggested adapted period sublattice also has a precise combinatorial correction. In the actual anchored lattice

\[
\Lambda=\mathbb Z^{3m}/\mathbb Z\mathbf1,
\]

the generators \(e_{a,j}-e_{a,0}\), \(j\ne0\), together with the two collective moving-orbit shifts have index \(m^3\). After quotienting by within-orbit differences, one obtains \(\mathbb Z^3\); common scaling and the two collective shifts impose \(m(e_0+e_1+e_2),me_1,me_2\), leaving \((\mathbb Z/m)^3\). The index remains subquadratic in logarithm. A local change of Bethe generators is invertible at \(A_i=1\), but a global cube transformation still needs its actual filling caps, torsion sectors, and persistent base locus. No such transformation is supplied here.

The evaluated result is therefore the full original moving-orbit simple-cap conversion (6), its complete puncture bound (10), and the two-handle basis estimate (12). Neither the original excess normal current nor its global incidence is replaced by these local results.
