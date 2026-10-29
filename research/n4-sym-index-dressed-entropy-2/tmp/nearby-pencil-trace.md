# Exact first-order trace of a nearby pencil

Date: 2026-10-28. Fifteenth analytic batch. Status: a new noncritical pencil exclusion and an exact vanishing trace for the first-order physical unfolding, awaiting independent review. The exploration entry and fifteenth coordination were read in full. No numerical scan or unchanged-proof review was used.

The complete nonlinear Hirota identity is an input. Away from a spectral zero, it proves that a fixed primitive pencil of character order greater than four contains no regular nonendpoint physical Bethe configuration. The actual unfolding must therefore leave that pencil.

At the critical parameter, a different exact identity holds: the full tangential first-order flavour obstruction vanishes along the entire regular pencil. Its proof is a meromorphic pushforward calculation that retains every contact pole of the pencil residual. This is stronger than a finite Taylor calculation at the standard point. It does not prove higher-order persistence, bound a nearby complete residue, or remove any original transport cap.

## Actual row residual

Use the notation of [the exact theta-pencil theorem](theta-pencil-current.md). The standard quotient lattice is

\[
L_H=\omega(\mathbb Z+\sigma\mathbb Z),\qquad
z=u/\omega,\quad\beta=\alpha/\omega,
\]

and the completed character section is

