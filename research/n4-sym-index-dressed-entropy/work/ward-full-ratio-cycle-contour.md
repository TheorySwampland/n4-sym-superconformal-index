# Fixed contour for a full-ratio cycle insertion

Date: 2026-10-20. The complete Ward-dressed one-cell creator has an exact contraction with every lowering mode. Its apparent additive-content resolvent pole cancels before any estimate. Two fixed circles then give a fugacity coefficient bound without shrinking their radii with the cycle length or the sum of removed contents. The same statement applies after summing the complete one-cell thermal block. The bound still contains an absolute lowering-path mass in the modified Macdonald basis; it neither estimates that mass at mixed parameter resonances nor bounds the complete thermal trace. This derivation awaits independent review.

## Current identity

Use the conventions of [the lowering-mode contraction note](ward-mode-contraction.md). Put

$$
c=qu,\qquad
\mathsf B\widetilde H_\lambda
=B_\lambda\widetilde H_\lambda,\qquad
B_\lambda=\sum_{\square\in\lambda}\chi_\square,\qquad
\chi_{(i,j)}=q^{j-1}u^{i-1},
$$

$$
E_k=\nabla^kp_1\nabla^{-k},\qquad
F_k=\nabla^{-k}\partial_{p_1}\nabla^k,\qquad
Y_m=\partial_{p_m}.
$$

The creator $E_k$ multiplies a one-cell Pieri coefficient by $\chi^k$, while $F_k$ does the same on a one-cell removal. Define

$$
E(t)=\sum_{k\geq0}t^kE_k,\qquad
G_m=[Y_m,\mathsf B],\qquad
J_m(t)=[G_m,E(t)].
\tag{1}
$$

For $m\geq2$, one has $[Y_m,E_0]=0$. The identities $[\mathsf B,E_k]=E_{k+1}$ and Jacobi therefore give

$$
[Y_m,E_{k+1}]
=[G_m,E_k]+[\mathsf B,[Y_m,E_k]].
$$

Consequently the series

$$
\mathcal F_m(t):=\frac{[Y_m,E(t)]}{t}
=\sum_{k\geq0}t^k[Y_m,E_{k+1}]
$$

satisfies the exact formal identity

$$
\boxed{
(1-t\,\operatorname{ad}_{\mathsf B})\mathcal F_m(t)
=J_m(t).
}
\tag{2}
$$

Here $\operatorname{ad}_{\mathsf B}(A)=[\mathsf B,A]$. The quotient by $t$ is regular by the preceding commutation relation.

At generic parameters, the matrix entry from $\widetilde H_\mu$ to $\widetilde H_\lambda$ obeys

$$
\boxed{
\bigl(1-t(B_\lambda-B_\mu)\bigr)
(\mathcal F_m)_{\lambda\mu}(t)
=(J_m)_{\lambda\mu}(t).
}
\tag{3}
$$

When a nonzero term is represented by a chain of $m-1$ cell removals, $B_\lambda-B_\mu$ is minus the sum of those removed contents. Equation (3) is the generating form of the divided difference involving that sum in the earlier contraction formula.

## Genuine pole

Every nonzero matrix entry of $E(t)$ is

$$
E(t)_{\nu\mu}
=\frac{(p_1)_{\nu\mu}}{1-t\chi_{\nu\setminus\mu}},
\qquad |\nu/\mu|=1.
\tag{4}
$$

Thus each fixed matrix entry of $[Y_m,E(t)]$, and hence of $\mathcal F_m(t)$, is a finite sum whose poles occur only at reciprocals of actual one-cell contents. In particular, it is holomorphic for $|t|<1$ whenever $|q|,|u|\leq1$ and the chosen Macdonald coordinate basis is defined.

It follows that the apparent pole of the right side of

$$
(\mathcal F_m)_{\lambda\mu}(t)
=\frac{(J_m)_{\lambda\mu}(t)}
{1-t(B_\lambda-B_\mu)}
\tag{5}
$$

cancels whenever it is not a genuine one-cell pole. If $B_\lambda-B_\mu\neq0$ and its reciprocal lies in the unit disc, the numerator in (5) vanishes there.

This cancellation holds for the complete entry of $J_m$, after its contraction terms have been combined. It is not asserted for each Cartan term or each separate lowering path. The operator identity (2) also holds in the regular power-sum realization; the scalar comparison below specifically uses the diagonal Macdonald coordinates in (3).

## Two-circle division

The required elementary analytic statement avoids an additive-content restriction.

Let $F,J$ be scalar holomorphic functions on $|t|<1$, let $\delta\in\mathbb C$, and suppose

$$
(1-\delta t)F(t)=J(t).
\tag{6}
$$

For $0\leq s<1$, set

