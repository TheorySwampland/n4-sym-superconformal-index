# Acoustic sampling and a summable frequency split

Date: 2026-10-25. A continuum acoustic inverse followed by particle sampling is not an operator-norm parametrix on the full discrete acoustic Hölder space. This fails already for the exactly solvable uniform cotangent ring, including forcing constant on each complete cell and subsequent cell averaging. The discrepancy occurs at frequencies comparable to the mesh frequency; its norm does not shrink with rank.

A smoothing split resolves this particular obstruction in the uniform model. If the force has Hölder exponent \(0<\alpha<1\), smoothing over \(h\) particle labels gives a continuum consistency error \(O(h^{-1})\), while the remaining force has cumulative norm \(O(h^{1+\alpha}N^{-\alpha})\). The balanced choice \(h=N^{\alpha/(2+\alpha)}\) makes both small. On a dyadic seam annulus containing \(A\) labels, the corresponding cumulative estimate gains \(A^{-\alpha/(2+\alpha)}\), which is summable over annuli outside a growing inner window.

The exact counterexample and the force decomposition below are discrete statements. Transfer of the smoothed inverse to the actual varying cell matrix, including cutoff commutators and seam geometry, is not proved here. In particular, this note does not complete a global mixed inverse or assert a finite-rank critical array. The new deductions await separate independent review.

## Exact uniform symbol

Consider \(N\) equally spaced points \(r_j=j/N\) on a unit circle, with the normalized cotangent force

\[
F_{N,i}(r)=\frac1N\sum_{j\ne i}2\pi\cot\pi(r_i-r_j).
\tag{1}
\]

Its Jacobian is

\[
(J_Nv)_i=-\frac{2\pi^2}{N}
\sum_{j\ne i}\csc^2\!\frac{\pi(i-j)}N\,(v_i-v_j).
\tag{2}
\]

For \(e_k(j)=e^{2\pi i k j/N}\), let \(|k|\) denote the representative in \([0,N/2]\). Then

\[
\boxed{
J_Ne_k=-4\pi^2|k|\left(1-\frac{|k|}N\right)e_k.
}
\tag{3}
\]

For completeness, Parseval on the \(N\)-th roots of unity applied to \(1+z+\cdots+z^{k-1}\) gives

\[
\sum_{m=1}^{N-1}
\frac{\sin^2(\pi km/N)}{\sin^2(\pi m/N)}=k(N-k).
\tag{4}
\]

The imaginary part of the sum in (2) cancels, and \(1-\cos(2t)=2\sin^2t\), proving (3). The translation mode is the only zero.

The continuum material linearization at constant density is

\[
\mathcal L=-2\pi\partial_x H,
\qquad
H e^{2\pi ikx}=-i\operatorname{sgn}(k)e^{2\pi ikx},
\tag{5}
\]

so

\[
\mathcal L e^{2\pi ikx}=-4\pi^2|k|e^{2\pi ikx}.
\tag{6}
\]

Let \(T_N\) be trigonometric reconstruction from the particle grid and \(S_N\) sampling, on the mean-zero section. Equations (3) and (6) give the exact identity

\[
\boxed{
J_NS_N\mathcal L^{-1}T_N-I=-\frac{|D_N|}N,
\qquad |D_N|e_k=|k|e_k.
}
\tag{7}
\]

In particular, at \(|k|/N\to\theta\in(0,1/2]\), the defect on this mode is a nonzero scalar multiple \(-\theta+o(1)\) of the input. For any homogeneous norm in which the mode is nonzero, normalizing the input does not change this ratio. This applies to the discrete bulk \(C^\alpha\) norm

\[
\|f\|_{C_N^\alpha}
=\|f\|_\infty+
\sup_{i\ne j}\frac{|f_i-f_j|}{(m_{ij}/N)^\alpha}.
\tag{8}
\]

The uniform frozen rational ring with complex tangent \(a\ne0\) introduces the same common factor \(a^{-2}\) in the discrete and continuum principal operators. It does not change the ratio in (7). Equation (7) concerns this principal frozen model; no affine change of the physical cotangent period is being asserted for the actual array.

## Cell averaging does not remove the discrepancy

Group the same ring into cells of a fixed length \(l\), with \(N=lK\). Let \(P\) average over a cell and inject that average as a vector constant on the cell. Consider

