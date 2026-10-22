# Cartan resolvent for the degree-one cutoff cofactor

The degree-one baseline cofactor admits an exact diagonal Cartan resolvent with the finite gauge cutoff retained. Its denominator-cleared current relation does not invert the cutoff, including at a forbidden transition to row \(N+1\). After the thermal trace, the apparent new Cartan poles cancel between the two orientations of each Pieri edge. This gives an explicit spectral expression for the degree-one pairing in [the derived Procesi trace](corner-cofactor-procesi-trace.md), and a scalar counterpart of [the derived Hecke recurrence](corner-cofactor-derived-hecke-recurrence.md).

The Cartan eigenvalue used below is already available in [the first marked Ward trace](ward-physical-firstmark.md). The new specialization keeps the physical finite cutoff and identifies its thermal resolvent and pole cancellation. It supplies no bound for the complete mixed source matrix. The deductions await independent review.

## Current with the cutoff retained

Use the ordinary Macdonald basis \(P_\lambda(h,t)\), its bilinear scalar product, the cutoff \(\mathsf R_N\), and \(H_N\) from equations (2)–(3) of the Procesi trace note. Let \(N\ge1\), and abbreviate

\[
a=t^N,\qquad b=ht^{N-1},\qquad g=h/t,
\qquad \chi=\frac{1-h}{1-t}.
\tag{1}
\]

For an edge \(\lambda\nearrow\mu\) adding the box \((i,j)\), write

\[
c_{\lambda\mu}=h^{j-1}t^{1-i},\qquad
v_{\lambda\mu}=[P_\mu](p_1P_\lambda),
\qquad
\mathsf e_kP_\lambda
=\sum_{\mu\searrow\lambda}c_{\lambda\mu}^{k}
v_{\lambda\mu}P_\mu,
\quad k\ge0.
\]

Thus \(\mathsf e_0=M_{p_1}\). Set \(\mathsf f_0=\mathsf e_0^\dagger\); then \([\mathsf f_0,\mathsf e_0]=\chi I\). On every edge, the cutoff product gives the identity without division

\[
(1-bc_{\lambda\mu})R_{N,\mu}
=(1-ac_{\lambda\mu})R_{N,\lambda}.
\tag{2}
\]

When \(\ell(\lambda)\le N\) and the new box creates row \(N+1\), its content is \(t^{-N}\), so the numerator in (2) vanishes and \(R_{N,\mu}=0\). When the initial partition already has more than \(N\) rows, both cutoff eigenvalues vanish. Consequently (2) proves the global operator identity

\[
\boxed{
[\mathsf R_N,\mathsf e_k]
=b\mathsf R_N\mathsf e_{k+1}
-a\mathsf e_{k+1}\mathsf R_N.
}
\tag{3}
\]

No inverse of \(\mathsf R_N\) occurs.

## Thermal recurrence and its diagonal solution

Put

\[
\begin{aligned}
Z_N&=\operatorname{Tr}(u^D\mathsf R_N),\\
A_k&=\operatorname{Tr}(u^D\mathsf f_0\mathsf R_N\mathsf e_k),\\
C_k&=\operatorname{Tr}(u^D\mathsf R_N[\mathsf f_0,\mathsf e_k]),
\qquad C(z)=\sum_{k\ge0}C_kz^k.
\end{aligned}
\tag{4}
\]

The requested degree-one cofactor is \(\mathcal B_{N;(1),(1)}=H_NA_0\). Moving the lowering operator cyclically between adjacent homogeneous degrees gives

\[
\operatorname{Tr}(u^D\mathsf R_N\mathsf e_k\mathsf f_0)=uA_k.
\]

Multiply (3) on the left by \(\mathsf f_0\), take the thermal trace, and use this identity. The result is

\[
\boxed{
(1-u)A_k=C_k-aC_{k+1}+(b-ua)A_{k+1}.
}
\tag{5}
\]

Define

\[
\rho=\frac{b-ua}{1-u}
=t^{N-1}\frac{h-tu}{1-u}.
\tag{6}
\]

Iteration in the formal topology gives

\[
\boxed{
A_0=\frac1{1-u}
\left[C(\rho)-a\frac{C(\rho)-C_0}{\rho}\right].
}
\tag{7}
\]

The quotient in (7) denotes its divided difference at zero; it is regular at \(\rho=0\). One formal interpretation uses \(\mathbb Q(t)[[h,u]]\): \(\rho\in(h,u)\), and at each bath degree only finitely many partitions occur. The Macdonald coefficients and all nonnegative content powers are regular in \(h\) at generic \(t\). Thus the iterated remainder tends to zero in this topology. The physical substitution \(h=tuw\) is made afterwards.

Every commutator in (4) is diagonal. Indeed, an off-diagonal add–remove path and the corresponding remove–add path add the same box and hence receive the same factor \(c^k\). Their cancellation follows from \([\mathsf f_0,\mathsf e_0]=\chi I\). To write the diagonal value explicitly, let \(\mathcal A_\lambda\) and \(\mathcal R_\lambda\) be the addable and removable content sets and define

