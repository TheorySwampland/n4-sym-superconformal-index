# Exact final Schur scalar for the escaping Bloch pencil

Date: 2026-10-25. Batch 45, baseline `fd973bf`. Once the optical coefficient block is a nonsingular M-matrix, the full escaping-cell Bloch determinant reduces exactly to one real scalar. Its positive prefactor and acoustic factor are explicit. The scalar is strictly negative at zero frequency, with a nonperturbative lower bound on its magnitude from the positive stationary series. A specified cross-feedback inequality would extend that sign to the complete frequency interval at the proposed scale; that inequality remains unproved.

The [entry](../ENTRY.md) was reread in full. The inputs are the [positive coefficient chart](finite-beta-escape-positive-coefficient-schur-44.md), [general escape normal form](finite-beta-general-escape-bloch-normal-form-44.md), [triangular frequency comparison](finite-beta-bloch-triangular-frequency-comparison-45.md), and [positive escape annulus](finite-beta-positive-escape-annulus-45.md). The [positive-cell existence theorem](finite-beta-positive-cell-degree-continuation-45.md) supplies a separated real solution at each coprime \(0<\delta<1/k\), but does not supply stationary nondegeneracy or the positive-series branch assumption used below. This is a new analytic derivation with no computation, previous-certificate rerun, or independent review.

## Assumption and exact retained row

Let \(1\le n\le k\), \(l=n+k\), and suppose a regular real stationary cell connected to escape has

\[
A(z)=z^n-\sum_{p=1}^n\alpha_pz^{n-p},\qquad
B(z)=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1,
\qquad \alpha_p,\beta_q\ge0,\quad \alpha_n=\eta>0.
\tag{1}
\]

Take

\[
\lambda=1+\delta,\qquad 0<\delta<\frac1{2k},
\qquad 0\le\theta\le\frac12,
\qquad s=\theta(1-\theta).
\tag{2}
\]

Let \(H_\theta\) be the complete \(l\)-dimensional coefficient pencil and
\(S=\operatorname{diag}(-I_n,I_k)\). Set \(\mathcal D_\theta=-H_\theta S\). Retain the two constant-coefficient columns \(A_0,B_0\), paired with rows of degrees zero and \(n\); denote the remaining principal block by \(\mathcal M_\theta\).

The explicit optical hypothesis used below is

\[
\boxed{
\rho(R^A_\theta V_\theta R^B_\theta W_\theta)<1,
}
\tag{3}
\]

with the four operators defined in the [triangular comparison theorem](finite-beta-bloch-triangular-frequency-comparison-45.md). This is equivalent to \(\mathcal M_\theta\) being a nonsingular M-matrix. In particular,
\(\mathcal M_\theta^{-1}\ge0\) entrywise and \(\det\mathcal M_\theta>0\). Condition (3) is an assumption here, not a consequence of the diagonal positivity or annulus estimate.

There are no optical entries in row zero: a coefficient of degree zero can only use the two constant variation coefficients. Define

\[
a_\theta=n-\theta-k\delta>0,
\qquad b_\theta=k+2n+n\delta-\theta>0.
\tag{4}
\]

The retained first row is exactly

\[
\boxed{(\mathcal D_\theta)_{0,\{A_0,B_0\}}
=\theta(a_\theta,-\eta b_\theta),
\qquad (\mathcal D_\theta)_{0,O}=0.}
\tag{5}
\]

## Positive feedback and scalar reduction

Write the lower retained row before elimination as
\((c_\theta^{\rm bare},d_\theta^{\rm bare},-r_\theta)\), and the two optical columns as \(-p_\theta,-q_\theta^{\rm col}\). All three vectors are nonnegative, and

\[
c_\theta^{\rm bare}\le0,
\qquad
d_\theta^{\rm bare}=(k-\theta)(\theta-n\delta).
\tag{6}
\]

Define the two nonnegative feedback terms

\[
\Gamma_\theta=-c_\theta^{\rm bare}
+r_\theta\mathcal M_\theta^{-1}p_\theta,
\qquad
\Omega_\theta=r_\theta\mathcal M_\theta^{-1}q_\theta^{\rm col}.
\tag{7}
\]

The exact final Schur block is

\[
\mathcal S_\theta=
\begin{pmatrix}
\theta a_\theta&-\theta\eta b_\theta\\
-\Gamma_\theta&(k-\theta)(\theta-n\delta)-\Omega_\theta
\end{pmatrix}.
\tag{8}
\]

Consequently the remaining scalar is

\[
\boxed{
\mathfrak q_\theta
=(k-\theta)(\theta-n\delta)-\Omega_\theta
-\eta\frac{b_\theta}{a_\theta}\Gamma_\theta,
\qquad
\det\mathcal D_\theta
=\theta a_\theta\det\mathcal M_\theta\,\mathfrak q_\theta.
}
\tag{9}
\]

