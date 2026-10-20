# Hall source bound at high finite rank

The complete finite source contraction has a uniform joint thermal and Hall-parameter coefficient bound once the finite rank exceeds a constant multiple of \(r\log(r+1)\), where \(r\) is the source degree. Its source cost is the partition number \(p(r)\), and hence is subexponential in \(r\). The proof combines exact coefficient stability with the pressure reserve in the existing paired-source estimate. It leaves the lower finite-rank range unresolved.

The derivation also identifies a normalization correction: contracting the stable Cauchy kernel in two Hall alphabets gives an unweighted character sum over cycle types, not a Schur principal specialization. This affects the zero-parameter endpoint in [the rank-one bath-shift note](ward-hall-rank-one-bath-shift.md#zero-parameter-endpoint); its rank-one theorem is unaffected. The new deductions await review.

## Source and norm

Use \(W_N\) and \(K_{N,r}\) from [the finite Macdonald thermal source](ward-hall-thermal-source.md), and set

$$
\mathcal C_{N,\eta}(h,u)
=W_N(h,u)\langle K_{N,r}(A,B),s_\eta[AB]\rangle_{A,B},
\qquad \eta\vdash r,\quad r\ge1,
$$
$$
W_N(h,u)
=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{1}
$$

The pairing is the ordinary bilinear Hall pairing in both alphabets. Write

$$
\|F\|_{H,U}=\sum_{a,b\ge0}|[h^au^b]F|H^aU^b,
\qquad \delta=1-H,
\qquad
\mathcal Z(H)=(H;H)_\infty^{-1},
\qquad
\mathcal Z_U(H)=(UH;H)_\infty^{-1}.
$$

Every bound below includes extraction of the thermal coefficients.

## Exact stable contraction

Define the finite character sum

$$
\Sigma_\eta(h)
=\sum_{\nu\vdash r}\chi^{\eta'}(\nu)
\prod_{m\in\nu}\frac1{1-h^m},
\qquad
\mathcal S_\eta(h,u)
=\frac{(-1)^r}{(u;u)_\infty}\Sigma_\eta(h).
\tag{2}
$$

This is the exact stable-rank value of the source. To see the normalization explicitly, the finite spectral kernel is

$$
K_{N,r}
=(-1)^r
\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}
D_{N,\lambda}(h,u)Q_\lambda[B;h,u]
P_\lambda\!\left[\frac{\epsilon A}{1-u};h,u\right],
\tag{3}
$$

where \(p_m[\epsilon]=(-1)^{m-1}\). Replacing \(D_{N,\lambda}\) by one and completing the sum gives

$$
K_{\infty,r}
=(-1)^r\Omega\!\left[\frac{\epsilon AB}{1-h}\right]_{(r,r)}.
$$

The two expansions needed for its contraction are

$$
\Omega\!\left[\frac{\epsilon AB}{1-h}\right]_{(r,r)}
=\sum_{\nu\vdash r}
\frac{(-1)^{r-\ell(\nu)}}{z_\nu}
\left(\prod_{m\in\nu}\frac1{1-h^m}\right)
p_\nu[A]p_\nu[B],
$$
$$
s_\eta[AB]
=\sum_{\nu\vdash r}\frac{\chi^\eta(\nu)}{z_\nu}
p_\nu[A]p_\nu[B].
$$

The double Hall pairing supplies \(z_\nu^2\), cancelling both displayed centralizers. The result is exactly \(\Sigma_\eta\), with no residual factor \(z_\nu^{-1}\). Since \(W_N\) tends coefficientwise to \((u;u)_\infty^{-1}\), this proves (2).

Character boundedness gives the useful estimate

$$
\boxed{
\|\mathcal S_\eta\|_{H,U}
\le\frac{f^\eta p(r)}{(U;U)_\infty}\delta^{-r}.
}
\tag{4}
$$

The factor \(p(r)\) cannot be removed uniformly from the stable contraction: at \(h=u=0\) and \(\eta=(1^r)\), its magnitude is exactly \(p(r)\). For instance, \(r=2\), \(N\ge2\), and \(h=u=0\) give a contracted insertion equal to two. This contradicts the value one implicit in the old principal-specialization contraction. The corrected zero-parameter endpoint argument gives a bound with an additional factor \(p(r)\); it still has a universal exponential source base.

## Coefficient stability

For \(N>r\), all partitions \(\lambda\vdash r\) occur in (3), and

$$
D_{N,\lambda}
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}
=1+O\bigl(u^{N-\ell(\lambda)}\bigr).
$$

The Macdonald source coefficients are regular power series at \(u=0\), with coefficients rational in \(h\) and regular for \(|h|<1\). Also

$$
W_N-(u;u)_\infty^{-1}=O(u^N).
$$

Therefore

$$
\boxed{
\operatorname{ord}_u
\bigl(\mathcal C_{N,\eta}-\mathcal S_\eta\bigr)
\ge N-r,\qquad N>r.
}
\tag{5}
$$

