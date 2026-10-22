# A convergent completion of the nome current

Date: 2026-10-22. At fixed rank and equal nomes, the full physical index admits an absolutely convergent outward scalar residue expansion in a mixed chamber. The proof transports the original root cycle through every nome crossing. It does not identify that transported cycle with a sum of ordinary unit-root Young periods.

More precisely, fix \(N\ge2\), put \(p=q=s\), \(0<|s|<1\), and fix generic \(u\) with \(|s|^2<|u|<1\). Write \(d_G=N^2-1\) for \(SU(N)\). On scalar circles chosen away from a finite discriminant modulo \(s^{\mathbb Z}\), the physically continued index satisfies

$$
\boxed{
\left|I_N(s^{-a}\tau,u;s,s)\right|
\le C\exp\!\left[
-\frac{d_G}{2}|\log|u||\,a(a+1)+Ca
\right],\qquad a\ge0.
}
\tag{1}
$$

The constants depend on fixed \(N,s,u\) and the compact scalar set. Consequently the outer scalar integral vanishes, and all scalar residues outside an initial physical circle are absolutely summable. Their exact sum gives the original scalar coefficient. The statement includes coalesced nome poles and all original-root contacts.

This is a genuine convergence regime for the completed physical current. It is not a bound uniform in \(N\), a result for independent nomes, or a two-exterior-scalar estimate. The equal-nome specialization coalesces several layers which were distinct in the generic-nome calculation of [the even-depth pinch](double-scalar-even-nome-depth-pinch.md).

## The full density

Use the full elliptic gamma function with nomes \(s,s\), and set

$$
c(t,u)=\varkappa\frac{\Gamma(t)\Gamma(u)}{\Gamma(tu)},
\qquad
\varkappa=(s;s)_\infty^2,
$$

$$
K_{t,u}(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
{\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)}.
\tag{2}
$$

The complete \(SU(N)\) density is

$$
F_N(t,u;Z)=c(t,u)^{N-1}\prod_{i<j}K_{t,u}(z_i/z_j).
\tag{3}
$$

The Weyl factor \(1/N!\) remains outside the integral. The third chiral fugacity is \(s^2/(tu)\); reflection of that gamma factor gives (2). Thus (3) already contains the complete physical exponential source. No additional regular-source factor is attached to it.

Start with \(|t|,|u|,|s^2/(tu)|<1\), where the ordinary physical torus defines the index. Pair the central and diffuse filters on this same current, so their sum is exactly one before continuation or any normal derivative. The continued cycle below is the continuation of this original unfiltered physical cycle.

For \(U(N)\), replace the exponent \(N-1\) in (3) by \(N\); all formulas hold with \(d_G=N^2\). Passing to \(SU(N)\) divides by the original \(U(1)\) factor \(c(t,u)\) exactly once.

## Exact scalar and root shift

All theta functions in this section have nome \(s\). The identities

$$
\Gamma(sx)=\theta(x;s)\Gamma(x),
\qquad
\theta(s^{-j}x;s)=(-x)^j s^{-j(j+1)/2}\theta(x;s)
\tag{4}
$$

give, for every integer \(a\ge0\),

$$
\frac{\Gamma(s^{-a}x)}{\Gamma(s^{-a}ux)}
=u^{a(a+1)/2}
\left[\frac{\theta(ux;s)}{\theta(x;s)}\right]^a
\frac{\Gamma(x)}{\Gamma(ux)}.
\tag{5}
$$

Define the actual theta insertion

$$
E_N(\tau,u;Z)=
\left[\frac{\theta(\tau u;s)}{\theta(\tau;s)}\right]^{N-1}
\prod_{i<j}
\frac{\theta(\tau u z_i/z_j;s)\theta(\tau u z_j/z_i;s)}
{\theta(\tau z_i/z_j;s)\theta(\tau z_j/z_i;s)}.
\tag{6}
$$

Equation (5), including every Cartan and pair factor, proves the exact density identity

$$
\boxed{
F_N(s^{-a}\tau,u;Z)
=u^{d_Ga(a+1)/2}E_N(\tau,u;Z)^aF_N(\tau,u;Z).
}
\tag{7}
$$