This keeps all optical returns in \(\Gamma_\theta,\Omega_\theta\). It is not a truncation to two physical particle modes. In particular, \(\mathfrak q_\theta<0\) automatically when \(0<\theta\le n\delta\) and the feedback is nonzero, but that narrow interval is insufficient for the growing-catalog application.

For \(\theta>0\), a zero of (9) is equivalent to a nonnegative kernel vector with positive retained entries. Normalize its \(B_0\) entry to one. The other entries must then be

\[
x_{A_0}=\eta\frac{b_\theta}{a_\theta},
\qquad
x_O=\mathcal M_\theta^{-1}
\left(p_\theta\eta\frac{b_\theta}{a_\theta}
+q_\theta^{\rm col}\right)\ge0.
\tag{10}
\]

All rows except the retained lower row vanish, and that row equals \(\mathfrak q_\theta\). This gives a concrete positive boundary-response interpretation of the scalar.

## Physical determinant and gauge

Use the fixed ascending coefficient conventions of the full pencil. The multiplication map \(K(a,b)=aB+Ab\) has

\[
\kappa_K:=(-1)^n\det K
=\prod_{i,j}(1-a_i/b_j)>0.
\tag{11}
\]

The [annulus theorem](finite-beta-positive-escape-annulus-45.md) proves
\(e^{-nk\delta/2}\le\kappa_K\le1\) on this branch. Since
\(\det\mathcal B_\theta=(-1)^lsP(s,\lambda)\) and
\(\det\mathcal D_\theta=(-1)^{l+n}\det H_\theta\), equations (9)–(11) give

\[
\boxed{
P(s,\lambda)
=\frac{a_\theta\det\mathcal M_\theta}
{\kappa_K(1-\theta)}\,\mathfrak q_\theta,
\qquad 0<\theta\le\tfrac12.
}
\tag{12}
\]

The prefactor is strictly positive. Thus (9) identifies the sign and zeros of the physical nonacoustic determinant, while the full determinant retains its factor \(s\). The protected determinant of \(K\) is not a bound on its condition number.

For an inverse estimate, retain the coefficient-to-root matrix \(R\) and logarithmic Bloch gauge \(E_\theta\) from the [full conjugacy](finite-beta-quasipolynomial-bloch-pencil-38.md). In particular \(H_\theta^{-1}=-S\mathcal D_\theta^{-1}\); neither \(R\) nor \(E_\theta\) is assumed unitary. On a fixed compact regular cell path, a lower bound for \(|\mathfrak q_\theta|\), together with bounded optical inverse and gauges, gives the usual \(C/s\) physical inverse estimate. The determinant identity alone does not provide constants uniform in a growing catalog.

## Nonperturbative endpoint sign

At zero frequency, eliminate the optical coefficients with \(B_0=-1\), and denote by \(R(\eta,\delta)\) the remaining stationary residual. Its normalization is

\[
R(0,\delta)=-nk\delta.
\tag{13}
\]

Differentiating this elimination gives \(c_0=-R_\eta\), hence \(\Gamma_0=R_\eta\). The exact coefficient translation kernel has retained entries \((n\eta,-k)\) after the column sign change. Its lower Schur equation therefore implies

\[
d_0=-\frac{n\eta}{k}\Gamma_0.
\]

Using \(n a_0+k b_0=l^2\), one obtains

\[
\boxed{
\mathfrak q_0
=-\frac{\eta l^2R_\eta}{k(n-k\delta)}.
}
\tag{14}
\]

Suppose additionally that the eliminated solution is represented by its convergent nonnegative coefficient series in \(\eta\), at the fixed \(\delta\). Write \(g=\gcd(n,k)\), \(d=k/g\). The residual positive part
\(\overline R=R+nk\delta\) has nonnegative coefficients, and the residual common-rotation symmetry permits only powers \(\eta^{jd}\), \(j\ge1\). Hence

\[
\eta R_\eta\ge d\overline R=d nk\delta
\quad\text{at a stationary solution}.
\]

Thus

\[
\boxed{
\mathfrak q_0
\le-\frac{d n l^2\delta}{n-k\delta}<0.
}
\tag{15}
\]

This is an exact positive-series inequality at the actual coupling, not an endpoint Taylor approximation. For the coprime odd catalog, \(d=k\); at \(\delta=t/l^2\), its leading scale is \(-kt\). Convergence of the positive elimination series and optical invertibility remain explicit hypotheses.

## Positive translation residual

There is a useful exact way to combine the two feedback terms. Write \(C(z)=A(z)B(z)=\sum C_jz^j\), and let
\(\mathcal A=\sum_{p=1}^n\alpha_p\beta_{k-p}\), with \(\beta_0=1\). Then

