# Dipole control of a nonperiodic microscopic interface

Date: 2026-10-23. A dipole estimate removes the rank logarithm from a localized Hessian defect. It gives an actual global inverse theorem for nonperiodic perturbations of the grouped period-four array: if the cyclic total variation of its microscopic displacement is at most \(10^{-5}\), the complete physical Jacobian has maximum-norm inverse below \(0.42\), uniformly for \(N\ge32\), \(4\mid N\). Its inverse also maps unnormalized particle \(\ell^1\) forcing to maximum displacement with norm below \(0.48(1+\log N)/N\).

For a finite number of block phase jumps, an edge decomposition reduces a larger interface defect to a finite Schur matrix with a rank-uniform tail \(O(V\log R/R)\). This is a concrete parametrix criterion, not a proof that the finite matrix is invertible for every jump. The theorem changes microscopic positions but retains the period-four color proportions. It does not transfer a periodic inverse to the varying-density triangular array. The deduction awaits separate independent review.

The inputs are [the complete periodic inverse](finite-beta-grouped-cell-bloch-29.md) and [the localized response](finite-beta-localized-interface-response-31.md). The [new arithmetic program](finite-beta-interface-dipole-parametrix-32.py) and [output](finite-beta-interface-dipole-parametrix-32.json) certify the constants used below. The unchanged Bloch determinant and source-coefficient bounds are not recertified.

## Global nonperiodic statement

Order the period-four positions by increasing real part. With

$$
a=\frac2\pi\arctan3,\qquad h=\frac{\log5}{\pi},
$$

their representatives in one cell are

$$
(q_0,q_1,q_2,q_3)
=(a-ih,\ 2-a+ih,\ 2+a+ih,\ 4-a-ih).
\tag{1}
$$

These are the previous four positions after a common translation and permutation. Their nearest real gaps are \(2-2a\) and \(2a\), both larger than \(2/5\). Put \(Q_{4n+b}=4n+q_b\), and extend \(Q_{j+N}=Q_j+N\). Retain the corresponding binary lift labels from the period-four construction.

Let \(\tau_j\) be any complex \(N\)-periodic microscopic displacement and define its cyclic total variation by

$$
V(\tau)=\sum_{j=0}^{N-1}|\tau_{j+1}-\tau_j|.
\tag{2}
$$

Replace \(Q_j\) by \(Q_j+\tau_j\), divide by \(N\), retain the same integer lifts, and subtract the resulting mean. This gives exact trace zero. Let \(\widetilde{\mathsf J}_N\) be the complete physical force Jacobian at that configuration, with the original \(\delta_N=\beta/N^2\), restricted to trace zero. Then

$$
\boxed{
\begin{gathered}
V(\tau)\le10^{-5},\quad N\ge32,\quad4\mid N
\quad\Longrightarrow\\
\|\widetilde{\mathsf J}_N^{-1}\|_{\infty\to\infty}<0.42,
\qquad
\|\widetilde{\mathsf J}_N^{-1}f\|_\infty
<\frac{0.48(1+\log N)}N\|f\|_1,
\quad\sum_j f_j=0.
\end{gathered}
}
\tag{3}
$$

No periodicity, smoothness, or small support is required of \(\tau\) beyond its cyclic total variation. In particular, arbitrary finite collections of small block phase jumps are included. The mean of \(\tau\) is immaterial because every pair force is translation invariant.

The path from the original array to the perturbed array obeys

$$
|Q_i-Q_j+t(\tau_i-\tau_j)-mN|
\ge\frac3{10}|i-j-mN|,
\qquad0\le t\le1,
\tag{4}
$$

for every nonzero displayed integer index separation. Indeed, the real part of the original separation has magnitude at least \((2/5)|i-j-mN|\), whereas \(|\tau_i-\tau_j|\le V(\tau)\). The same argument gives the sharper vector-divisor guard

$$
\min_{i\ne j,\,m\in\mathbb Z}
|\widetilde r_i-\widetilde r_j-m|>\frac{0.39}{N}.
\tag{5}
$$

Thus (3) controls an actual nonperiodic global Jacobian in a domain with microscopic pair separation. It is not just a bound for a formally pasted collection of independent cell matrices.

## Dipole Green estimate

Write \(\mathsf A_N=\mathsf J_N^{-1}\) for the complete physical inverse at the unperturbed periodic array, extended by zero on the common constant. For two ordered particle indices, let

$$
d(i,j)=\min(|i-j|,N-|i-j|).
$$

The new estimate is

$$
\boxed{
\|\mathsf A_N(e_i-e_j)\|_\infty
\le\frac{12[1+\log(1+d(i,j))]}N.
}
\tag{6}
$$

The logarithm involves the dipole separation. In particular it is bounded independently of rank for neighboring particles, including particles of different colors.

Here are the estimates establishing (6). In the notation of the Bloch theorem, set

