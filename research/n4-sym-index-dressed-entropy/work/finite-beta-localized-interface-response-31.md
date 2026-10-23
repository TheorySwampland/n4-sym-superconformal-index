# Localized forcing at a repeated grouped cell

Date: 2026-10-23. The complete physical Jacobian at the repeated period-four pattern has a stronger response estimate for localized forcing than its rank-uniform maximum-norm inverse bound. Its inverse maps the unnormalized particle \(\ell^1\) norm to maximum displacement with norm at most \(0.4(1+\log N)/N\). A difference between neighboring copies of the same cell coordinate removes the acoustic logarithm and has norm at most \(3/N\).

These are linear statements at one periodic pattern, with the Gaussian term, every modular source mode, and the original regulator retained. They do not transfer the inverse to a sequence of different rational cells, solve the interface force, or close a nonlinear triangular construction. The new deduction awaits separate independent review.

## Operator and retained certificate

Use the grouped cell and lifted pattern in [the Bloch theorem](finite-beta-grouped-cell-bloch-29.md). Write \(N=4K\), \(K\ge8\), with color label \(a\in\{1,2,3,4\}\) and cell label \(n\in\mathbb Z/K\mathbb Z\). Let \(\mathsf J_N\) be its complete physical force Jacobian restricted to the trace-zero section. Let \(\mathsf A_N\) be the inverse of the cotangent plus Gaussian Jacobian, extended by zero on the common constant, and let \(\mathsf E_N\) be the complete modular source Jacobian. The established bounds are

$$
\|\mathsf A_N\|_{\infty\to\infty}<q:=0.178161,
\qquad
\|\mathsf E_N\|_{\infty\to\infty}<e:=2.781958,
\qquad qe<\frac12.
\tag{1}
$$

Both matrices preserve trace zero. All norms below are particle norms, and \(\|f\|_1=\sum_{a,n}|f_{a,n}|\) is not divided by \(N\). Define the cyclic cell difference by

$$
(\Delta u)_{a,n}=u_{a,n+1}-u_{a,n}.
\tag{2}
$$

This compares the same color in neighboring cells; it does not compare every pair of neighboring particles inside a cell.

The nonzero Bloch frequencies are \(\theta=j/K\), \(1\le j<K\), and \(s=\theta(1-\theta)\). The earlier certificate gives the componentwise bound

$$
s\left|\left(J(\theta)+\frac{2\pi i}{N}I\right)^{-1}_{ab}\right|
\le\mathsf B_{*,ab},
\qquad
\mathsf B_*=(I-\alpha\mathsf B)^{-1}\mathsf B,
\quad\alpha=\frac{4\pi}{7},
\tag{3}
$$

where

$$
\mathsf B=\frac1{1000}
\begin{pmatrix}
72&29&60&29\\
29&72&29&60\\
60&29&72&29\\
29&60&29&72
\end{pmatrix}.
\tag{4}
$$

The matrix \(\mathsf B_*\) is entrywise positive, symmetric, and circulant. The eigenvalues of \(\mathsf B\) are \(19/100,3/250,37/500,3/250\). Applying \(b\mapsto b/(1-\alpha b)\) shows that all eigenvalues of \(\mathsf B_*\) are positive, so its largest entry is a diagonal entry. Its row sum and largest entry obey

$$
c_*:=\sum_b\mathsf B_{*,ab}<0.289,
\qquad
b_*:=\max_{a,b}\mathsf B_{*,ab}<0.1.
\tag{5}
$$

At zero frequency the optical inverse, including its physical factor \(N^{-1}\), has maximum-row-sum norm at most

$$
\frac{c_0}{N-2\pi c_0},\qquad c_0=0.662.
\tag{6}
$$

The [short arithmetic certificate](finite-beta-localized-interface-response-31.py) and [output](finite-beta-localized-interface-response-31.json) verify the new scalar constants. The prior Bloch interval certificate is used without repeating its unchanged calculation.

## Localized displacement

The inverse Fourier kernel of \(\mathsf A_N\) has entries

$$
(\mathsf A_N)_{(a,n),(b,m)}
=\frac1{KN}\sum_{j=1}^{K-1}
e^{2\pi ij(n-m)/K}
\left(J(j/K)+\frac{2\pi i}{N}I\right)^{-1}_{ab}
+\frac1K(\mathsf A_{N,0})_{ab}.
\tag{7}
$$

Here \(\mathsf A_{N,0}\) is the zero-frequency optical inverse in (6), extended by zero on its translation mode. The exact first harmonic sum is

$$
\sum_{j=1}^{K-1}\frac1{(j/K)(1-j/K)}
=2K H_{K-1}.
\tag{8}
$$

