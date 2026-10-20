# Fixed-radius fiber source obstruction

Date: 2026-10-20. The canonical attached fiber cannot, for arbitrary symmetric gauge-invariant holomorphic sources, be replaced by a bounded current supported in a fixed physical ratio tube once its positive scalar row extends beyond that tube. This obstruction applies to the complete signed \(P_D\) current, with all \(N\) physical slots retained. It is stronger than the failure of one nested-circle choice.

It does not rule out a reorganization of the actual physical source \(F_N=e^{R_N}B_N\), cancellation after the complete relative root pairing, or cancellation across deficits. Those are additional mechanisms. A stopped deformation inside the source tube does not itself supply such a mechanism.

The exact attached-fiber and source-domain assumptions are in [outward attached current](double-scalar-outward-current.md) and [pure annular attached current](double-scalar-annular-current.md). The fixed-radius proposal and its physical barrier rule are in [fixed exterior scalar radius](double-scalar-fixed-exterior-radius.md).

## Complete fiber

Fix \(N=r+D\), \(r\ge1\), generic exterior scalars \(|t|,|u|>1\), and generic roots \(V=(v_1,\ldots,v_r)\) on the unit circle. The full fixed-deficit density, including every physical slot, is

$$
\mathcal G_{N,r}[F](V)
=
\sum_{\substack{\lambda_1,\ldots,\lambda_r\ne\varnothing\\
\sum_j|\lambda_j|=N}}
w_{\boldsymbol\lambda}(V;t,u)\,
F(Z_{\boldsymbol\lambda}),
\tag{1}
$$

where \(Z_{\boldsymbol\lambda}\) is the complete \(N\)-slot Young alphabet and

$$
w_{\boldsymbol\lambda}
=\left(\prod_j A_{\lambda_j}\right)
\mathcal K_{\boldsymbol\lambda}.
\tag{2}
$$

All root–root, root–auxiliary, and auxiliary–auxiliary factors are retained in this formula. The normalization relation is

$$
\mathcal G_{N,r}[F]
=c^N\mathscr Q_r(V)\,a_D^{(r)}[F],
\qquad
\int_{P_D}\Omega_D=D!\,a_D^{(r)}[F].
\tag{3}
$$

The factors outside \(a_D^{(r)}\) are finite and nonzero at the generic point used below.

Take the list with one row of length \(D+1\) at \(v_1\) and singleton diagrams at all other roots. Its full alphabet is

$$
Z_*=(v_1,\ldots,v_r,tv_1,\ldots,t^Dv_1).
\tag{4}
$$

Its coefficient \(w_*\) is nonzero generically. For example, its row activity is exactly

$$
A_{(D+1)}(t,u)
=(-1)^D t^{-D(D+1)/2}
\frac{\prod_{j=1}^{D+1}(1-ut^j)}
{(1-t^{D+1})\prod_{j=0}^{D}(1-ut^{-j})}.
\tag{5}
$$

The singleton activities and the remaining canceled cross-cluster factors are also nonzero off a finite collection of proper divisors. Thus the far row is present in the complete signed fiber, rather than only in an unassembled residue history.

## Gauge-invariant probe

Let the norm domain be the ratio tube

$$
\mathcal T_W=
\left\{Z\in(\mathbb C^*)^N:
\max_i\log|z_i|-\min_i\log|z_i|\le W\right\},
\qquad W>0.
\tag{6}
$$

For common-scale-invariant functions, its supremum is taken on the compact section \(\prod_i|z_i|=1\). Taking every angular configuration makes this norm domain larger than a physical phase tube. Therefore a source bounded on (6) is also bounded on any physical subdomain of it.

Assume

$$
D\delta_t>W,\qquad \delta_t=\log|t|.
\tag{7}
$$

There is a symmetric common-scale-invariant Laurent polynomial \(P\) such that

$$
P(Z_*)=1,\qquad
P(Z_{\boldsymbol\lambda})=0
\quad\text{for every other alphabet in (1)}.
\tag{8}
$$

Here parameters are generic enough that these alphabets have distinct orbits under permutations and common scaling. To see this distinction, every positive Young alphabet has minimum modulus one, with precisely \(V\) at that minimum. A common scaling relating two alphabets must therefore be a unit rotation preserving \(V\). Generic \(V\) has no nontrivial such rotation. Generic scalar contents then distinguish the different Young lists.