\[
C_0=\eta,\qquad C_n=-(1+\mathcal A),\qquad C_l=1,
\qquad C_j\ge0\quad(j\ne n).
\tag{15a}
\]

For a direct proof, the stationary monomial weight is
\(K_{ij}=(i+j)(i+j-l)+\lambda(ki-nj)\). For \(0<d<n\), compare it at fixed degree \(d\) with
\(K_{d,0}=-d(n-d-k\delta)<0\). With \(\tau_{ij}=-A_iB_j\ge0\) when \(j\ge1\) and \(i<n\), the stationary coefficient equation gives

\[
C_d=\frac{\lambda l\sum_{i+j=d,\ j\ge1}j\tau_{ij}}
{d(n-d-k\delta)}\ge0.
\tag{15b}
\]

For \(n<d<l\), compare with
\(K_{n,d-n}=-(d-n)(l-d+n\delta)<0\), obtaining

\[
C_d=\frac{\lambda l\sum_{i+j=d,\ i<n}(n-i)\tau_{ij}}
{(d-n)(l-d+n\delta)}\ge0.
\tag{15c}
\]

The exceptional coefficient in (15a) follows directly from the product.

Let \(D=z\partial_z\), and set
\(v=S^{-1}(nA-DA,\ kB-DB)\). Its retained entries are \((n\eta,-k)\), while its optical entries are nonnegative. The stationary equation and the exact quasipolynomial pencil imply

\[
\mathcal D_\theta v=\theta(l-D)(l-D-\theta)C.
\tag{15d}
\]

Indeed \(H_0(nA-DA,kB-DB)=0\), and the two frequency terms combine to
\(-\theta(l-D)(l-D-\theta)C\) before the sign change. Thus the optical residual
\(z_\theta=(\mathcal D_\theta v)_O\) is nonnegative by (15a).

Eliminating that residual, instead of setting it to zero, gives the exact alternative to (9):

\[
\boxed{
\mathfrak q_\theta
=\theta(k-\theta)(1+\mathcal A)
-\frac{\eta l(l-\theta)}{k a_\theta}\Gamma_\theta
-\frac1k r_\theta\mathcal M_\theta^{-1}z_\theta.
}
\tag{15e}
\]

The last term is nonnegative before its displayed minus sign. To check the normalization, the retained lower equation is
\(-n\eta\Gamma_\theta-kd_\theta-r_\theta\mathcal M_\theta^{-1}z_\theta
=-\theta k(k-\theta)(1+\mathcal A)\); then use
\(n a_\theta+k b_\theta=l(l-\theta)\).
This identity avoids estimating \(\Omega_\theta\) separately, but it still requires a quantitative lower bound on the retained positive response to imply whole-frequency exclusion.

## Exact target for whole-frequency exclusion

Normalize the scalar by its boundary frequency factor:

\[
\mathfrak F_\theta=\frac{1-\theta}{k-\theta}\mathfrak q_\theta.
\]

Equation (9) becomes

\[
\boxed{
\mathfrak F_\theta
=s-n\delta(1-\theta)
-\frac{1-\theta}{k-\theta}
\left(\Omega_\theta+
\eta\frac{b_\theta}{a_\theta}\Gamma_\theta\right).
}
\tag{16}
\]

Its limit at the degenerate escape boundary is exactly \(s\). A specific sufficient estimate for the coprime family is

\[
\boxed{
\Omega_\theta+
\eta\frac{b_\theta}{a_\theta}\Gamma_\theta
\ \ge\ (k-\theta)\delta
\left(\frac{l^2}{1-\theta}-n\right),
\qquad0\le\theta\le\tfrac12.
}
\tag{17}
\]

If (3) and (17) hold on an existing regular positive branch, then

\[
\mathfrak F_\theta\le s-l^2\delta.
\tag{18}
\]

At \(\delta=t/l^2\) with \(t>1/4\), this is strictly negative throughout the physical half interval. Frequency reflection supplies the other half. More generally, any nonzero-frequency zero in this domain would obey \(l^2\delta\le s\). The exact endpoint estimate (15) verifies the required endpoint direction, but does not establish (17) at positive frequency.

The positive return criterion (3) and the final feedback estimate (17) are distinct remaining tasks. The [optical log-convexity theorem](finite-beta-optical-frequency-log-convexity-45.md) reduces (3) over the whole half interval to its two endpoint M-matrix conditions, and the [cross-feedback envelope](finite-beta-bloch-cross-feedback-envelope-45.md) gives a compatible quantitative target. Neither result proves the final scalar inequality (17). Even a real-axis proof of both remaining conditions would still require continuation and a quantitative complex zero gap along the actual physical coupling path. No such complex-path conclusion or uniform growing-catalog theorem is claimed here.