\[
q_{c,s}=e^{2\pi ikc/K},
\qquad 0\le c<K,\quad 0\le s<l,
\qquad \theta=k/K\in(0,1/2).
\tag{9}
\]

Thus \(Pq=q\): the input has no optical component. Its particle Fourier expansion is

\[
q=\sum_{j=0}^{l-1}c_j e_{k+jK},
\qquad
c_j=\frac1l\sum_{s=0}^{l-1}
\exp\!\left[-\frac{2\pi i(\theta+j)s}l\right].
\tag{10}
\]

Averaging the \(j\)-th particle Fourier mode over its cell multiplies it by \(\overline{c_j}\). Hence (7) gives

\[
\boxed{
P\bigl(J_NS_N\mathcal L^{-1}T_N-I\bigr)Pq
=-\varepsilon_l(\theta)q,
}
\tag{11}
\]

where

\[
\varepsilon_l(\theta)
=\frac1l\sum_{j=0}^{l-1}|c_j|^2
\operatorname{dist}(\theta+j,l\mathbb Z).
\tag{12}
\]

Discrete Parseval gives \(\sum_j|c_j|^2=1\). For \(0<\theta\le1/2\), every distance in (12) is at least \(\theta\), so

\[
\boxed{
\varepsilon_l(\theta)\ge\theta/l>0.
}
\tag{13}
\]

Consequently the full discrete acoustic force space cannot be handled by a continuum consistency estimate that is uniformly small merely because cell averages were taken. The microscopic force channel must also accept rapid acoustic variation, rather than being restricted to zero-mean color forcing within each cell. This conclusion is about the continuum sampling construction, not about failure of the actual Jacobian to be invertible.

## A compactly supported force decomposition

Write the backward particle difference as \((DR)_i=R_i-R_{i-1}\). For a zero-total force, its cumulative norm is

\[
\|f\|_{\mathcal P_N}
=\sup_{I\text{ circular interval}}
\left|\sum_{i\in I}f_i\right|.
\tag{14}
\]

This is the oscillation of any periodic primitive. It is the norm used by the [frozen primitive inverse](finite-beta-discrete-primitive-newton-norm-41.md).

Let \(\eta_h(n)\) be an even, normalized smoothing kernel supported on \(|n|\le h<N/4\), obtained by sampling a fixed smooth bump and renormalizing. In particular

\[
\sum_n\eta_h(n)=1,
\qquad
\sum_n n\eta_h(n)=0.
\tag{15}
\]

Set \(S_hf=\eta_h*f\) and \(q=(I-S_h)f\). The sum of \(q\) is zero, even if the sum of \(f\) is not.

For an integer \(n\), define the signed sum

\[
T_nf_i=
\begin{cases}
\displaystyle\sum_{r=0}^{n-1}f_{i-r},&n>0,\\
0,&n=0,\\
\displaystyle-\sum_{r=n}^{-1}f_{i-r},&n<0.
\end{cases}
\tag{16}
\]

It satisfies \(DT_nf=f_i-f_{i-n}\). Thus

\[
R_i=\sum_n\eta_h(n)T_nf_i
\quad\Longrightarrow\quad DR=q.
\tag{17}
\]

The first-moment cancellation in (15) permits subtraction of \(nf_i\) from every \(T_nf_i\). If \([f]_{\alpha,\mathrm{label}}\) denotes the Hölder seminorm with label distance, then

\[
|T_nf_i-nf_i|
\le C_\alpha |n|^{1+\alpha}[f]_{\alpha,\mathrm{label}}.
\tag{18}
\]

Since \([f]_{\alpha,\mathrm{label}}\le N^{-\alpha}\|f\|_{C_N^\alpha}\), equations (17) and (18) prove

\[
\boxed{
\|(I-S_h)f\|_{\mathcal P_N}
\le C_\alpha h^{1+\alpha}N^{-\alpha}\|f\|_{C_N^\alpha}.
}
\tag{19}
\]

This uses cancellation of the primitive, not a bound by \(N\|q\|_\infty\). On an infinite label line the same argument applies to a compactly supported packet. Its smoothed remainder has compact support enlarged by at most \(h\), has zero total sum, and has the same primitive bound. There is therefore no boundary mean that must be discarded after the split.

## Uniform consistency of the smoothed part

For the uniform model, (7) implies

\[
\bigl(J_NS_N\mathcal L^{-1}T_N-I\bigr)S_h
=-\frac{|D_N|}N S_h.
\tag{20}
\]

