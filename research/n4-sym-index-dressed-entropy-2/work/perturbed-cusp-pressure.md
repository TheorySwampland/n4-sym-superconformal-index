# Complete cusp determinant at a shifted supporting phase

Date: 2026-10-28. Thirteenth analytic batch. The exploration entry and twelfth continuation were reread in full. The earlier intrinsic alias theorem, complete integer-wall and half-wall formulas, and primary arithmetic phase bound are inputs; their unchanged proofs were not rerun. No parameter scan was used. New derivations await independent review.

A vanishing rational phase shift removes the distinguished large-layer wall from the complete deep-cusp theorem. The shift \(1/Q\) keeps the previous torsion order and height cutoff. At its exact center, every standard label with quotient height \(Y\ge576Q\log(N+e)\) has a uniform subquadratic inverse-determinant cost, with every hard, soft, vertical, and endpoint mode retained.

The originally proposed shift \(1/Q^2\) also works and gives a stronger soft loss at a larger height cutoff; its precise scope is retained below. The \(1/Q\) center is used by the [common regulator-selection theorem](soft-regulator-pressure.md), which supplies the physical numerator interface and the remaining compact/transition selection. The complete determinant, rather than each exponentially small mode separately, has a quantitative anchor on every sufficiently small phase disk.

## Physical phase and normalization

Let \(L=\log4\). Choose any prime

\[
\log^2N\le Q=Q_N\le2\log^2N,\qquad Q>53,\qquad Q\nmid N,
\qquad \delta=\frac{2L}{2Q-1}.
\tag{1}
\]

Such a prime exists through every sufficiently large integer rank by the existing all-rank prime argument. The least eligible prime is allowed; no extra endpoint exclusions are needed here. Finitely many early ranks can be assigned arbitrary strict-chamber regulators.

Keep the original nome

\[
\tau=-\frac5{24}+iy,\qquad y=\frac{Q\delta}{2\pi},
\qquad p=q=e^{2\pi i\tau}.
\]

Write

\[
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi},
\qquad \alpha_*=\alpha_0+\frac1Q,
\qquad a_*=e^{2\pi i\alpha_*}.
\tag{2}
\]

The physical fugacities are

\[
x_*=a_*^2,\qquad u_*=v_*=\frac p{a_*}.
\tag{3}
\]

Thus their radii are unchanged and \(x_*u_*^2=p^2\). The phase change is \(2/Q\) for \(x\) and \(-1/Q\) for each equal flavor. All finite-rank fugacities remain in the original strict chamber.

For an actual standard subgroup \(H=H_{m,n,r}\), \(mn=N\), retain its complete characters, including the shear carry. Put

\[
R_\alpha(z)=
\frac{\theta_p(e^{4\pi i\alpha}z)\theta_p(ze^{-2\pi i\alpha})^2}
{\theta_p(ze^{-4\pi i\alpha})\theta_p(e^{2\pi i\alpha}z)^2},
\]
\[
\Lambda_\chi(\alpha)=
\sum_{h\in H}[1-\chi(h)^{-1}]
\left.z\partial_z\log R_\alpha(z)\right|_{z=e^{2\pi ih}},
\qquad
\mathscr D_H(\alpha)=\prod_{\chi\ne1}\Lambda_\chi(\alpha).
\tag{4}
\]

The complete grouped residue and raw Jacobian are

\[
\boxed{
\mathcal B_H(\alpha)=(-1)^{N-1}
\frac{\mathcal Z_H(\alpha)}{\mathscr D_H(\alpha)},
\qquad
H_N(\alpha)=(-1)^{N-1}N\mathscr D_H(\alpha).
}
\tag{5}
\]

Here \(\mathcal Z_H\) is the full gamma numerator with the original \(SU(N)\) Cartan factor. No selected eigenvalue, center factor, Weyl factor, or power of \(N\) is removed from (4)–(5).

The physical and numerator interface is proved in the [selection parent](soft-regulator-pressure.md). In particular, every real phase sequence \(s_N\to0\), including \(s_N=1/Q\) and its subsequently selected tiny perturbation, preserves the complete nonbasic numerator cap. Its proof holds the current phase fixed during the radial comparison, then uses the uniform Fourier tail and convergence of the finitely retained coefficients. It does not assume a fixed-phase asymptotic is automatically uniform. The complete basic residue is uniform on a fixed small phase box and retains the limiting rate \(P_0>0.027\).

## Exact cusp coordinate

Use any modular representative

\[
\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\qquad w=c\tau+d,\qquad R=|w|^2,
\]
\[
\tau'=\gamma\tau,\qquad \alpha'=\alpha_*/w,\qquad
p'=e^{2\pi i\tau'},\qquad P'=-\log|p'|=\frac{2\pi y}{R}.
\tag{6}
\]

