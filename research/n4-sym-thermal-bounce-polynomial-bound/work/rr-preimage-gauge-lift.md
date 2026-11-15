# Restricted Ramond preimage gauge lift

**Analytic completion:** [rr-analytic-preimage-ward.md](rr-analytic-preimage-ward.md) now retains the off-shell $2\ell c_0\beta_0b$ term, computes its PCO ghost image and closes the restricted full metric Ward test before momentum differentiation. The second-order interaction-source reconstruction remains open.

A concrete class of the matter preimage shifts in [rr-connection-mode.md](rr-connection-mode.md) does lift to an allowed full BRST-exact state. For the states specified below,

\[
\boxed{\Lambda_\chi=2c_1\beta_0|-3/2\rangle\otimes\chi,
\qquad
Q_B\Lambda_\chi=c_1|-3/2\rangle\otimes G_0\chi
=: \delta b,\qquad \mathcal X_0\delta b=0.}
\tag{1}
\]

The sign in (1) uses the same $c_1$-first graded mode convention as [rr-picture-relocation.md](rr-picture-relocation.md). This is a restricted lift with explicit constraints, not permission to use an arbitrary matter $G_0\chi$ as an SFT gauge variation.

For the leading TT metric matrix element, (1) and the already established PCO relocation selection rule imply a vanishing pairing with $\delta b$. Therefore any variation of the isolated same-chirality connection component must cancel in the complete metric matrix element under this restricted change. That cancellation has not been computed by retaining only its displayed physical projection.

## Admissible seed

Let $\chi$ be a first-level Ramond matter state satisfying

\[
\ell=0,\qquad L_n\chi=G_n\chi=0\quad(n>0).
\tag{2}
\]

It need not obey $G_0\chi=0$. A concrete family is $\chi=B(w)=\psi_{-1}^iw_i$ with transverse gamma-traceless $w_i$, for which the positive-mode checks are those in the relocation note. Choose its matter GSO parity so that the final state $\delta b$ lies in the desired Ramond preimage sector. The $\beta_0$ insertion carries the corresponding superghost GSO flip.

Use the vacuum conditions

\[
\gamma_n|-3/2\rangle=0\ (n\geq0),
\qquad
\beta_n|-3/2\rangle=0\ (n\geq1),
\qquad [\gamma_0,\beta_0]=1.
\tag{3}
\]

With $h_\chi=c_1|-3/2\rangle\otimes\chi$, (2)–(3) give $Q_Bh_\chi=0$. This algebraic statement holds before imposing the GSO selection on the complete gauge parameter; the latter is selected as described above.

## Full mode calculation

In the CCY supercurrent normalization $Q_B^{(G)}=-\tfrac12\sum_n\gamma_{-n}G_n^{\rm m}$, the complete commutator relevant here is

\[
\boxed{[Q_B,\beta_0]
=-\frac12G_0^{\rm m}
+\frac12\sum_n n\,c_{-n}\beta_n
-\frac12\sum_r\gamma_r b_{-r}.}
\tag{4}
\]

The second term follows from the weight-$3/2$ conformal transformation of $\beta$. The last term is the commutator with the quadratic-superghost piece of the BRST charge, whose zero-mode term is $-b_0\gamma_0^2/4$. Thus (4) does not keep only the matter supercurrent while silently omitting its ghost partners.

Every term in the two ghost sums annihilates $h_\chi$:

* For $n>0$, $\beta_n$ annihilates the $-3/2$ vacuum. For $n<0$, the positive $c_{-n}$ either gives $c_1^2=0$ or annihilates the $bc$ vacuum. The $n=0$ coefficient is zero.
* For $r\geq0$, $\gamma_r$ annihilates that vacuum. For $r<0$, $b_{-r}$ has positive index and annihilates the $c_1$ state; its anticommutator with $c_1$ is zero.

Since $Q_Bh_\chi=0$, equation (4) gives

\[
Q_B(\beta_0h_\chi)=-\frac12G_0h_\chi
=\frac12c_1|-3/2\rangle\otimes G_0\chi.
\tag{5}
\]

The last equality is the graded mode identity $\{G_0,c_1\}=0$ in the stated operator ordering. No second sign is attached by commuting through a ghost vacuum after the mode action has already been defined. Multiplying (5) by two proves the first identity in (1).

## Picture and gauge constraint

The state $\delta b$ satisfies the same positive constraints: the super-Virasoro algebra gives $G_nG_0\chi=2L_n\chi-G_0G_n\chi=0$ and $L_nG_0\chi=(n/2)G_n\chi+G_0L_n\chi=0$ for $n>0$. Its picture change is therefore the direct image map with no positive-mode correction,

\[
\mathcal X_0\delta b
=\frac12c_1|-1/2\rangle\otimes G_0^2\chi=0,
\tag{6}
\]

where $G_0^2=\ell=0$. The fixed picture phase is the same as in the relocation note; the zero is independent of that phase.

The gauge parameter has the required additional properties. The operator $\beta_0$ has ghost number $-1$, picture number zero and commutes with $L_0$ and $b_0$. It also preserves the small Hilbert space: $\beta=e^{-\phi}\partial\xi$ obeys $[\eta_0,\beta_0]=0$. Thus $\Lambda_\chi$ has the correct gauge-parameter ghost number, unchanged picture and level, and $b_0\Lambda_\chi=0$. Tensoring with a BRST-closed right-moving physical preimage gives the closed RR gauge parameter of total ghost number one; both separate $b_0$ constraints and the level-matching condition hold, hence so do the semi-relative constraints. The right-moving version is obtained with the usual graded tensor order. No additional symmetrization is needed merely to satisfy $b_0-\widetilde b_0$ when both factors already obey their separate $b_0$ constraints.

These statements concern the nonzero-momentum massive states and the explicitly described picture sector. They do not assert picture equivalence for the zero-momentum background itself.

## Constraint on the actual metric matrix element

Let $U$ be the leading physical RR ket and $W_{\rm NS}^{(2)}$ the TT metric representative. The relocation result gives equality of the complete three-point matrix elements with the PCO on the output/preimage leg or on the background. Applying it to the BRST-closed preimage change (1) yields

\[
\boxed{\langle\delta b,\,XW_{\rm NS}^{(2)},\,U\rangle
=\langle\mathcal X_0\delta b,\,W_{\rm NS}^{(2)},\,U\rangle=0,}
\tag{7}
\]

with the analogous right factor understood for the closed string. The equality uses the no-$\eta$ selection rule for $Q_BW$, not an assumption that the metric background solves the homogeneous BRST equation.

The new same-chirality matter source has a nonzero $G_0$ defect and can have a nonzero pairing variation by itself. Equation (7) therefore supplies a concrete compatibility test on the other allocations and auxiliary parts of the completed metric insertion. It does not turn the isolated $16/9$ entry into a cohomology-invariant interaction, nor does it identify an arbitrary finite correction that could be chosen to repair it. The full sum must satisfy the fixed identity (7).

This closes the existence of the restricted preimage gauge lift. It leaves the actual second-order metric/RR-squared/ghost source reconstruction to be evaluated in the same field and picture convention. No previous physical projection has been recomputed and no mass value is used.