The periodic kernel of \(|D_N|/N\), expressed with symmetric second differences, has weights bounded by \(C/m^2\) at circular label distance \(m\ge1\). The sampled smooth kernel satisfies

\[
\|2S_h-\tau_mS_h-\tau_{-m}S_h\|_{C_N^\alpha\to C_N^\alpha}
\le C\min\{1,m^2/h^2\},
\tag{21}
\]

because the corresponding convolution kernel has that \(\ell^1\) bound. Translation is an isometry for (8). Summing (21) against the inverse-square weights gives

\[
\sum_{m\le h}\frac1{m^2}\frac{m^2}{h^2}
+\sum_{m>h}\frac1{m^2}
\le C/h.
\tag{22}
\]

Consequently

\[
\boxed{
\left\|\bigl(J_NS_N\mathcal L^{-1}T_N-I\bigr)S_h
\right\|_{C_N^\alpha\to C_N^\alpha}
\le C_\alpha/h.
}
\tag{23}
\]

Together, (19) and (23) give the balanced scale

\[
\boxed{
\delta=\frac{\alpha}{2+\alpha},
\qquad h=N^\delta,
\qquad
h^{-1}+h^{1+\alpha}N^{-\alpha}=O(N^{-\delta}).
}
\tag{24}
\]

Equivalently, a Fourier cutoff at \(K_N=N^\beta\) works for

\[
\frac1{1+\alpha}<\beta<1,
\tag{25}
\]

with low-frequency defect \(O(K_N/N)\) and high-frequency primitive bound \(O(NK_N^{-1-\alpha})\). The balanced exponent is \(\beta=2/(2+\alpha)\). A smooth Fourier cutoff gives these bounds by the same convolution argument or a dyadic decomposition. The compact smoothing version (15)–(24) additionally preserves localization of force packets.

## Annular summability

Let a signed seam annulus contain labels of size \(A\), and let \(L_A\ge1\) denote its logarithmic density scale. Suppose a smoothly localized force packet has the genuine annular estimate

\[
\|f_A\|_\infty
+A^\alpha[f_A]_{\alpha,\mathrm{label}}
\le C L_A^{-2}.
\tag{26}
\]

A cutoff varying on the annulus scale preserves (26), with a changed constant. Use the even smoothing kernel on the unwrapped label line, with

\[
h_A=A^\delta,
\qquad \delta=\alpha/(2+\alpha).
\tag{27}
\]

The force remainder \(q_A=(I-S_{h_A})f_A\) has zero total sum and satisfies the exact discrete bound

\[
\boxed{
\|q_A\|_{\mathcal P}
\le C L_A^{-2}A^{-\alpha}h_A^{1+\alpha}
=C L_A^{-2}A^{-\delta}.
}
\tag{28}
\]

For dyadic annuli \(A=2^jR\), triangle inequality for the primitive gives

\[
\boxed{
\left\|\sum_{j\ge0}q_{2^jR}\right\|_{\mathcal P}
\le C\sum_{j\ge0}L_{2^jR}^{-2}(2^jR)^{-\delta}
\le C_\alpha R^{-\delta}.
}
\tag{29}
\]

Only the available finite set of annuli is used on a particle array. The bound is independent of how many there are. The supports are enlarged by \(o(A)\), so a dyadic cover still has bounded overlap for large \(R\).

In the corresponding uniform frozen annulus, (23) gives smoothed continuum consistency of size \(h_A^{-1}=A^{-\delta}\). Both the high-frequency primitive estimate and the frozen low-frequency defect are therefore summable or uniformly small outside the growing inner radius \(R\). The norm attached to the native acoustic force in [the continuum Dini inverse](finite-beta-native-contour-dini-newton-41.md) supplies exactly the hypothesis (26) for a vanishing seam remainder, after the physical-to-label annulus scaling. One-sided constant jets must be retained separately rather than cut into packets and charged to (26).

Equation (29) is already valid for arbitrary label data satisfying (26). The assertion about the smoothed inverse remains a frozen calculation. A global actual-array proof still needs the varying-grid and varying-cell consistency estimate for \(S_{h_A}f_A\), commutators of the localized inverse with annular cutoffs, and compatibility with the retained seam jet and optical component. The direct all-frequency consistency claim is false; the estimates above provide a concrete replacement that does not ask the continuum inverse to reproduce the full microscopic dispersion relation.