$$
H(\theta)=sJ(\theta)^{-1},\qquad s=\theta(1-\theta),
\qquad0\le\theta\le1.
\tag{7}
$$

The analytic continuation through each acoustic endpoint has

$$
H_{ab}(0)=H_{ab}(1)=-\frac1{4\pi^2}.
\tag{8}
$$

This follows from the universal acoustic slope \(-\pi^2\theta\) and the translation projection \(\mathbf1\mathbf1^T/4\), at either endpoint. The explicit adjugate formula is

$$
H_{ab}(\theta)
=\frac{e^{2\pi i\theta(q_a-q_b)/4}\operatorname{adj}M(\theta)_{ab}}
{\pi^2R(s)}.
\tag{9}
$$

Using the original, unpermuted logarithmic representatives in (9), Arb arithmetic on 512 closed intervals covering \([0,1]\) proves

$$
\max_{a,b,\theta}|H'_{ab}(\theta)|<\frac25.
\tag{10}
$$

Both endpoints are included; (9) has already canceled its acoustic pole. For any two columns, their difference vanishes at both endpoints by (8). Therefore

$$
\|J(\theta)^{-1}(e_b-e_c)\|_\infty
\le\frac85.
\tag{11}
$$

The Gaussian-shift Neumann factor is at most

$$
\beta_*:=\frac1{1-4\pi(0.19)/7}<1.52.
$$

Together with the zero-frequency optical block, Fourier inversion bounds a same-cell optical dipole for the cotangent-plus-Gaussian inverse by

$$
\frac{C_{\rm opt}}N,
\qquad
C_{\rm opt}
=\frac85\beta_*+
\frac{2(0.662)}{1-2\pi(0.662)/32}
<3.97.
\tag{12}
$$

For the same color in cells separated by cyclic cell distance \(\ell\ge1\), the Fourier multiplier contributes
\(|1-e^{2\pi i\ell j/K}|\). The existing entry bound \(b_*<0.1\) gives

$$
\begin{aligned}
\frac{b_*}{KN}\sum_{j=1}^{K-1}
\frac{|1-e^{2\pi i\ell j/K}|}{(j/K)(1-j/K)}
&\le\frac{4b_*}{N}
\sum_{j=1}^{\lfloor K/2\rfloor}
\min\!\left(\frac2j,\frac{2\pi\ell}{K}\right)\\
&\le\frac{0.8[1+\log(2\ell)]}{N}.
\end{aligned}
\tag{13}
$$

The last sum is bounded by integrating its nonincreasing summand from zero; this also covers the possible middle frequency. The zero-frequency block cancels for this same-color dipole.

Any particle dipole is the sum of a same-cell color dipole and a same-color cell dipole, with \(\ell\le d(i,j)+1\). The complete modular source multiplies these bare inverse bounds by less than two, using the already established \(\|\mathsf J_{N,\mathrm{bare}}^{-1}\mathsf E_N\|_\infty<1/2\). The resulting constant is bounded by

$$
2C_{\rm opt}+1.6(1+\log2)<12,
$$

proving (6). The complete source is present in this dipole estimate; translation symmetry of that source is not presumed.

## Conserved edge defect

Let \(\delta\mathsf J_{N,\cot}\) be the change of the cotangent Jacobian. Its off-diagonal edge weight is

$$
\begin{aligned}
\delta w_{ij}=2N\sum_{m\in\mathbb Z}\biggl[
&\frac1{(Q_i-Q_j+\tau_i-\tau_j+mN)^2}\\
&-\frac1{(Q_i-Q_j+mN)^2}\biggr].
\end{aligned}
\tag{14}
$$

The physical factor \(N\) is retained. Its diagonal is the negative row sum, so

$$
\delta\mathsf J_{N,\cot}
=-\sum_{i<j}\delta w_{ij}(e_i-e_j)(e_i-e_j)^T.
\tag{15}
$$

From (4), differentiating the inverse square along the perturbation gives

$$
|\delta w_{ij}|
\le\frac{4N|\tau_i-\tau_j|}{(3/10)^3}
\sum_m\frac1{|i-j+mN|^3}.
\tag{16}
$$

Use (6) on the left dipole in (15), and \(|u_i-u_j|\le2\|u\|_\infty\) on the right. The exact cyclic variation inequality

$$
\sum_{i=0}^{N-1}|\tau_{i+d}-\tau_i|\le |d|V(\tau)
\tag{17}
$$

then yields

$$
\begin{aligned}
\|\mathsf A_N\delta\mathsf J_{N,\cot}\|_{\infty\to\infty}
&\le\frac{8(12)}{(3/10)^3}
V(\tau)\sum_{d\ge1}\frac{1+\log(1+d)}{d^2}\\
&\le\frac{8(12)}{(3/10)^3}(2+3\log2)V(\tau).
\end{aligned}
\tag{18}
$$

The final scalar sum is bounded by its first summand plus its integral from one to infinity. This estimate is independent of \(N\). It is the cancellation between the two ends of each edge that removes the spurious rank logarithm from a direct maximum-entry estimate.