In particular, every Hall coefficient through order \(M\) is exactly stable for \(N\ge r+M+1\), including all its thermal coefficients. The exponent \(N-r\) is the shape-independent threshold supplied by the finite norm; replacing it by \(N-r+1\) would incorrectly omit its last-row denominator.

## Radius transfer and pressure reserve

Fix \(0<U<U_+<1\), and put

$$
\tau=U/U_+,
\qquad c=1-U_+,
\qquad A_+=(U_+;U_+)_\infty^{-1},
$$
$$
C_r=4^r(r!)^2(r^2+1)^r.
\tag{6}
$$

The existing complete paired-source bound, followed by the character contraction, is

$$
\|\mathcal C_{N,\eta}\|_{H,U_+}
\le A_+ f^\eta C_r\delta^{-3r}\mathcal Z_{U_+}(H).
$$

Using (5) to transfer only the defect to the smaller Hall radius gives

$$
\boxed{
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,U}
\le A_+ f^\eta\tau^{N-r}
\left[C_r\delta^{-3r}\mathcal Z_{U_+}(H)
+p(r)\delta^{-r}\right].
}
\tag{7}
$$

An elementary pressure comparison is enough to absorb the two extra thermal poles per cell. Indeed,

$$
\begin{aligned}
\log\frac{\mathcal Z_{U_+}(H)}{\mathcal Z(H)}
&=-\sum_{k\ge1}\frac{1-U_+^k}{k}\frac{H^k}{1-H^k}\\
&\le -(1-U_+)\frac H{1-H}
=c-\frac c\delta.
\end{aligned}
$$

Thus, for every \(0\le H<1\),

$$
\delta^{-2r}\frac{\mathcal Z_{U_+}(H)}{\mathcal Z(H)}
\le e^c\left(\frac{2r}{ec}\right)^{2r}.
\tag{8}
$$

The last inequality maximizes \(t^{2r}e^{-ct}\) over \(t\ge1\). In particular, this comparison is uniform in the closing thermal radius.

## High-rank theorem

Set

$$
M_r(U_+)
=e^c C_r\left(\frac{2r}{ec}\right)^{2r}+p(r),
$$
$$
N_0(r;U,U_+)
=r+\left\lceil
\frac{\log M_r(U_+)}{\log(U_+/U)}
\right\rceil.
\tag{9}
$$

Then every \(N\ge N_0\) and every \(\eta\vdash r\) satisfy

$$
\boxed{
\|\mathcal C_{N,\eta}\|_{H,U}
\le A_+\bigl(p(r)+1\bigr)f^\eta\delta^{-r}\mathcal Z(H)
\le2A_+p(r)f^\eta\delta^{-r}\mathcal Z(H).
}
\tag{10}
$$

Indeed, (7)–(9) bound the defect by \(A_+f^\eta\delta^{-r}\mathcal Z(H)\), and (4) bounds the stable term. This proves the full joint coefficient-norm estimate, rather than an evaluation on positive real thermal parameters.

For fixed \(U,U_+\),

$$
\log M_r(U_+)=O_{U_+}\bigl(r\log(r+1)\bigr),
\qquad
N_0=O_{U,U_+}\bigl(r\log(r+1)\bigr).
$$

The source factor \(p(r)\) is \(\exp(O(\sqrt r))\). Consequently any fixed base \(B>1\) can replace it after adding a finite \(B\)-dependent prefactor independent of the parameter radii. The elementary inequality \(p(r)\le2^{r-1}\) also gives a universal base two directly. At \(U=0\), exact stability (5) gives (4) for every \(N>r\), without a radius-transfer threshold.

## Complete grand tail

The rank representation multiplies the source by the complete Ward factor \((\xi;u)_\infty\). For \(0\le\rho<1\), the high-rank tail therefore obeys

$$
\boxed{
\left\|
(\xi;u)_\infty
\sum_{N\ge N_0}\xi^N\mathcal C_{N,\eta}
\right\|_{\rho,H,U}
\le
\frac{\rho^{N_0}(-\rho;U)_\infty}{1-\rho}
A_+\bigl(p(r)+1\bigr)f^\eta
\delta^{-r}\mathcal Z(H).
}
\tag{11}
$$

The source-degree-dependent cutoff is explicit and independent of \(H\). No contribution below it has been estimated by (10) or (11).

## Remaining range

The mechanism is exact stability of the native Cauchy contraction, followed by Hall-radius suppression of its finite-rank defect. The smaller pressure of the existing coarse bound pays for the extra thermal poles only after the rank suppression has absorbed its source-degree constant. The unresolved range is \(1<N<N_0(r;U,U_+)\) at nonzero Hall radius. Thus this theorem extends the proven source estimate beyond the rank-one and zero-parameter cases, while preserving the original all-rank problem.