The exponent is \(d_G=(N-1)+2\binom N2\). In particular, the \(U(1)\) normalization changes the quadratic depth exponent and cannot be omitted.

There is also an exact root-shift identity. Put

$$
\phi_{\tau,u}(z)=
\frac{\theta(\tau z;s)\theta(uz;s)}
{\theta(z;s)\theta(\tau uz;s)},
\qquad
J_{\tau,u}(z)=\frac{\phi_{\tau,u}(z)}{\phi_{\tau,u}(1/z)}.
\tag{8}
$$

The balancing of the four theta arguments implies

$$
\phi_{\tau,u}(sz)=\phi_{\tau,u}(z),
\qquad J_{\tau,u}(sz)=J_{\tau,u}(z),
$$

$$
\boxed{
K_{\tau,u}(s^kz)=J_{\tau,u}(z)^kK_{\tau,u}(z),
\qquad k\in\mathbb Z.
}
\tag{9}
$$

Furthermore \(J_{s^{-a}\tau,u}=J_{\tau,u}\): both numerator and denominator \(\phi\) in (8) acquire the same factor \(u^{-a}\). Each pair factor in (6) is also \(s\)-elliptic in \(z\). Thus \(E_N\) is invariant under the independent root shifts \(z_i\mapsto s^{k_i}z_i\), whereas the base density has only the explicitly retained multiplier

$$
F_N(\tau,u;s^{k_1}z_1,\ldots,s^{k_N}z_N)
=F_N(\tau,u;Z)
\prod_{i<j}J_{\tau,u}(z_i/z_j)^{k_i-k_j}.
\tag{10}
$$

This nonconstant automorphy is the reason to retain a covering-space chain below. The density is not asserted to descend to an ordinary differential form on the compact elliptic quotient.

## A finite transport model

Work in ratio coordinates \(w_i=z_i/z_N\), \(1\le i<N\), and put \(w_N=1\). Let

$$
\mathbb E_s=\mathbb C^*/s^{\mathbb Z},
\qquad X=\mathbb E_s^{N-1}.
\tag{11}
$$

Enlarge the polar support of (3) to all \(s\)-translates of the ratio equations

$$
w_i/w_j\in
\{1,\tau,\tau^{-1},u,u^{-1},\tau u,(\tau u)^{-1}\}.
\tag{12}
$$

Their image is a finite translated-diagonal arrangement \(D_\tau\subset X\). Every zero or pole of \(E_N\) and \(J\), as well as every root pole of \(F_N\), is in its inverse image. Enlarging the support is harmless: the initial physical torus can be moved by small generic radial displacements off the vector diagonals and the other added sheets without crossing an actual pole. The resulting period is unchanged.

The incidence type of \(D_\tau\) can change only when a product of labels around a graph cycle equals one in \(\mathbb E_s\). It suffices to use simple cycles with at most \(N\) edges. Hence all parameter collisions are contained in

$$
\tau^A u^B=1\quad\hbox{in }\mathbb E_s,
\qquad |A|,|B|\le N,\quad (A,B)\ne(0,0).
\tag{13}
$$

Choose \(u\) off the finitely many conditions with \(A=0\), \(B\ne0\). Conditions with \(A\ne0\) give a finite set \(\Sigma_u\subset\mathbb E_s\), because multiplication by a nonzero integer on an elliptic curve has finite fibers. Include the scalar Cartan divisors \(\tau=1\) and \(\tau u=1\), already present in this list. Removing more points than necessary is allowed.

For a scalar loop in \(\mathbb E_s\setminus\Sigma_u\), the translated-diagonal arrangement has constant stratified incidence type. Transport along the loop gives an ambient isotopy of \(X\) and a homeomorphism of its complement. One can construct it locally on each constant intersection stratum and patch the compatible vector fields; compactness gives a finite subdivision of the loop.

The complement \(X\setminus D_\tau\) has a finite CW model \(K_\tau\) whose cells lie in a compact subset of the complement. For example, use a finite triangulation compatible with the finite algebraic arrangement and retract its complement onto a compact dual-cell model. These compact cells are separated from all the divisors in (12).