For the complete source, the whole perturbation path lies in

$$
|s|\le17/8,\qquad |\operatorname{Im}s|\le1/16.
$$

The original Fourier coefficient bounds, with \(\rho=e^{\pi/8}/400\), give

$$
\begin{aligned}
\sup|S_{\delta_N}''|
\le{}&24\pi^2(1.02)\frac{\rho}{(1-\rho)^2}\\
&+16\pi^3\left[\frac{17}{8}(1.02)+3.3\right]
\frac{\rho(1+\rho)}{(1-\rho)^3}
<20.
\end{aligned}
\tag{19}
$$

Thus its normalized Laplacian change satisfies

$$
\|\delta\mathsf E_N\|_{\infty\to\infty}
\le\frac{40V(\tau)}N.
\tag{20}
$$

The Gaussian Jacobian is unchanged. Equations (18)–(20), with \(\|\mathsf A_N\|_\infty<0.353237\), prove

$$
\boxed{
\|\mathsf A_N(\widetilde{\mathsf J}_N-\mathsf J_N)\|_{\infty\to\infty}
<15000V(\tau).
}
\tag{21}
$$

For \(V(\tau)\le10^{-5}\), the right side is at most \(0.15\). The Neumann resolvent and the previously established \(0.4(1+\log N)/N\) localized inverse immediately give (3).

## Finite interface Schur criterion

For blockwise constant \(\tau\), suppose there are \(m\) jumps, and truncate the edge-image sum (14) to unfolded index distances at most \(R\), where \(2\le R<N/2\). Every retained nonzero edge has both endpoints within distance \(R\) of one of those jumps. Thus the truncated Laplacian has the form

$$
\delta\mathsf J_R=U D_R P,
\tag{22}
$$

where \(P\) restricts to a set \(\Lambda_R\) of at most \(2mR\) particles, \(U=P^T\), and \(D_R\) is its finite symmetric zero-row-sum matrix. The same edge argument gives the rank-uniform tail

$$
\boxed{
\|\mathsf A_N(\delta\mathsf J_{N,\cot}-\delta\mathsf J_R)\|_\infty
\le\frac{8(12)}{(3/10)^3}
V(\tau)\frac{2+\log R}{R-1}.
}
\tag{23}
$$

Here (4) and the source strip are the required geometric hypotheses; the proof of (23) does not require the smallness condition used in (3). For example, the same geometry holds for \(V(\tau)\le1/10\) at sufficiently large rank.

Define the finite Schur matrix

$$
\mathsf S_R=I_{\Lambda_R}+D_RP\mathsf A_NU.
\tag{24}
$$

If it is invertible, the exact finite-defect resolvent is

$$
\mathsf B_R
=\mathsf A_N-\mathsf A_NU\mathsf S_R^{-1}D_RP\mathsf A_N.
\tag{25}
$$

Equivalently,

$$
\mathsf M_R=(I+\mathsf A_N\delta\mathsf J_R)^{-1}
=I-\mathsf A_NU\mathsf S_R^{-1}D_RP.
\tag{26}
$$

The zero-row and zero-column sums ensure that these formulas restrict correctly to the trace-zero section. Add the source-change estimate (20) to the tail in (23). If its product with \(\|\mathsf M_R\|_\infty\) is less than one, the remaining Neumann step proves invertibility of the actual complete nonperiodic Jacobian.

This criterion isolates a finite interface calculation and a summable explicit tail. To use it uniformly in rank for a larger jump, the finite matrix in (24), including its inverse bound, must itself be controlled uniformly in rank. No such conclusion follows merely from invertibility of each bulk Bloch symbol.

## Different-density interface

A separate exploratory calculation pastes a half-density period-four block to a three-fifths-density period-five block, each containing \(N/2\) particles. The second block has microscopic imaginary translation \(0.13i\). The floating-point cotangent-plus-Gaussian inverse gives

| \(N\) | Maximum absolute row sum of the trace-zero inverse |
| --- | --- |
| 40 | 0.04434 |
| 80 | 0.03697 |
| 160 | 0.03431 |
| 320 | 0.03326 |

This probe is evidence that this particular interface is worth a finite-defect calculation; it is not an interval certificate or an all-rank theorem. The two bulks have different optical structure, even though their acoustic residues agree. Relative to one period-four array, their microscopic displacement has total variation proportional to the block length, so neither (3) nor the phase-only finite support in (22) applies. A two-bulk parametrix must first match their optical resolvents, then certify its interface Schur matrix. The universal acoustic part and the parent triangular acoustic calculation can supply the common long-wave component, but they do not by themselves supply that optical matching.

The current advance is therefore a uniform actual nonperiodic inverse, a dipole bound that respects the conserved Laplacian structure, and an explicit finite-interface reduction. Variable color density, nonlinear correction to the triangular configuration, and physical-cycle incidence remain unresolved.