The transformed standard subgroup is \(H_{M,g,r'}\), where

\[
M=\gcd(N,cn,dm-cr),\qquad g=N/M,\qquad0\le r'<g.
\]

Every character is transported bijectively. The quotient height is

\[
\boxed{Y=\frac{Ny}{g^2R}=\frac{MP'}{2\pi g}.}
\tag{7}
\]

The full kernel has weight one:

\[
\Lambda'_{\chi'}=w\Lambda_\chi,\qquad
\mathscr D_{H'}=w^{N-1}\mathscr D_H.
\tag{8}
\]

These are the same exact subgroup and determinant identities used in the [growing-cusp theorem](growing-cusp-determinant.md). They depend on the balance and the subgroup, not on the old flavor phase. The physical base curve stays in a fixed compact set, so

\[
R\asymp c^2+d^2,\qquad R\ge r_0>0,\qquad P'\le C.
\tag{9}
\]

## Wall arithmetic after the inverse-prime shift

The shifted torsion section is

\[
\alpha_*=-\frac{17}{36}+\frac{53}{48Q}+\frac{\tau}{2Q}.
\tag{10}
\]

Its order is exactly \(144Q\) for primes \(Q>53\). The numerator \(-68Q+159\) is coprime to \(144Q\): it is odd, is not divisible by three, and its reduction modulo \(Q\) is \(159\), whose only prime divisors are three and 53. The order of \(2\alpha_*\) is \(72Q\). In particular neither shifted flavor section collides with an order-\(N\) subgroup when \(Q\nmid N\).

After (6), the horizontal and vertical coefficients are

\[
\boxed{
A'_1=-\frac{17a}{36}+\frac{J_1}{48Q},\qquad
\beta_1=\frac{17c}{36}+\frac{K_1}{48Q},
\quad
J_1=53a-24b,\quad K_1=24d-53c.
}
\tag{11}
\]

They obey the exact identity

\[
aK_1+cJ_1=24.
\tag{12}
\]

Let

\[
\eta_1=\min\{\operatorname{dist}(g\beta_1,\mathbb Z),
\operatorname{dist}(2g\beta_1,\mathbb Z)\}.
\tag{13}
\]

Every nonzero \(\eta_1\) is at least \(1/(144Q)\). An exact wall forces \(Q\mid K_1\), because \(Q\nmid g\). Primitivity of \(\gamma\) then gives \(Q\nmid c\), and (12) gives \(Q\nmid J_1\).

The nome-direction integer entering the existing phase theorem remains

\[
K_0=24d-5c=K_1+48c.
\]

Therefore every shifted exact wall satisfies

\[
\boxed{K_0\equiv48c\not\equiv0\pmod Q.}
\tag{14}
\]

This removes the previously distinguished real wall at every layer count. It is stronger than merely checking one primitive direction. The new direction \(K_1=0\), for example, is the primitive pair \((c,d)=(24,53)\), with \(K_0=1152\ne0\), and is covered by the same endpoint phase bound.

If \(K_1=QT\), then \(\beta_1=(68c+3T)/144\). At an integer wall the unit factor is \(D=e^{2\pi iA'_1}\); at a half-integer wall it is \(E=e^{-4\pi iA'_1}\). Equation (12) makes its \(Q\)-part nontrivial. The vertical unit phases have order dividing 144, so the unit harmonics \(A\) and complete unit alias \(U\) have order dividing \(144Q\). Since \(Q\nmid M,g\), one has \(U\ne1\), and also \(U\ne-1\) whenever the integer-wall formula uses \(1-U^2\).

The soft equations retain the exact congruences

\[
A=1\ \Longrightarrow\ Q\mid b_1,\qquad
A=U\ \Longrightarrow\ Q\mid(M-b_1),
\tag{15}
\]

where \(b_1\) is the horizontal character index. Thus their total number is at most \(C(N/Q+g)\), with every vertical soft character included.

## Complete deep-cusp determinant

For every standard label admitting a representative with

\[
\boxed{Y\ge576Q\log(N+e),}
\tag{16}
\]

the actual determinant at \(\alpha_*\) satisfies

\[
\boxed{
\log|\mathscr D_H(\alpha_*)|
\ge
\frac{N-1}{2}\log\left(\frac{NY}{y}\right)
-C\left(\frac{N^2}{Qg^2}+N\log(NQ+e)\right).
}
\tag{17}
\]

The constant is absolute and effective. The assertion is uniform over all ranks, original labels, modular matrices satisfying (16), transformed shears, and admissible primes. There is no excluded real-wall direction.

Off the wall the sharper conclusion is

\[
\boxed{
Y\eta_1\ge4\log(N+e)
\quad\Longrightarrow\quad
\log|\mathscr D_H(\alpha_*)|
=\frac{N-1}{2}\log\left(\frac{NY}{y}\right)+O(N).
}
\tag{18}
\]

Both statements follow from the existing complete formulas after the new arithmetic interface (11)–(15), as detailed in the [off-wall companion](../tmp/perturbed-cusp-offwall.md) and [wall companion](../tmp/perturbed-cusp-wall.md). The quantitative changes are as follows.

* The exact off-wall factor and its aliases depend on \(\beta\) only through its two floor indices and radial margin. Their total relative error remains at most
  \[
  CN\left(1+g+\frac{g}{P'\eta_1}\right)^8e^{-2\pi Y\eta_1}.
  \]
  Under (18) it is \(O(N^{-16})\). The complete Euler and vertical products give the uniform \(O(N)\) remainder.
* On an integer wall, all nondecaying \(D\)-harmonics are resummed before estimating the remainder. On a half-integer wall the same is done for the unit \(E\)-harmonics. Every soft eigenvalue retains its first nonzero complete alias, including the opposite-end rational term when the transformed nome is close to one.
* The count (15) and \(P'\le C\) bound the full soft radial loss by
  \[
  C\left(\frac NQ+g\right)\frac{MP'}g
  \le C\left(\frac{N^2}{Qg^2}+\frac Ng\right).
  \]
  Their root and geometric prefactors cost \(O(N\log(NQ+e))\).
* Every remaining hard endpoint is protected by the polynomial phase theorem, because (14) supplies \(K_0\ne0\). The original nome \(\tau\) is unchanged. Its opposite-end alias is \(\operatorname{poly}(N,Q)e^{-cY}\), which is smaller than the polynomial lower bound throughout (16).

The last step is an arithmetic estimate for the complete endpoint expression, not an estimate of a sum from below by the moduli of its summands. The exact weight (8) gives the displayed leading term, using \(M/\sqrt R=\sqrt{NY/y}\).

### Primary arithmetic input and scope

The needed [polynomial phase lemma](../tmp/growing-cusp-phase.md) depends only on the fixed nome and the modular direction. For

\[
z=(p')^{b_1/g}e^{-2\pi i\nu/g},\qquad 1\le b_1<M,\quad Y\ge1,
\]

it states

\[
\left|1-\frac z{|z|}\right|\ge C_1(NQ+e)^{-C_2}
\qquad(K_0\ne0).
\tag{19}
\]

The constants are absolute and effective; vertical characters use elementary root separation. The source is [Waldschmidt, *A lower bound for linear forms in logarithms*, Acta Arithmetica 37 (1980), main theorem on pp. 257–258](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37125.pdf). Its coefficients may be algebraic. The application uses the fixed logarithms \(\log4\) and \(\log(-1)=i\pi\), a quadratic coefficient field, coefficient logarithmic height \(O(\log(NQ+e))\), and a nonzero linear form \(\log4-\pi\sqrt r\) for positive rational \(r\). The nonzero assertion follows from Gelfond–Schneider. These hypotheses and the exact phase-height reduction are recorded in the linked lemma.

The shift changes neither logarithm nor coefficient-field degree in this application. No nome-dependent constant is left uncontrolled, and no generic growing-level transcendence bound is used in (17).

## A determinant anchor on every tiny phase disk

The following quantitative extension is useful for the common selected regulator. It avoids an invalid continuity argument for individual soft modes of size \(e^{-cN/Q}\).

Let \(t\) be a complex phase displacement from \(\alpha_*\). There is an absolute \(c_0>0\) such that every actual \(\Lambda_\chi(\alpha_*+t)\) is holomorphic on

\[
|t|\le r_N,\qquad r_N=\frac{c_0}{QN},
\tag{20}
\]

and

\[
\boxed{
\sup_{|t|\le r_N}|\Lambda_\chi(\alpha_*+t)|
\le CQN^2,\qquad
\sup_{|t|\le r_N}\log|\mathscr D_H(\alpha_*+t)|
\le C N\log(NQ+e).
}
\tag{21}
\]

Indeed the four theta arguments have vertical coordinates \(k/n+s/(2Q)\), \(s\in\{\pm1,\pm2\}\), at the real center. Their distance modulo one from an integer is at least \(1/(2Qn)\). The prime condition makes each numerator nonzero. The base curve stays in a fixed compact set, so a disk (20) with sufficiently small \(c_0\) preserves torus clearance \(c/(QN)\). The convergent theta logarithmic derivative then bounds each complete kernel by \(CQN\). Summing its \(N\) weighted entries proves the first estimate and multiplying the actual \(N-1\) modes proves the second.

On every deep label in (16), equation (17) supplies the lower anchor

\[
\boxed{
\log|\mathscr D_H(\alpha_*)|\ge-A_N,\qquad
A_N=C\left(\frac{N^2}{Q}+N\log(NQ+e)\right).
}
\tag{22}
\]

The leading term in (17) is positive for sufficiently large rank. The height family is fixed when \(t\) varies, because \(H\), \(\tau\), and \(Y\) do not depend on the flavor phase.

Fix any \(0<\rho_N\le r_N/8\), even exponentially small in a power of \(\log N\). Apply the one-variable anchored Cartan estimate to the full determinant on the rescaled disk. The version in [Goldstein–Schlag–Voda, Lemma 2.2 and Remark 2.3](https://arxiv.org/pdf/1609.09164) has a holomorphic upper bound and a specified lower anchor; (21)–(22) supply both. For \(H_*\ge1\), the exceptional subset of the real interval \([-\rho_N,\rho_N]\) for one label has length at most \(C\rho_Ne^{-H_*}\), and outside it

\[
\log|\mathscr D_H(\alpha_*+t)|
\ge-C H_*
\left(\frac{N^2}{Q}+N\log(NQ+e)\right).
\tag{23}
\]

There are at most \(N(1+\log N)\) standard labels. Consequently a single exceptional set covers all deep labels, has real length at most

\[
CN(1+\log N)\rho_Ne^{-H_*},
\tag{24}
\]

and the lower bound (23) holds simultaneously outside it. Choosing \(H_*=C_*\log(N+e)\) with a sufficiently large fixed \(C_*\) makes this set an arbitrarily small fraction of the interval and gives the uniform deep cost

\[
\boxed{
-\log|\mathscr D_H(\alpha_*+t)|
\le C\left(\frac{N^2\log(N+e)}Q
+N\log^2(NQ+e)\right)=o(N^2).
}
\tag{25}
\]

Crucially, rescaling uses the chosen tiny radius \(\rho_N\); its logarithm does not multiply the deep anchor loss. The argument does not require individual exponentially small soft modes to vary relatively little. It keeps their complete product and its center normalization.

The [common selection construction](../tmp/soft-regulator-selection.md) combines this deep exceptional set with the separate compact/transition soft exceptional set. Its chosen real displacement preserves the physical radii, balance, numerator cap, and basic pressure. This note supplies the complete deep part of that construction; the compact soft equations are not dropped or counted as already controlled here.

## The inverse-square shift remains valid

For the original proposed center

\[
\alpha_{**}=\alpha_0+\frac1{Q^2},
\]

the exact torsion order is \(144Q^2\). The transformed coefficients are

\[
A'_2=-\frac{17a}{36}+\frac{5a-24b}{48Q}+\frac a{Q^2},
\qquad
\beta_2=\frac{17c}{36}+\frac{24d-5c}{48Q}-\frac c{Q^2}.
\tag{26}
\]

A nonzero wall margin is at least \(1/(144Q^2)\). An exact wall forces

\[
c=Qk,\qquad d\equiv2k\pmod Q,\qquad
Q\nmid k,d,a.
\tag{27}
\]

Thus \(K_0=24d-5c\equiv48k\not\equiv0\pmod Q\), and every endpoint again has the unchanged phase separation. The unit flavor has a full \(Q^2\)-part. The soft congruences strengthen to \(Q^2\mid b_1\) or \(Q^2\mid(M-b_1)\), leaving at most \(C(N/Q^2+g)\) soft modes.

Moreover \(c=Qk\ne0\) implies \(R\ge cQ^2\) and \(P'\le C/Q^2\). The full wall radial loss is therefore bounded by

\[
C\left(\frac{N^2}{Q^4g^2}+\frac{N}{Q^2g}\right).
\]

The complete alternate center theorem is

\[
\boxed{
Y\ge576Q^2\log(N+e)
\quad\Longrightarrow\quad
\log|\mathscr D_H(\alpha_{**})|
\ge\frac{N-1}{2}\log\left(\frac{NY}{y}\right)
-C\left(\frac{N^2}{Q^4g^2}+N\log(NQ+e)\right).
}
\tag{28}
\]

Off the wall the same intrinsic \(O(N)\) theorem applies with the new margin. The complete proofs for both centers are retained in the two linked perturbed-cusp companions. Equation (28) is not silently substituted into the \(1/Q\) transition cutoff or torsion count.

## Residue consequence and remaining current

At the \(1/Q\) center, (17) and the established full numerator cap give zero upper quadratic pressure for the absolute sum of all nonbasic deep-cusp residues. Equation (25) supplies the same conclusion for every common tiny phase displacement selected outside its explicit bad set. Every soft mode and the original grouped normalization remain.

The [selection parent](soft-regulator-pressure.md) adds the compact/transition estimate and states the resulting all-label denominator and complete standard-sum theorem at one legal phase sequence. That conclusion concerns the actual grouped standard residues. It does not give their incidence in the original cycle or estimate the nonstandard, continuous, and scalar-contact complement. No full-index pressure or original four-charge entropy equality is inferred here.