Therefore

$$
\boxed{
\|\mathsf A_N\|_{1\to\infty}
\le d_N:=\frac{2b_*H_{K-1}}N
+\frac{4c_0}{N(N-2\pi c_0)}.
}
\tag{9}
$$

This uses the largest matrix entry rather than the row sum of the Bloch bound. It accounts separately for the zero-frequency optical response.

On trace zero,

$$
\mathsf J_N^{-1}
=(I+\mathsf A_N\mathsf E_N)^{-1}\mathsf A_N.
\tag{10}
$$

Combining (1) and (9) gives the complete-source estimate

$$
\|\mathsf J_N^{-1}\|_{1\to\infty}
\le\frac{d_N}{1-qe}.
\tag{11}
$$

For every \(N\ge32\), \(4\mid N\), the zero-mode contribution satisfies
\(4c_0/(N-2\pi c_0)<0.1\). Also
\(H_{K-1}\le1+\log K\), \((1-qe)^{-1}<2\), and \(\log4>1/2\). Thus

$$
\boxed{
\|\mathsf J_N^{-1}f\|_\infty
<\frac{0.4(1+\log N)}N\|f\|_1,
\qquad\sum_i f_i=0.
}
\tag{12}
$$

The original \(\delta_N=\beta/N^2\) remains in \(\mathsf E_N\); no regularization limit is involved.

## Difference of neighboring cell responses

The difference (2) multiplies the nonzero Fourier block by
\(d(\theta)=e^{2\pi i\theta}-1\) and kills the zero block. Since

$$
\frac{|d(\theta)|}{\theta(1-\theta)}
\le\frac{2\pi\min(\theta,1-\theta)}{\theta(1-\theta)}
\le4\pi,
\tag{13}
$$

the same entrywise kernel argument gives

$$
\|\Delta\mathsf A_N\|_{1\to\infty}
\le\frac{4\pi b_*}N.
\tag{14}
$$

Parseval followed by Cauchy–Schwarz on the finite cell ring also gives

$$
\begin{aligned}
\|\Delta\mathsf A_N\|_{\infty\to\infty}
&\le\frac1N\sum_b\mathsf B_{*,ab}
\left(\sum_{j=1}^{K-1}\frac{|d(j/K)|^2}{s_j^2}\right)^{1/2}\\
&\le\frac{4\pi c_*\sqrt{K-1}}N
\le\frac{2\pi c_*}{\sqrt N}.
\end{aligned}
\tag{15}
$$

No commutation of the full source with cell translation is assumed. Instead, use the resolvent identity

$$
\Delta\mathsf J_N^{-1}
=\Delta\mathsf A_N
-\Delta\mathsf A_N\mathsf E_N\mathsf J_N^{-1}.
\tag{16}
$$

Equations (12), (14), and (15) imply

$$
\|\Delta\mathsf J_N^{-1}\|_{1\to\infty}
\le\frac1N\left[
4\pi b_*+2\pi c_*e\,\frac{0.4(1+\log N)}{\sqrt N}
\right].
\tag{17}
$$

The expression \((1+\log N)/\sqrt N\) decreases for \(N\ge32\). The bracket in (17) is less than three already at \(N=32\), proving

$$
\boxed{
\|\Delta\mathsf J_N^{-1}f\|_\infty
<\frac3N\|f\|_1,
\qquad\sum_i f_i=0.
}
\tag{18}
$$

The logarithm has disappeared from this discrete difference, even though the complete source can break cell translation symmetry.

## Consequence and missing interface theorem

If a force \(f\) is supported on \(m\) particles and has maximum size \(A\), (12) bounds its linear displacement by

$$
\frac{0.4mA(1+\log N)}N,
\tag{19}
$$

while (18) bounds its difference between neighboring cell copies by \(3mA/N\). Thus a number and size of forcing sites growing as \(N^{o(1)}\) produce displacement at most \(N^{-1+o(1)}\) under this specific full inverse. A sparse force is therefore better controlled than its maximum norm alone would suggest.

The constructed repeated pattern still has order-one force spread over order-\(N\) sites. Applying (12) to that background gives no small Newton correction. The triangular approximation in [the microscopic matching note](finite-beta-microscopic-triangular-matching-30.md) uses many different local cells; its global Jacobian is not \(\mathsf J_N\). In addition, an \(N^{-1+o(1)}\) displacement is not by itself small compared with every microscopic vector-divisor clearance. A nonlinear interface construction must control those local differences and retain the inverse as the cell word changes. The present estimate isolates a useful localized response mechanism without supplying those missing steps.
