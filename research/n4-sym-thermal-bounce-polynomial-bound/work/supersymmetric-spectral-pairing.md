# Supersymmetric spectral pairing and closure

This note attempts to close the hierarchy in [thermal-superward.md](thermal-superward.md) using chiral charge closure, positive supersymmetry anticommutators, and paired thermal states. It obtains an exact transition-level relation and a regulated inverse-charge identity. It also constructs an exact supersymmetric quantum-mechanical family in which all these structures coexist with exponentially large continued correlators. The construction is **not a CFT or a counterexample to problem 117**: its purpose is to delimit an argument using these algebraic and thermal bounds alone.

## A paired transition

Normalize one conserved complex charge by

$$
Q^2=0,\qquad \{Q,Q^\dagger\}=H,\qquad[H,Q]=0.
$$

On a standard positive-energy doublet with even state $|B,E\rangle$ and odd state $|F,E\rangle$, choose

$$
Q_E=\sqrt E\,|B,E\rangle\langle F,E|.
$$

Consider two doublets of this same orientation, at energies $E_m,E_n>0$. An even block of a chiral operator satisfying $[Q,A]=0$ has the form

$$
A_{mn}=
\begin{pmatrix}b_{mn}&0\\0&f_{mn}\end{pmatrix},
\qquad
f_{mn}=\sqrt{\frac{E_n}{E_m}}\,b_{mn}.
$$

This follows directly from $Q_mA_{mn}=A_{mn}Q_n$. Define the fermionic descendant $\chi=[Q^\dagger,A]$. Its only nonzero entry in this block is

$$
(\chi_{mn})_{FB}
=\frac{E_m-E_n}{\sqrt{E_m}}\,b_{mn}.
$$

The ordinary Hilbert–Schmidt weights therefore obey the exact identity

$$
\boxed{
\|\chi_{mn}\|_{\rm HS}^2
=\frac{(E_m-E_n)^2}{E_m+E_n}\,
\|A_{mn}\|_{\rm HS}^2.
}
$$

Degenerate copies with the same orientation allow matrix-valued $b_{mn}$ and the same identity after taking the Hilbert–Schmidt norm. This is one allowed paired-channel structure, not a classification of every extended-supersymmetry transition: other Clifford structures or oppositely oriented doublets can have different relations.

For a directed block and its adjoint, let $\omega=E_n-E_m>0$. The scalar commutator spectral contribution has thermal factor $e^{-\beta E_m}-e^{-\beta E_n}$, whereas the fermionic anticommutator contribution has the plus sign. In this channel,

$$
\frac{\rho_F^{(mn)}(\omega)}{\rho_B^{(mn)}(\omega)}
=\frac{\omega^2}{E_m+E_n}
\coth\frac{\beta\omega}{2}.
$$

KMS supplies the hyperbolic factor, but does not remove the dependence on both state energies. Even in this simple class, a one-sided estimate is only

$$
0\leq\rho_F^{(mn)}(\omega)
\leq\omega\coth\frac{\beta\omega}{2}\,
\rho_B^{(mn)}(\omega).
$$

It bounds the descendant in terms of the scalar, not the scalar in terms of the descendant. At fixed transfer $\omega$, the sum $E_m+E_n$ can grow without bound. At zero transfer, the descendant can vanish while the scalar transition does not. An attempted inverse bound therefore needs additional information on the two-energy distribution and on small transfers.

## The Ward identity retains a charge insertion

There is an equivalent exact operator identity. For $[Q,A]=0$ and $\chi=[Q^\dagger,A]$, graded Jacobi gives $\{Q,\chi\}=[H,A]$. Since $[Q,A^\dagger]=-\chi^\dagger$, the graded variation of the odd product $\chi(\tau)A^\dagger(0)$ is

$$
\delta_Q\bigl(\chi(\tau)A^\dagger(0)\bigr)
=[H,A(\tau)]A^\dagger(0)
+\chi(\tau)\chi^\dagger(0).
$$

The ordinary thermal trace thus satisfies

$$
\boxed{
\partial_\tau\langle A(\tau)A^\dagger(0)\rangle_\beta
+\langle\chi(\tau)\chi^\dagger(0)\rangle_\beta
=2\langle Q\chi(\tau)A^\dagger(0)\rangle_\beta.
}
$$

All products here are understood in a common regulated domain. In a supersymmetric vacuum the charge-inserted term can vanish. In the thermal state it is the boundary defect already identified in the previous note. Positivity of $\{Q,Q^\dagger\}$ does not replace this insertion by the single number $\langle H\rangle_\beta$.