\[
\Pi_\lambda(z)
=g\,
\frac{
\displaystyle\prod_{c\in\mathcal A_\lambda}(1-zc/g)
\prod_{c\in\mathcal R_\lambda}(1-gzc)
}{
\displaystyle\prod_{c\in\mathcal A_\lambda}(1-zc)
\prod_{c\in\mathcal R_\lambda}(1-zc)
}.
\tag{8}
\]

Then

\[
\sum_{k\ge0}[\mathsf f_0,\mathsf e_k]\big|_{P_\lambda}z^k
=\chi\frac{1-\Pi_\lambda(z)}{1-g}.
\tag{9}
\]

This is the corner formula in the first marked Ward note with modified parameters \((h,t^{-1})\). Its normalization follows from the Hall transfer \(p_m\mapsto p_m/(1-t^m)\), under which \(\mathsf e_k\mapsto E_k/(1-t)\) and \(\mathsf f_0\mapsto(1-h)\partial_{p_1}\). The underlying diagonal-commutator theorem is [Garsia–Haglund–Xin–Zabrocki, Theorem 2.2 and Theorem I.1](https://arxiv.org/pdf/1407.7916). Formula (9) is understood at generic parameters and then by rational continuation.

Substituting (9) into (7) and using \(\rho=a(g-u)/(1-u)\) yields

\[
\boxed{
\frac{\mathcal B_{N;(1),(1)}}{H_N}
=\frac{\chi t}{(1-u)(h-tu)}
\left[
\sum_\lambda u^{|\lambda|}R_{N,\lambda}\Pi_\lambda(\rho)
-uZ_N
\right].
}
\tag{10}
\]

The apparent denominator \(h-tu\) is removable in the complete numerator. The division-free value at \(h=tu\) is read from (7):

\[
A_0\big|_{h=tu}
=\frac{C_0-aC_1}{1-u}\bigg|_{h=tu}.
\tag{11}
\]

In particular, \(C_0=\chi Z_N\). If \(\mathsf B_\lambda=\sum_{(i,j)\in\lambda}h^{j-1}t^{1-i}\), then (9) also gives

\[
C_1=\chi\sum_\lambda u^{|\lambda|}R_{N,\lambda}
\bigl[1-(1-h)(1-t^{-1})\mathsf B_\lambda\bigr].
\tag{12}
\]

## Cancellation of the apparent Cartan pole

Let the paired ordinary-Macdonald edge weight be

\[
w_{\lambda\mu}
=v_{\lambda\mu}^{2}
\frac{\langle P_\mu,P_\mu\rangle_{h,t}}
{\langle P_\lambda,P_\lambda\rangle_{h,t}}.
\]

Reindex the removal term in the diagonal commutator by its smaller partition. Before any coefficient norm is taken, this gives

\[
C(z)=\sum_{\lambda\nearrow\mu}
u^{|\lambda|}w_{\lambda\mu}
\frac{R_{N,\lambda}-uR_{N,\mu}}
{1-zc_{\lambda\mu}}.
\tag{13}
\]

For an allowed initial partition, (2) implies

\[
R_{N,\lambda}-uR_{N,\mu}
=(1-u)R_{N,\lambda}
\frac{1-\rho c_{\lambda\mu}}
{1-bc_{\lambda\mu}}.
\tag{14}
\]

This also holds at a transition creating row \(N+1\); transitions beginning outside the cutoff contribute zero on both sides. Therefore the putative pole of (13) at \(1-\rho c=0\) cancels edge by edge:

\[
\boxed{
C(\rho)
=(1-u)\sum_{\lambda\nearrow\mu}
u^{|\lambda|}w_{\lambda\mu}
\frac{R_{N,\lambda}}{1-bc_{\lambda\mu}}.
}
\tag{15}
\]

The cancellation uses the complete thermal pairing. It is not a bound on the separate summands \(R_{N,\lambda}\Pi_\lambda(\rho)\). Inserting (14) into (7) recovers \(A_0=\sum_{\lambda\nearrow\mu}u^{|\lambda|}w_{\lambda\mu}R_{N,\mu}\), which fixes the direction of the cutoff and the thermal factor.

## Quantitative scope

After \(h=tuw\), equation (6) reads \(\rho=t^Nu(w-1)/(1-u)\). At radii \((T,U,W)\), its joint coefficient norm is \(T^NU(1+W)/(1-U)\). Thus the formal resolvent expansion cannot be bounded by simply substituting this norm into a unit-radius Cartan series uniformly in the thermal regime. The modified second surface parameter is also \(t^{-1}\), so the strict-bidisk Cartan bound in the earlier first-mark note does not directly apply.

Equations (10) and (15) retain the exact cofactor and remove the artificial resolvent poles before majorization. They do not estimate the remaining Pieri weights, the full paired Hecke pushforward, or any higher source correlation. The uniform finite-rank baseline coefficient estimate in [the thermal target](corner-thermal-skew-cofactor-bound.md) remains open.