$$
r_1=\frac{1+s}{2},\qquad
r_2=\frac{3+s}{4},\qquad
\epsilon=\frac{r_2-r_1}{r_1+r_2}.
$$

If $|\delta|\leq2/(r_1+r_2)$, then $|1-\delta t|\geq\epsilon$ on $|t|=r_1$. Otherwise the same lower bound holds on $|t|=r_2$. Since $F$ is holomorphic on both discs, the maximum-modulus principle gives

$$
\sup_{|t|\leq r_1}|F(t)|
\leq\epsilon^{-1}\sup_{|t|\leq r_2}|J(t)|.
\tag{7}
$$

Applying the Cauchy estimate to the Taylor coefficients of $F$ yields

$$
\boxed{
\|F\|_s
\leq
\frac{16}{(1-s)^2}
\sup_{|t|\leq r_2}|J(t)|,
\qquad
\|F\|_s=\sum_{k\geq0}|[t^k]F|s^k.
}
\tag{8}
$$

Indeed, the exact prefactor furnished by this argument is
$(5+3s)(1+s)/(1-s)^2$, which is at most the displayed constant. The estimate is uniform in $\delta$. The regularity assumption on $F$ is essential; a quotient with an uncancelled pole inside the disc does not satisfy it.

Combining (3), (4), and (8) proves

$$
\boxed{
\|(\mathcal F_m)_{\lambda\mu}\|_s
\leq
\frac{16}{(1-s)^2}
\sup_{|t|\leq(3+s)/4}|(J_m)_{\lambda\mu}(t)|.
}
\tag{9}
$$

The radii and the constant are independent of $m$, $B_\lambda-B_\mu$, and the external degree. In particular, this step does not require the sum of the removed contents to be smaller than a contour radius.

## Retained contraction word

For clarity, the right side of (9) has a finite current description. The mode identity already proved in [the lowering-mode note](ward-mode-contraction.md) is

$$
G_m
=\frac1m\sum_{j=0}^{m-1}(-1)^j\binom{m-1}{j}
F_0^jF_1F_0^{m-1-j}.
\tag{10}
$$

Let

$$
\mathscr C(t)=\sum_{k\geq0}C_kt^k,\qquad
C_k=[F_0,E_k].
$$

These are diagonal Cartan currents, with $C_0=I$, and

$$
[F_0,E(t)]=\mathscr C(t),\qquad
[F_1,E(t)]=\frac{\mathscr C(t)-I}{t}.
\tag{11}
$$

Expanding the commutator of each word in (10) with $E(t) produces $m-1$ surviving lowering letters and one factor from (11). The total numerical coefficient mass is at most

$$
\frac1m\sum_{j=0}^{m-1}\binom{m-1}{j}\,m
=2^{m-1}.
\tag{12}
$$

At most one surviving lowering letter is $F_1$; all others are $F_0$.

Fix generic complex $q,u$ with $|q|\leq Q<1$, $|u|\leq U<1$. The corner-product estimate in [the physical first-mark note](ward-physical-firstmark.md), equation (4), supplies a finite constant $B(Q,U,r)$ such that

$$
\sup_\nu\left\|
\frac{\mathscr C_\nu(t)-1}{t}
\right\|_r\leq B(Q,U,r).
$$

Thus both factors in (11) have modulus at most

$$
K(Q,U,r):=1+(1+r)B(Q,U,r)
\tag{13}
$$

on $|t|\leq r$, uniformly in the intermediate partition.

To state exactly what is still charged, define

$$
\mathfrak P_{\lambda\mu}^{(\ell)}
:=
\sum_{\mu=\nu_0\supset\nu_1\supset\cdots\supset\nu_\ell=\lambda
\atop|\nu_{j-1}/\nu_j|=1}
\prod_{j=1}^{\ell}
\left|(F_0)_{\nu_j,\nu_{j-1}}\right|.
\tag{14}
$$

An empty chain has its usual identity value. In a nonempty chain, a surviving $F_1$ adds a factor whose modulus is at most one. Equations (10)–(14) therefore give the explicit, but conditional in its remaining path factor, estimate

$$
\sup_{|t|\leq r}|(J_m)_{\lambda\mu}(t)|
\leq2^{m-1}K(Q,U,r)
\mathfrak P_{\lambda\mu}^{(m-1)}.
\tag{15}
$$

The path factor can have mixed-parameter normalization poles. No uniform bound for (14), and no joint $(q,u)$ coefficient estimate obtained from (15), is asserted.

## Complete ratio

Let

$$
R_\lambda(\xi)
=\prod_{\square\in\lambda}
\frac{1-\xi\chi_\square}{1-c\xi\chi_\square},
\qquad
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda(\xi)\widetilde H_\lambda,
\qquad
\mathsf P_\xi=\mathsf R_\xi p_1\mathsf R_\xi^{-1}.
$$