Lift this model to the ratio covering

$$
(\mathbb C^*)^{N-1}\longrightarrow X,
\qquad \text{deck group }\Lambda=\mathbb Z^{N-1}.
\tag{14}
$$

Its cellular chain complex has finitely many free generators over the deck-group ring \(\mathbb Z[\Lambda]\). The ambient isotopy is isotopic to the identity on \(X\), so its lift commutes with the deck group. After cellular approximation, transport along one scalar loop is a chain map \(M\) whose matrix entries are finite Laurent polynomials in the deck translations.

This supplies the quantitative statement needed here. If a finite lifted chain \(C\) represents the original root cycle, then

$$
\boxed{
\|M^aC\|_{\ell^1}\le C_0C_1^a,
\qquad
\max\{|k|:\text{deck translate }k\text{ occurs}}\le C_0+C_1a.
}
\tag{15}
$$

Indeed, the coefficient norm is submultiplicative, and Laurent exponent supports add under matrix multiplication. This argument uses a finite chain module on the abelian cover, not finite-dimensional ordinary homology. The distinction retains the multiplier in (10).

Take the scalar loop to be a path from \(\tau\) to \(s^{-1}\tau\), projected to \(\mathbb E_s\setminus\Sigma_u\). Its \(a\)-fold iteration transports the root cycle to the actual physical continuation at \(s^{-a}\tau\). Every root-pole crossing is included in this transport. Increasing gamma multiplicities when \(p=q\) do not change the enlarged complement or (15); the period on its linking cycles contains their complete jets automatically.

## Bound for the completed period

Let \(C_N(\tau)\) be the original physical cycle continued to a base value \(\tau\), and let \(M_\tau\) denote the just-described scalar-step transport. The exact completed-current identity is

$$
\boxed{
I_N(s^{-a}\tau,u;s,s)
=\frac{u^{d_Ga(a+1)/2}}{N!}
\int_{M_\tau^a C_N(\tau)}
E_N(\tau,u;W)^aF_N(\tau,u;W)\,d\mu(W).
}
\tag{16}
$$

The parameter-dependent cycle in (16) is essential. Replacing it by the original product torus would omit the continued nome residues.

On each of the finitely many compact lifted base cells, \(F_N\), \(E_N\), \(J\), and \(J^{-1}\) are bounded. If a cell is translated by \(k\), equation (10) bounds its extra multiplier by \(C^{|k|}\), while (6) is invariant. Combining this with (15) gives

$$
\left|
\int_{M_\tau^a C_N(\tau)}E_N^aF_N\,d\mu
\right|\le C e^{Ca}.
\tag{17}
$$

The finite base-cell volumes and their original orientations are retained. Closed meromorphic top forms have unchanged periods under the cellular replacement in the complement. Thus this is a bound on the transported physical cycle, not an assumed norm for a new product contour.

Equations (16)–(17) prove (1). A compact scalar set disjoint from the discriminant is covered by finitely many such transport charts, giving uniform constants there. No source domain beyond the literal full gamma density was used.

The analytic continuation is meromorphic. The relevant general contour principle is the meromorphy theorem in [Rains, *Transformations of elliptic hypergeometric integrals*, Appendix 10](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p03-p.pdf). Here it can also be applied iteratively: after a root residue, remaining pole locations are still monomials in one remaining root and the parameters; higher residues change multiplicities but not this property. All possible finite scalar pinches are contained in the lifts of (13). This use of meromorphy does not supply the estimate (17), whose proof is the explicit shift and lifted-chain argument above.

## Scalar residue and depth sum

Choose an initial radius

$$
\frac{|s|^2}{|u|}<R<1
\tag{18}
$$

whose image circle avoids \(\Sigma_u\), and put \(R_a=|s|^{-a}R\). Such an \(R\) exists because only finitely many radii modulo \(|s|^{\mathbb Z}\) are excluded. For any fixed integer scalar charge \(Q\), define the actual coefficient integral