\[
T_\chi(u)=\omega^{-1}e^{\kappa z}
\frac{\theta'(0)\theta(z+\eta)}{\theta(z)\theta(\eta)}.
\]

The exact pencil $Q_a=Q_0(1-aT_\chi)$ includes all $N$ roots, with the fixed original SU Abel class. Its roots satisfy $T_\chi(u_i(a))=a^{-1}$. Put

\[
\lambda=2\pi i\omega\Lambda_\chi,
\qquad r=e^{\kappa\beta},
\qquad
K_\theta=\frac{r^2\theta(2\beta)\theta(\beta)^2\theta(\eta)}{\theta'(0)}.
\]

For the reduced Wronskians

\[
w_v(z)=\theta(z+v)\theta(z+\eta)
-e^{\kappa v}\theta(z+v+\eta)\theta(z),
\]

define the meromorphic function on $E_\sigma$

\[
\boxed{
J(z;\alpha)=
\frac{K_\theta\theta(z)\theta(z+\eta)\theta(2z+\eta)}
{w_{2\beta}(z-2\beta)w_\beta(z)^2}.}
\tag{1}
\]

The numerator and denominator have identical theta multipliers, so $J$ is genuinely elliptic on the quotient torus. At every regular root of every pencil member, the actual row multiplier is exactly

\[
\boxed{A_i(u(a);\alpha)-1=\lambda(\alpha)J(u_i(a)/\omega;\alpha).}
\tag{2}
\]

All self-factors and period carries are included in (2). In particular the self-factor $R_\alpha(0)=-1$ is the one used in deriving the Hirota row formula. Equation (2) is not a replacement of the physical map by its linearization.

## A noncritical pencil cannot supply the whole physical fiber

Let $d=\operatorname{ord}\chi$ and pass to $E'=E_\tau/\ker\chi$. On $E'$, $T_\chi$ is an elliptic function of degree $d$. Its poles form the cyclic order-$d$ group $H/\ker\chi$, and translation by a generator multiplies $T_\chi$ by a primitive $d$th root of unity.

Consider a finite nonzero pencil parameter $a$ for which the $d$ distinct roots on $E'$ are regular. Their projections to the quotient $E_\sigma=E'/[H/\ker\chi]$ are distinct. Otherwise two roots would differ by a nontrivial group element and their nonzero finite $T_\chi$ values would differ by a nontrivial $d$th root of unity.

Assume $\lambda\ne0$ and that this entire pencil member satisfies every physical Bethe equation. Equation (2) then forces every projected root to be a zero of

\[
\theta(z)\theta(z+\eta)\theta(2z+\eta).
\]

The first two factors cannot vanish at a finite nonzero pencil member: they correspond respectively to the pole and zero fibers of $T_\chi$. Thus all its projected roots must lie among the four points

\[
z\in-\eta/2+E_\sigma[2].
\tag{3}
\]

Consequently

\[
\boxed{d>4,\quad\lambda\ne0
\quad\Longrightarrow\quad
\text{no regular nonendpoint pencil member is a physical Bethe configuration}.}
\tag{4}
\]

The standard endpoints remain. Singular/contact members are not classified by this argument and cannot be removed from a completed current. For primitive order six, (4) is an exact obstruction to using the unchanged critical pencil as the nearby physical branch or target fiber. It does not exclude an off-pencil branch.

## Critical divisor structure

Fix a regular critical parameter $\alpha_c$ with $\lambda(\alpha_c)=0$. Assume that the order of $\beta_c$ on $E_\sigma$ is greater than four, or is infinite. This includes the large-prime torsion situation when such a critical point is considered and the generic regular moving zeros. Low-order flavour exceptions are not silently included.

Let $D_1$ and $D_2$ be the zero divisors of the nonzero degree-two theta sections $w_{\beta_c}$ and $w_{2\beta_c}$. The exact critical Hirota identity gives

\[
D_2+2\,t_{\beta_c}D_1
=t_{2\beta_c}D_2+2D_1,
\]

where $t_v$ translates a divisor by $v$. Therefore

\[
(1-t_{\beta_c})\{(1+t_{\beta_c})D_2-2D_1\}=0.
\tag{5}
\]

The divisor in braces is translation-invariant and has positive degree at most four. A nonzero invariant divisor would contain a full finite orbit of length at least five, or an infinite orbit. Hence it vanishes. Reducing the resulting relation modulo two makes $D_2$ invariant modulo two. Its degree is two, so the same orbit argument forces its multiplicities to be even. Thus

\[
\boxed{D_2=2[p],\qquad D_1=[p]+[p+\beta_c].}
\tag{6}
\]

The reflection of $w_{2\beta_c}$ gives

\[
2p+2\beta_c+\eta\in\mathbb Z+\sigma\mathbb Z.
\tag{7}
\]

The endpoint identities $w_v(0)=\theta(v)\theta(\eta)$ and $w_v(-v)=e^{\kappa v}\theta(v)\theta(\eta)$ exclude the zero and pole fibers of $T_\chi$ from the three points in (6). Regularity also excludes $2\beta_c=0$.

Put $q=p+2\beta_c$ and $m=p+\beta_c$. In (1), the point $m$ is one of the four reflection-fixed zeros of the numerator. The residual $J$ therefore has exactly the following possible principal parts:

\[
\text{double poles at }p,q,\qquad
\text{a simple pole at }m.
\tag{8}
\]

The other reflection-fixed points and the two standard endpoint fibers are zeros. A cancellation of a displayed principal coefficient only strengthens the argument below.

The exact critical numerator/denominator interchange gives

\[
\boxed{J(-z-\eta;\alpha_c)=-J(z;\alpha_c).}
\tag{9}
\]

If the double-pole coefficient at $p$ is $A$ and its residue is $B$, then the double-pole coefficient at $q$ is $-A$ and its residue is also $B$. The residue at $m$ is $-2B$, by the global residue theorem on $E_\sigma$. No contact pole in (8) is omitted.

## Exact pushforward trace

Use the original additive differential and view $T=T_\chi$ as the degree-$d$ elliptic map $E'\to\mathbb P^1$. Each lift of the critical triple in (8) has representatives

\[
u_p,\qquad u_m=u_p+\alpha_c,\qquad
u_q=u_p+2\alpha_c.
\]

The zeros of $w_{\beta_c}$ imply

\[
T(u_p)=T(u_m)=T(u_q)=:c.
\tag{10}
\]

Moreover, the double zero of $w_{2\beta_c}$ implies

\[
T'(u_p)=T'(u_q).
\tag{11}
\]

All translates of this pole triple by $H/\ker\chi$ have the same structure; their target values are the distinct multiples $c\zeta^j$. They are the only possible target poles of the meromorphic pushforward differential

\[
\Omega=T_*\bigl(J(u/\omega;\alpha_c)\,du\bigr).
\]

At a regular target value $t$, its coefficient is the complete trace

\[
\Omega(t)=
\left(\sum_{T(u)=t}\frac{J(u/\omega;\alpha_c)}{T'(u)}\right)dt.
\tag{12}
\]

This includes every point of the target fiber, with the usual multiplicity continuation at branch values. Pushforward of a holomorphic differential through a ramified point is holomorphic, so only images of the actual poles (8) need inspection.

At one value $c$ in (10), the coefficient of $(t-c)^{-2}dt$ is

\[
\sum_{T(u)=c}\operatorname{Res}_u
\bigl[J(u/\omega)(T(u)-c)\,du\bigr]
=A_u\{T'(u_p)-T'(u_q)\}=0,
\tag{13}
\]

where $A_u$ is the double coefficient in the original differential coordinate. The simple-pole coefficient is the sum of the three residues, also zero by (9). Higher target poles are impossible because the source differential has pole order at most two. This residue calculation remains valid if the map is ramified at a contact point; no division by a vanishing $T'$ is used in (13).

At zero and infinity, $J\,du$ is holomorphic at every point of the zero and pole fibers of $T$, so its pushforward is holomorphic there as well. The pushforward is consequently a holomorphic one-form on $\mathbb P^1$ and must vanish:

\[
\boxed{
\Omega=0,
\qquad
\sum_{T(u)=t}\frac{J(u/\omega;\alpha_c)}{T'(u)}=0.}
\tag{14}
\]

Returning to the original rank-$N$ torus multiplies this complete trace by $|\ker\chi|$, and therefore preserves its zero value. Equation (14) is an exact global trace identity for the actual pencil residual, with every electric/contact principal part retained.

## Actual first-order flavour response

The pencil sections depend on $H,\tau,\chi$, but not on the flavour $\alpha$. For a fixed pencil member,

\[
\partial_\alpha\log A_i\big|_{\alpha_c}
=\lambda'(\alpha_c)J(u_i(a)/\omega;\alpha_c).
\]

Differentiating $T(u_i(a))=a^{-1}$ gives

\[
u_i'(a)=-\frac1{a^2T'(u_i(a))}.
\]

Thus (14) evaluates the complete tangential obstruction exactly:

\[
\boxed{
\sum_i u_i'(a)\,
\partial_\alpha\log A_i\big|_{\alpha_c}
=0.}
\tag{15}
\]

The Abel sum makes $\sum_i u_i'(a)=0$, so the original SU common direction does not enter (15). The statement is unchanged by the fixed $2\pi i$ logarithmic normalization or by linear character-coordinate changes.

The logarithmic Bethe Jacobian is symmetric. At a regular pencil point where its only kernel is the pencil tangent, the image is the annihilator of that tangent in the holomorphic bilinear pairing. Equation (15) therefore gives a solution of the actual first-order deformation equation

\[
D_uG\,X=-\partial_\alpha G.
\tag{16}
\]

It is unique after a transverse gauge is fixed. On compact pieces where the actual normal block stays nondegenerate, this gives a holomorphic first-order normal correction to the pencil. At extra normal zeros, standard vertices, and contact members, that inversion must instead be retained in the larger coupled current. Equation (16) does not provide a uniform inverse bound there.

If additional soft directions remain, every other left-kernel projection must also vanish before (16) is solvable. The single trace (15) does not discard those projections or their equations.

## Translated cycle and node data

The projective pencil is one edge of the complete translated critical cycle. Write $d=\operatorname{ord}\chi$ and

\[
q_j(z)=e^{j\kappa z}\theta(z+j\eta),\qquad j\bmod d.
\]

A convenient cyclic normalization is obtained by first setting

\[
Q_j(z)=e^{\kappa\eta j(j-1)/2}q_j(z).
\tag{17}
\]

The operator $\mathcal T f(z)=e^{\kappa z}f(z+\eta)$ then obeys $\mathcal TQ_j=Q_{j+1}$. Theta quasi-periodicity gives $Q_d=M_dQ_0$ for a nonzero scalar $M_d$. Rescaling $Q_j$ by $M_d^{-j/d}$ makes the translation projectively cyclic. The chosen $d$th root only rescales projective coordinates and has no physical effect.

Let $X_j$ be these cyclic theta-section coordinates. At vertex $j$, the two adjacent directions are

\[
a_j=X_{j+1}/X_j,\qquad b_j=X_{j-1}/X_j.
\tag{18}
\]

Suppose the two adjacent characters are the only zero directions at the vertex, the other equations have been eliminated by their actual nonzero normal block, and the mixed cubic coefficient is nonzero. The two exact critical pencils then give a nodal reduced ideal. With compatible translated input and equation frames, its local expansion has the form

\[
G_j=(\lambda a_j,\lambda b_j)
+\gamma_j a_jb_j(a_j,b_j)
+\text{higher terms},\qquad\gamma_j\ne0.
\tag{19}
\]

For the nonzero leading parameter statement below, assume the transverse flavour direction has $\lambda'(\alpha_c)\ne0$. If that derivative vanishes, (15) still holds, but the first-order node forcing is zero and no first nonzero plumbing order is asserted here.

The standard eigenvalue is the same at every translated vertex. The tangent-residue products of the adjacent normalized sections are also the same: before the final cyclic scalar rescaling they equal

\[
r_+r_-=-e^{\kappa\eta}\omega^2
\left(\frac{\theta(\eta)}{\theta'(0)}\right)^2.
\]

The final scalar rescaling multiplies $r_+$ and $r_-$ by reciprocal factors. Thus the translation can be used to take all $\gamma_j$ equal to one common $\gamma$ in (19). Keeping separate $\gamma_j$ gives an equivalent invariant formulation below.

On the edge leaving vertex $j$, the first-order normal correction obtained from (16) has the principal part

\[
\boxed{
\partial_\alpha b_j(a_j)\big|_{\alpha_c}
=-\frac{\lambda'(\alpha_c)}{\gamma_j a_j}+O(1)
\quad(a_j\to0).}
\tag{20}
\]

This follows by inserting the first-order flavour change in (19); the first-order trace identity removes the tangential compatibility condition on the regular edge. At its other end, $b_{j+1}=a_j^{-1}$. In the $X_j=1$ chart the next normal coefficient has the corresponding principal behavior

\[
\partial_\alpha X_{j+2}\big|_{\alpha_c}
=-\frac{\lambda'(\alpha_c)}{\gamma_{j+1}}a_j^2+O(a_j)
\quad(a_j\to\infty).
\tag{21}
\]

Equations (20)–(21) retain both ends of every edge. They are the required node principal parts of a first-order meromorphic normal response, not an assertion that the response is holomorphic through a node or contact.

If a genuine nearby analytic smoothing exists, its local node parameters must begin as

\[
\mu_j=-\lambda/\gamma_j+\text{higher parameter order}.
\]

Their cycle product is the invariant necessary datum

\[
\boxed{
\prod_{j=0}^{d-1}\mu_j
\sim\frac{(-\lambda)^d}{\prod_j\gamma_j}
=(-\lambda/\gamma)^d
\quad\text{in the cyclic normalization}.}
\tag{22}
\]

Indeed an edge reparametrization $a_j\mapsto c_ja_j$ changes $b_j$ by $c_{j-1}^{-1}$, so the local node parameter changes by $c_j/c_{j-1}$ and the product is unchanged. Equation (22) is a necessary leading plumbing value. It is not a proof that these node data glue to a Bethe smoothing, or that the global normal obstruction on the arithmetic-genus-one cycle vanishes.

If the critical set has more zero directions, the scalar node model (19) is not available without keeping the additional equations. The cycle and source calculation below still apply, but (20)–(22) do not remove those equations.

## Exact full-cycle source holonomy

The total translation after the $d$ edges is

\[
h_0=-d\omega\eta\in H.
\tag{23}
\]

It belongs to $\ker\chi$. In fact, writing $\eta=u_0\sigma-v_0$ and $d\eta=a+b\sigma$ with integers $a=-dv_0$ and $b=du_0$,

\[
\chi(h_0)=e^{-2\pi i(u_0a+v_0b)}=1.
\tag{24}
\]

Hence every character in the entire cyclic subgroup $C=\langle\chi\rangle$ is trivial on $h_0$.

Choose one-period representatives $h=x_h+b_h\tau$ and a representative $h_0=x_0+b_0\tau$. The final permutation $h\mapsto h+h_0$ has integer vertical carries

\[
k_h=b_h+b_0-b_{h+h_0}.
\tag{25}
\]

The exact physical gamma automorphy is

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\exp\!\left(\sum_hk_hG_h\right),
\]

where $G_h=\log A_h$ on the chosen full target fiber. Let that logarithmic target be any linear combination of nontrivial characters in $C$, while every outside hard target is zero. It is then invariant under $h\mapsto h+h_0$ and has zero sum. Equation (25) telescopes exactly:

\[
\boxed{
\sum_h k_hG_h=0,
\qquad\text{full gamma target-fiber holonomy around the cycle}=1.}
\tag{26}
\]

This permits several powers of $\chi$ in the retained target; it is not restricted to one inverse pair. It keeps the actual period carries, including fixed two-torsion labels. The full hard normal Jacobian is transformed by label conjugacy, so its determinant is unchanged in the compatible translated frames. The corresponding ordinary-fiber residue weights therefore acquire no additional scalar holonomy from either the physical gamma source or the hard determinant.

For an additional independent character $\psi$, the carry is not silently removed. Its exact contribution is

\[
\sum_h k_h\psi(h)
=\bigl(1-\psi(-h_0)\bigr)
\sum_h b_h\psi(h),
\tag{27}
\]

and its target coefficient multiplies (27) in the exponential. Such a target may also be permuted rather than returned by the cycle. The full target orbit and this explicit factor must then remain in the current.

The unit holonomy (26) is a source-and-normal-density statement on closed ordinary target fibers. It is not a disappearance of the zero-mode differential, the node matching, a normal degeneracy, a contact pole, or an original transport seam. In particular, it does not identify a componentwise vanishing cap.

## Source, cap, and scope

The identity (14) is a trace of the unfolding obstruction, not a residue trace with the physical gamma numerator. It does not authorize multiplying the zero by an arbitrary source. The nearby complete current must still use the full gamma numerator, its period-carry correction, the entire hard normal determinant, and all off-pencil roots.

The original-current assignment is the actual global level and side construction of [the incidence record](../work/bethe-incidence-pressure.md). Refining it by a pencil neighborhood retains the level portion together with its induced side/seam, deleted-corner, and target-transport terms. A local target packet represents that level portion only after all unfolded roots and excess components are shown to stay in the chosen neighborhood. Equation (4) makes that confinement issue explicit for a nonzero eigenvalue.

The pole-free compensator gives a scalar ordinary-fiber trace, but its off-shell descent defect remains a lower-denominator cap carrier. Neither (14) nor (16) removes it. The previously evaluated basic cap has positive pressure, so no componentwise small-cap conclusion is inferred.

The new conclusions are the exact noncritical-pencil exclusion (4), the global vanishing obstruction trace (14), the conditional first-order normal response (16), its full-cycle node principal parts (20)–(22), and exact cyclic-sector source holonomy (26). The arithmetic-genus-one cycle still needs its actual higher-order normal matching and complete transported current. No all-orders nearby branch, uniformly bounded mixed packet, or rate for the original coherent complement is proved here.