The complete one-cell dressing, equivalently [the Theta-circuit identity](ward-theta-circuit.md), is

$$
\mathsf P_\xi
=p_1-(1-c)\xi\sum_{k\geq0}(c\xi)^kE_{k+1}.
$$

Hence, for every $m\geq2$,

$$
\boxed{
[Y_m,\mathsf P_\xi]
=-(1-c)\xi\,\mathcal F_m(c\xi).
}
\tag{16}
$$

Together with (2), this can also be written

$$
(1-c\xi\,\operatorname{ad}_{\mathsf B})
[Y_m,\mathsf P_\xi]
=-(1-c)\xi\,J_m(c\xi).
\tag{17}
$$

The full evaluation numerator and denominator are retained in (16). No expansion into powers of the zero mode or separate Macdonald projectors has been used.

For fixed generic complex $q,u$ as above and $0\leq\rho<1$, equations (9), (15), and $|c|\leq1$ imply

$$
\boxed{
\|[Y_m,\mathsf P_\xi]_{\lambda\mu}\|_\rho
\leq
\frac{16\,2^m\rho}{(1-\rho)^2}
K\!\left(Q,U,\frac{3+\rho}{4}\right)
\mathfrak P_{\lambda\mu}^{(m-1)}.
}
\tag{18}
$$

Here only the $\xi$ coefficient norm is taken. The displayed mode cost outside the unestimated path mass is exponential with a universal base.

## Complete thermal block

The same cancellation can be used after summing the thermal series. With the independent degree fugacity $h$, put $W=h^D\mathsf R_\xi$ and retain the exact block from [the whole-block thermal identity](ward-block-kms.md):

$$
\mathcal A_{p_1}
=\frac{\operatorname{Ad}_W}{1-\operatorname{Ad}_W}p_1
=\sum_{j\geq1}h^j\mathsf R_\xi^jp_1\mathsf R_\xi^{-j}.
\tag{19}
$$

Its one-cell multiplier is $h(1-\xi\chi)/[(1-h)+(h-c)\xi\chi]$. Set

$$
t_*=\frac{(c-h)\xi}{1-h}.
$$

Summing the multiplier before contraction gives the exact identities

$$
\mathcal A_{p_1}
=\frac{h}{1-h}p_1
-\frac{h(1-c)\xi}{(1-h)^2}
\sum_{k\geq0}t_*^kE_{k+1},
$$

$$
\boxed{
[Y_m,\mathcal A_{p_1}]
=-\frac{h(1-c)\xi}{(1-h)^2}\,
\mathcal F_m(t_*),
\qquad m\geq2.
}
\tag{20}
$$

These hold as formal series and preserve the entire Ward multiplier in the thermal block.

Let $0\leq H,\rho<1$ satisfy

$$
s_*:=\frac{\rho(1+H)}{1-H}<1.
\tag{21}
$$

At fixed $q,u$, the joint $(h,\xi)$ coefficient norm of $t_*$ is at most $s_*$. Composition of absolutely summable series in (20), followed by (9) and (15), proves

$$
\boxed{
\|[Y_m,\mathcal A_{p_1}]_{\lambda\mu}\|_{H,\rho}
\leq
\frac{16\,2^mH\rho}
{(1-H)^2(1-s_*)^2}
K\!\left(Q,U,\frac{3+s_*}{4}\right)
\mathfrak P_{\lambda\mu}^{(m-1)}.
}
\tag{22}
$$

Condition (21) is the same universal small-fugacity chamber as $H(1+\rho)/(1-\rho)<1$. Its dependence has no factor of $m$ and no tangential-radius restriction.

## Remaining paired estimate

Equations (18) and (22) remove an artificial contour shrinkage from an exact arbitrary-cycle contraction. They are estimates at fixed generic complex $q,u$, with respectively a fugacity norm and a joint thermal-fugacity norm. They are not estimates of the independent $(q,u)$ Taylor coefficients.

The scalar two-circle division uses one diagonal Macdonald matrix entry. It does not provide a basis-free bound for the nonnormal operator $(1-t\,\operatorname{ad}_{\mathsf B})^{-1}$. Such a claim would discard the same mixed-resonance issue that the complete Ward ratio must resolve.

For the physical trace, the remaining lowering word must still be paired with the other source insertions and the complete weight $h^D\mathsf R_\xi$. The absolute path mass (14) has not been controlled through that pairing. Taking it separately would lose parameter-resonance cancellations. Thus the unresolved task remains the combined matching kernel and its thermal trace, particularly for thin tails. No new all-tail or entropy conclusion follows from this note.