The usual Bose and Fermi KMS occupation factors apply separately to their spectral functions. They do not assert equality of those spectral functions. A local illustration is the thermal Wess–Zumino calculation in [Kratzert, hep-th/0303260v1, §§2 and 5–7](https://arxiv.org/html/hep-th/0303260), where component self-energies and the supercurrent contribution are needed to satisfy the Ward identities. This is not a calculation of the SYM cubic channel.

## A regulated inverse supercharge

The positive anticommutator permits a useful algebraic homotopy, but not an automatic thermal bound. For $\eta>0$ set

$$
K_\eta=Q^\dagger(H+\eta)^{-1}.
$$

Then

$$
\{Q,K_\eta\}=\frac{H}{H+\eta},
\qquad
\|K_\eta\|\leq\frac1{2\sqrt\eta},
$$

the norm bound following from $\sup_{E\geq0}\sqrt E/(E+\eta)=1/(2\sqrt\eta)$. For an even $Q$-closed $A$,

$$
A=\{Q,K_\eta A\}
+\eta(H+\eta)^{-1}A.
$$

At fixed $\eta$, the inverse-charge factor is bounded, but the remainder need not be small. Sending $\eta\to0$ leaves the zero-energy projection and requires an inverse energy gap. On the positive-energy subspace with gap $E_{\rm gap}$, $K=Q^\dagger H^{-1}$ has norm at most $E_{\rm gap}^{-1/2}$. The compact-cylinder gap vanishes in the flat limit; for an individual relativistic charge the positive operator may instead be a null component $H\pm P_i$, with further small eigenvalues.

More basically, a $Q$-exact insertion in an ordinary Gibbs trace is not zero. The right side still generates the charge-inserted Ward correlator. The next example has a fixed gap equal to one and a uniformly bounded inverse charge, yet the attempted closure fails. Thus a disappearing infrared gap is not the only issue.

## An exact charged supersymmetric family

Set $\beta=1$ and take five states

$$
|0\rangle,\quad |B_1\rangle,\quad |F_1\rangle,\quad
|B_\Omega\rangle,\quad |F_\Omega\rangle,
\qquad \Omega>1.
$$

The vacuum and the $B$ states are even; the $F$ states are odd. Define

$$
H=\operatorname{diag}(0,1,1,\Omega,\Omega),
$$

$$
Q=|B_1\rangle\langle F_1|
+\sqrt\Omega\,|B_\Omega\rangle\langle F_\Omega|.
$$

This has a unique zero-energy vacuum and exactly satisfies $Q^2=0$, $\{Q,Q^\dagger\}=H$. Fix $0<\gamma<1/2$, put $\omega=\Omega-1$, and set

$$
s_\Omega^2=\frac{e^{-\gamma\omega}}{1+\Omega},
$$

$$
A_\Omega=|B_1\rangle\langle0|
+s_\Omega\left(
|B_1\rangle\langle B_\Omega|
+\sqrt\Omega\,|F_1\rangle\langle F_\Omega|
\right).
$$

Direct multiplication gives $[Q,A_\Omega]=0$. The Hermitian observable is $O_\Omega=A_\Omega+A_\Omega^\dagger$. One may also retain a genuine charge selection rule:

$$
R=\operatorname{diag}(0,3,4,0,1),
\qquad [R,Q]=-Q,\qquad[R,A_\Omega]=3A_\Omega.
$$

The ordinary zero-chemical-potential Gibbs state is $R$ invariant, and $\langle O_\Omega\rangle_\beta=0$.

The vacuum two-point function is fixed throughout the family:

$$
\langle0|O_\Omega(\tau)O_\Omega(0)|0\rangle=e^{-\tau}.
$$

Moreover,

$$
\|O_\Omega\|^2=1+s_\Omega^2\leq\frac32,
\qquad
\langle H\rangle_\beta
=\frac{2e^{-1}+2\Omega e^{-\Omega}}
{1+2e^{-1}+2e^{-\Omega}}
\leq\frac4e.
$$

Every fixed thermal energy moment is uniformly bounded as well. The first descendant is

$$
\chi_\Omega=[Q^\dagger,A_\Omega]
=|F_1\rangle\langle0|
-(\Omega-1)s_\Omega|F_1\rangle\langle B_\Omega|.
$$

Its norm is uniformly bounded because $(\Omega-1)^2s_\Omega^2$ is a polynomial times a decaying exponential. The same observation applies to every fixed word of graded supercharge variations or Hamiltonian commutators acting on $A_\Omega$: each high-energy matrix element gains only a fixed polynomial in $\sqrt\Omega$. Constants can depend on the chosen word, but not on $\Omega$.

The gap is one, so $Q^\dagger H^{-1}$ on the positive-energy subspace has norm one. In fact $P_0A_\Omega=0$ and

$$
A_\Omega=\{Q,Q^\dagger H^{-1}A_\Omega\},
$$

with a uniformly bounded odd preimage. Thus even this particularly favorable inverse-charge relation does not eliminate the thermal Ward term.

## Exact continued correlator

The partition function is $Z_\Omega=1+2e^{-1}+2e^{-\Omega}$. Summing the vacuum–low and low–high transitions gives

$$
G_\Omega(z)=\frac1{Z_\Omega}
\left[
e^{-z}+e^{-(1-z)}
+e^{-1-\gamma\omega}
\left(e^{-\omega z}+e^{-\omega(1-z)}\right)
\right].
$$

It is entire, obeys the thermal reflection relation, and has positive spectral weights. In the whole physical strip,

$$
|G_\Omega(x+iy)|\leq G_\Omega(x)
\leq G_\Omega(0)\leq\frac32,
\qquad0\leq x\leq1.
$$

The high-energy correction and all its fixed-order derivatives are exponentially small on physical-strip compact subsets. The same physical-strip boundedness holds for each fixed bounded descendant just described.

At the geometric endpoint $z_b=(-1+i)/2$, however,

$$
|G_\Omega(z_b)|
\geq
\frac{e^{-1}}{Z_\Omega}
e^{(1/2-\gamma)\omega}
-\frac{e^{-1}}{Z_\Omega}
e^{-(3/2+\gamma)\omega}
-C,
$$

where $C$ is independent of $\Omega$. Taking $\omega=N^2$ and $\gamma=1/4$ gives growth proportional to $e^{N^2/4}$. A fixed nonzero external factor such as $z_b^6$ would not change this growth rate.

This is an exact failure of a generic bound based only on the positive supersymmetry algebra, chiral charge closure, an $R$-invariant Gibbs state, fixed vacuum normalization, thermal energy bounds, and bounds on finitely many descendants. The model has no four-dimensional locality, conformal short-distance singularity, radial OPE, or full superconformal shortening representation. It does not invalidate a bound that uses those additional specific properties of SYM.

## Extended charges

The obstruction is not restricted to one complex supercharge. For any fixed positive integer $m$, replace each positive-energy doublet by the fermionic Fock space $\Lambda^\ast\mathbb C^m$. Let $f_j$ be annihilation operators and define $Q_j=\sqrt E\,f_j$ on the energy-$E$ multiplet. Then

$$
\{Q_i,Q_j^\dagger\}=\delta_{ij}H,
\qquad \{Q_i,Q_j\}=0.
$$

On the high-to-low block take $A_\Omega=s_\Omega\Omega^{F/2}$, with $F$ the fermion-number operator, and add the vacuum-to-empty-low-state matrix element of size one. Choosing

$$
s_\Omega^2=\frac{e^{-\gamma\omega}}{(1+\Omega)^m}
$$

makes $[Q_j,A_\Omega]=0$ for every $j$, because $f_j r^F=r\,r^Ff_j$ with $r=\sqrt\Omega$. Summing over occupations gives the same high-transition weight:

$$
s_\Omega^2\sum_{F=0}^m\binom mF\Omega^F=e^{-\gamma\omega}.
$$

The previous correlator formula therefore holds with $Z_\Omega=1+2^me^{-1}+2^me^{-\Omega}$. Uniform boundedness of the probe, each fixed descendant, and thermal energy moments remains true. The charge $R=3P_{\rm low}+F$ again gives $[R,A_\Omega]=3A_\Omega$ and $[R,Q_j]=-Q_j$. This realizes an extended supersymmetry trace algebra, not the full four-dimensional superconformal algebra.

## Implication for the research problem

Exact supersymmetric spectral pairing leaves transition functions that depend on both energies; the KMS statistical factors do not remove them. A bounded resolvent can represent a chiral insertion as a supersymmetry variation plus a residual term, but the ordinary Gibbs Ward identity retains a nonzero charge insertion. Neither operation yields the needed continued amplitude bound from energy density.

There are stronger results for particular high-energy observables. [Caron-Huot, arXiv:0808.0155v1, §§2–5](https://arxiv.org/html/0808.0155v1) finds supersymmetric leading thermal effects in several weak- and strong-coupling effective descriptions. Those are restricted asymptotic statements, not an all-frequency identity or a uniform inverse-transition bound for the normalized cubic thermal correlator after the specified continuation.

The remaining useful input must therefore control the relevant two-energy transition distribution or the supercurrent-inserted correlator with its analytic continuation, using additional local superconformal dynamics. This note supplies no such estimate for the actual SYM sequence and no counterexample to its polynomial proposition.