For a direct construction of \(P\), use the gauge coordinates \(z_i/z_N\), \(i<N\). The finitely many coordinate points obtained from all permutations of all alphabets are disjoint between these orbits. Multivariate polynomial interpolation gives a function equal to one on the selected orbit and zero on the others. Averaging it over the \(N!\) permutations produces (8), while keeping common-scale invariance. In particular, \(P\) is holomorphic on every finite product annulus.

Write \(p_m(Z)=\sum_i z_i^m\), set \(A=\|P\|_{\mathcal T_W}>0\), and define, for positive integers \(m\),

$$
H_m(Z)=\frac{e^{-mW}}{N^2}p_m(Z)p_{-m}(Z),
\qquad
F_m(Z)=\frac{P(Z)H_m(Z)}{A}.
\tag{9}
$$

These are symmetric gauge-invariant Laurent polynomials in the full \(N\) slots. Since every ratio in (6) has modulus at most \(e^W\),

$$
\|H_m\|_{\mathcal T_W}\le1,\qquad
\|F_m\|_{\mathcal T_W}\le1.
\tag{10}
$$

There are arbitrarily large integers \(m\) for which all phases of the finitely many entries \(z\in Z_*\) satisfy \(\operatorname{Re}((z/|z|)^m)\ge1/2\). This is the elementary simultaneous recurrence of a rotation on a finite-dimensional torus. Along this subsequence,

$$
|p_m(Z_*)|\ge\tfrac12 e^{mD\delta_t},
\qquad
|p_{-m}(Z_*)|\ge\tfrac r2.
\tag{11}
$$

Consequently,

$$
|F_m(Z_*)|
\ge
\frac{r}{4AN^2}\,
e^{m(D\delta_t-W)}
\longrightarrow\infty.
\tag{12}
$$

Equations (1) and (8) now give the exact result

$$
\boxed{
\mathcal G_{N,r}[F_m](V)=w_*F_m(Z_*),
\qquad
\sup_{\|F\|_{\mathcal T_W}\le1}
|\mathcal G_{N,r}[F](V)|=\infty.
}
\tag{13}
$$

The supremum in (13) can already be restricted to symmetric gauge-invariant Laurent polynomials. Thus every test source is holomorphic on the entire wide annulus needed to define \(P_D\). No failure of source existence or comparison of divergent individual shape terms enters this proof. By (3), the same unboundedness holds for the complete attached current and its exact \(P_D\) representation.

## Consequence for radial compression

Suppose a source-preserving, fiberwise reassembly represented this \(P_D\) current by contours, residue tubes, barrier faces, and their complete corners all inside a fixed tube, and established a source norm bound

$$
|\mathcal G_{N,r}[F](V)|
\le
\exp\!\left(C_{\beta,\delta}D^2+
C_{\beta,\delta}D\log N\right)
\|F\|_{\mathcal T_W}.
\tag{14}
$$

For fixed \(N,D,t,u,V\), its constant is finite. Equation (13) contradicts (14) whenever (7) holds. The contradiction is independent of how many radial levels are used. In particular, collapsing levels while retaining only bounded source-local correction terms cannot remove the far row.

A barrier stop of a homotopy whose entire initial current already lies inside the physical tube remains valid. The missing premise here is the inclusion of the initial canonical \(P_D\) current: its standard radii have width at least \(D\delta_{\max}\). Starting instead from the wide current and stopping at a physical barrier leaves an exterior remainder. That remainder must still encode (12), or be canceled by a separately established identity. Calling it a barrier term does not make it a bounded operation on the local source norm.

## Physical scope

For a physical tube of ratio width \(W=O(\beta)\), the obstruction appears at the fixed threshold \(D>W/\delta_t\), even though \(D/N\) can be arbitrarily small. It therefore obstructs a source-universal fiberwise justification of fixed exterior \(\delta>0\) for all \(D\le\kappa N\).

The family (9) is a diagnostic for the proposed operator estimate; it is not a replacement for the actual physical \(F_N=e^{R_N}B_N\). The physical source may have additional identities or controlled meromorphic continuation outside its proved tube. Equation (13) supplies no lower bound for its one actual value.

Likewise, this argument freezes the roots. It does not prove that the far-row contribution survives the original compact relative root pairing, its endpoint and mean completion, or a sum over deficits. A successful bounded-tube construction after those operations must prove the cancellation or new representation at that level. The closed-root reassembly and its inherited joint pole prescription cannot be replaced by the frozen-fiber statement alone.

The concrete conclusion is therefore limited but decisive: the canonical \(P_D\) fiber cannot be compressed with the requested bound using only its existing source-holomorphy norm. The fixed-radius route remains open only with additional physical-source or full-current input.