$$
\mathcal I_{N,Q}(u;s)=
\frac1{2\pi i}\oint_{|t|=R}
t^{-Q}I_N(t,u;s,s)\,\frac{dt}{t}.
\tag{19}
$$

Equation (1) makes its outer counterpart on \(R_a\) tend to zero. The factor \(R_a^{-Q}\) changes the exponent only by a term linear in \(a\).

There are only finitely many possible pole positions in each multiplicative shell, with a number independent of depth. Around each discriminant lift, take a fixed small circle in the normalized scalar variable \(\tau\). The uniform version of (1) bounds its residue by \(C\exp[-c a^2+Ca]\), including its full possibly high-order principal part. Therefore

$$
\boxed{
\mathcal I_{N,Q}(u;s)
=-\sum_{|t_*|>R}
\operatorname*{Res}_{t=t_*}
\left[t^{-Q}I_N(t,u;s,s)\frac{dt}{t}\right],
}
\tag{20}
$$

and the sum is absolutely convergent. The finite-radius residue theorem fixes the minus sign. No separate absolute estimate of each normal derivative or each Young shape is required.

More explicitly, a pole \(t_a=s^{-a}\tau_*\) has the exact scalar-residue representation

$$
\boxed{
\operatorname*{Res}_{t=t_a}
\left[t^{-Q}I_N(t,u;s,s)\frac{dt}{t}\right]
=\frac{s^{aQ}u^{d_Ga(a+1)/2}}{N!}
\frac1{2\pi i}\oint_{\gamma_*}\tau^{-Q}
\left[\int_{M_\tau^a C_N(\tau)}E_N^aF_N\,d\mu\right]
\frac{d\tau}{\tau}.
}
\tag{21}
$$

The cycle varies with \(\tau\); the right-hand side is a scalar contour integral of the physically continued root period. It does not assert an endpoint-free product representation. All inherited continuation and closing terms remain in that period.

For the antipodal wall \(\tau_*=-1\), set \(h=1-s^{2a}t^2=1-\tau^2\). If the full continued period has principal part \(\sum_{j=1}^{J_a}B_{-j}^{(a)}h^{-j}\), then (21) is equivalently

$$
\boxed{
\operatorname*{Res}_{t=-s^{-a}}
\left[t^{-Q}I_N(t,u;s,s)\frac{dt}{t}\right]
=-\frac{(-s^{-a})^{-Q}}2
\sum_{j=1}^{J_a}
\frac{(1+Q/2)_{j-1}}{(j-1)!}\,B_{-j}^{(a)}.
}
\tag{22}
$$

This follows from \(dt/t=-dh/[2(1-h)]\) and retains every normal coefficient. At \(Q=0\), every coefficient has weight \(-1/2\), including any third-order antipodal term. The convergent contour expression (21) evaluates their complete combination without first separating its jets.

## Original trace and scope

The argument starts from the original \(N\)-root physical integral. The \(SU(N)\) determinant constraint is imposed there. Passing to \(w_i=z_i/z_N\) is a finite isogeny of normalized compact tori: its degree \(N\) cancels its determinant-\(N\) coarea factor. It introduces neither an extra factorial nor an unmarked attached slot. If the trace is represented by Fourier projection, that projection is performed on the original root sum and transported with the same cycle. All residue descendants inherit its original marks.

The companion [\(N=4\) fixed-circle completion](double-scalar-n4-even-depth-completion.md) shows why the transport in (16) matters: even summing its ordinary-root terms across all deficits does not remove the third-order antipodal contribution. Formula (16) supplies the larger physical completion through the actual continuation operator, and (20) sums it in the stated chamber. It does not claim a particular cancellation of individual generic-nome Laurent coefficients.

At \(|u|>1\), the exact prefactor in (7) grows quadratically with depth. The present norm then gives no convergent outward sum; it does not prove that the signed sum diverges. For independent nomes, the quotient by one nome retains infinitely many translates from the other, so the finite arrangement argument above no longer applies unchanged. Extending either feature is a separate problem. The result established here is the full fixed-rank physical depth sum for equal nomes and one interior scalar.
