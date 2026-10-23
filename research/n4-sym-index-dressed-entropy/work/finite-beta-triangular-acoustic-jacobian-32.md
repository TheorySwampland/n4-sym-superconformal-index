# Complete acoustic Jacobian at the triangular limit

Date: 2026-10-23. Along the actual variable-density triangular approximate configurations, the full physical Jacobian has a strictly coercive compression to every fixed band of nonconstant folded Fourier modes. Its limiting symbol retains every modular mode and the original regulator. The modular correction is less than one percent of the negative cotangent part, independently of the choice or conditioning of microscopic rational cells.

An exact finite-rank identity also identifies an order-one optical component in the image of a smooth Fourier displacement. This component is retained below. The compressed coercivity is not a full-matrix inverse, and discarding the optical component would not justify a nonlinear correction. The deduction awaits separate independent review.

The configurations in [the microscopic matching theorem](finite-beta-microscopic-triangular-matching-30.md) satisfy all hypotheses used here. The more general [real-limit rigidity theorem](finite-beta-real-limit-moment-rigidity-32.md) supplies the same triangular limit from bounded thin approximate criticality and either support in \([-1,1]\) or the minimum second moment. Thus the calculation applies to a varying cell pattern and is not a transfer of a single periodic-cell inverse.

## Finite-rank Fourier identity

Let \(r_1,\ldots,r_N\) be nondivisor coordinates with \(\sum_i r_i=0\), and define

$$
w_i=e^{2\pi i r_i},\qquad
a_m=\frac1N\sum_iw_i^m,\qquad
b_m=\frac1N\sum_i r_iw_i^m,\qquad m\in\mathbb Z.
\tag{1}
$$

In particular \(a_0=1\) and \(b_0=0\). Write

$$
T_i=\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}.
\tag{2}
$$

The physical cotangent Jacobian, in the normalization of the force \(N^{-1}\sum_{j\ne i}F(r_i-r_j)\), is

$$
(\mathsf J_N^{\mathrm{cot}}u)_i
=\frac{8\pi^2}{N}\sum_{j\ne i}
\frac{w_iw_j}{(w_i-w_j)^2}(u_i-u_j).
\tag{3}
$$

For \(m\ne0\), put \(n=|m|\), \(\epsilon=\operatorname{sgn}m\), and let \(v_m\) have entries \(w_i^m\). Then the exact identity is

$$
\boxed{
(\mathsf J_N^{\mathrm{cot}}v_m)_i
=4\pi^2n w_i^m
\left(\epsilon\frac{T_i}{N}-1+\frac nN\right)
-8\pi^2\sum_{\ell=1}^{n-1}
(n-\ell)a_{\epsilon\ell}w_i^{\epsilon(n-\ell)}.
}
\tag{4}
$$

There are no pair denominators on the right side other than the original cotangent force \(T_i\). This is useful at a microscopic contact, where estimating the individual Jacobian entries would lose powers of the pair separation.

For \(m>0\), divide \(w_i^m-w_j^m\) by \(w_i-w_j\), then use

$$
\sum_{j\ne i}\frac{w_j}{w_i-w_j}
=\frac{T_i-(N-1)}2.
\tag{5}
$$

The resulting double sum has \(m-\ell\) occurrences of the power sum \(Na_\ell-w_i^\ell\), giving (4). Replacing every \(w_i\) by \(w_i^{-1}\) changes \(T_i\) to \(-T_i\), while leaving the kernel in (3) unchanged, and proves the negative-mode formula. The [short exact program](finite-beta-triangular-acoustic-jacobian-32.py) checks both signs on rational root sets and certifies the scalar bound below; [its output](finite-beta-triangular-acoustic-jacobian-32.json) records those checks.

## Exact modular response through moments

Keep the full physical functions

$$
h_\delta(s)=\sum_{k\ge1}C_k(e^{2\pi iks}-e^{-2\pi iks}),
\qquad
v_\delta(s)=\sum_{k\ge1}V_k(e^{2\pi iks}+e^{-2\pi iks}),
\tag{6}
$$

and \(S_\delta=h_\delta+s h_\delta'+v_\delta'\). The coefficients in this section are evaluated at the original \(\delta_N=\beta/N^2\). Put

$$
z_k=2\pi ik,\qquad
B_k=2z_kC_k+z_k^2V_k,\qquad D_k=z_k^2C_k.
\tag{7}
$$

For any integer \(m\), define

$$
\begin{aligned}
I_{m,i}=\sum_{k\ge1}\bigl[{}
&(B_k+D_kr_i)w_i^k a_{m-k}-D_kw_i^k b_{m-k}\\
&+(B_k-D_kr_i)w_i^{-k}a_{m+k}+D_kw_i^{-k}b_{m+k}\bigr].
\end{aligned}
\tag{8}
$$

This is just the normally convergent expansion of
\(N^{-1}\sum_j S_{\delta_N}'(r_i-r_j)w_j^m\). The source Jacobian therefore satisfies the exact identity

$$
\boxed{(\mathsf E_Nv_m)_i=w_i^m I_{0,i}-I_{m,i}.}
\tag{9}
$$

The formula retains all positive and negative harmonics. It also exhibits why the lift-weighted moments \(b_m\), rather than only the folded moments \(a_m\), are needed for the complete physical source.

## Thin triangular configuration

Suppose a sequence has the following properties:

* The coordinates are uniformly bounded, their maximum imaginary height tends to zero, and their trace is zero.
* Their empirical measure tends to \(T(r)\,dr=(1-|r|)_+\,dr\).
* Their complete normalized force \(f_N\), at the original \(\delta_N\), satisfies \(N^{-1}\sum_i|f_{N,i}|\to0\).

No additional lower bound on pair separations is used in this theorem. At each finite rank the configuration remains off the divisors so that the force and Jacobian exist. These properties hold for the all-rank cell construction because its normalized Euclidean force tends to zero.

The triangle has

$$
\int e^{2\pi imr}T(r)\,dr=\mathbf1_{m=0},
\qquad
\int r e^{2\pi imr}T(r)\,dr=0.
\tag{10}
$$

Consequently \(a_m\to\mathbf1_{m=0}\) and \(b_m\to0\) at every fixed integer mode. The full source also has the exact continuum cancellation

$$
\int S_\delta(r-s)T(s)\,ds=0.
\tag{11}
$$

Normal convergence, the uniform coordinate bound, and empirical convergence show that its discrete average tends to zero uniformly in the particle label. The complete force equation then gives

$$
\frac1N\sum_i\left|\frac{T_i}{N}+r_i\right|\longrightarrow0.
\tag{12}
$$

This follows from approximate criticality, rather than replacing a singular cotangent sum by an unproved principal-value continuum integral.

Use centered Fourier displacements

$$
u_m=v_m-a_m\mathbf1,
\tag{13}
$$

which lie in the exact trace-zero section. Let \(\mathsf J_N\) denote the complete physical Jacobian on that section. Equations (4), (8)–(12) yield, for each fixed \(m\ne0\),

$$
\boxed{
(\mathsf J_Nu_m)_i
=\sigma_m(\delta_N)w_i^m
+\tau_m(\delta_N)r_iw_i^m+e_{m,N,i},
\qquad
\frac1N\sum_i|e_{m,N,i}|\longrightarrow0,
}
\tag{14}
$$

where

$$
\boxed{
\begin{aligned}
\sigma_m(\delta)
&=-4\pi^2|m|+2\pi i
-4\pi i|m|C_{|m|}(\delta)+4\pi^2m^2V_{|m|}(\delta),\\
\tau_m(\delta)
&=-\operatorname{sgn}(m)4\pi^2|m|
\bigl[1-|m|C_{|m|}(\delta)\bigr].
\end{aligned}
}
\tag{15}
$$

The Gaussian term is exactly \(2\pi i u_m\), so its constant correction \(-2\pi i a_m\) is included in the vanishing error in (14). For the source term, (8) leaves only \(k=|m|\): it tends to \(-[B_{|m|}+\operatorname{sgn}(m)D_{|m|}r_i]w_i^m\). This proves both coefficients in (15).

If the normalized Euclidean force tends to zero, as it does in the matched array, the same proof strengthens the error in (14) to \((N^{-1}\sum_i|e_{m,N,i}|^2)^{1/2}\to0\). The only nonuniform term in the exact identity is the original force, which enters linearly; all moment and source errors are uniform. Thus the displayed acoustic-to-optical response also holds in the empirical Euclidean norm for that actual construction.

## Actual compressed coercivity

For a fixed integer \(L\), let \(U_N\) have the \(2L\) columns \(u_m\), \(0<|m|\le L\). Use the ordinary Hermitian inner product on the particle coordinates. Then

$$
\frac1N U_N^*U_N\longrightarrow I,
\tag{16}
$$

and

$$
\boxed{
\frac1N U_N^*\mathsf J_NU_N
-\operatorname{diag}_{0<|m|\le L}\sigma_m(\delta_N)
\longrightarrow0.
}
\tag{17}
$$

Indeed, multiplying (14) by \(w_i^{-\ell}\) and averaging leaves \(\sigma_m\mathbf1_{m=\ell}\), because every lift-weighted moment vanishes, including \(b_0\). Replacing \(w_i^{-\ell}\) by \(\overline{w_i^\ell}\) changes the average by \(o(1)\): their maximum difference tends to zero, while (14) bounds the empirical \(\ell^1\) norm of the Jacobian output. Centering the test vector makes no further contribution because the physical Jacobian has zero column sum.

The established complete-source majorants, valid uniformly in \(0\le\delta\le\beta/4\), are

$$
|C_n|\le1.02\frac{\varepsilon^n}{n},\qquad
|V_n|\le3.3\frac{\varepsilon^n}{n},\qquad
\varepsilon<\frac1{400}.
\tag{18}
$$

Therefore, at every integer \(n\ge1\),

$$
\begin{aligned}
\frac{|\sigma_n-(-4\pi^2n+2\pi i)|}{4\pi^2n}
&\le\frac{|C_n|}{\pi}+n|V_n|\\
&\le\frac{3.3+1.02/\pi}{400}
<0.01.
\end{aligned}
\tag{19}
$$

It follows that

$$
\boxed{
\operatorname{Re}\sigma_m(\delta)
<-0.99\,(4\pi^2|m|),
\qquad m\ne0.
}
\tag{20}
$$

The coefficient \(2\pi i\) is kept in the symbol and does not affect its real part. In particular, for every fixed band and all sufficiently large ranks, (17) gives

$$
-\operatorname{Re}\left[\frac1N
\langle U_Nc,\mathsf J_NU_Nc\rangle\right]
\ge0.98\,(4\pi^2)
\sum_{0<|m|\le L}|m|\,|c_m|^2.
\tag{21}
$$

This is a coercive statement for the actual complete Jacobian evaluated at the variable-density approximate configuration. The rank threshold may depend on the Fourier band and on the convergence of that sequence.

## Growing band in the matched array

The same identities give a quantitative version. Let \(d_N\) be the Euclidean Wasserstein distance of the empirical law from the triangle, \(h_N=\max_i|\operatorname{Im}r_i|\), and \(\eta_N=N^{-1}\sum_i|f_{N,i}|\). Keep a fixed uniform coordinate bound \(R\). There is a constant \(C_R\), independent of the rank and band, such that whenever \(Lh_N\le1\) and \(h_N\) lies in a fixed smaller source strip,

$$
\left\|\frac1N U_N^*U_N-I\right\|_2
\le C_R L^2(d_N+h_N),
\tag{22}
$$

and

$$
\boxed{
\left\|\frac1N U_N^*\mathsf J_NU_N
-\operatorname{diag}\sigma_m(\delta_N)\right\|_2
\le C_R\left(
L^2\eta_N+\frac{L^3}{N}+L^4d_N+L^3h_N
\right).
}
\tag{23}
$$

Here the diagonal is indexed by \(0<|m|\le L\). To see the powers in (23), transport gives
\(|a_m-\mathbf1_{m=0}|+|b_m|\le C_R(1+|m|)e^{2\pi|m|h_N}d_N\). The cotangent identity (4) consequently has empirical \(\ell^1\) error bounded by
\(C_R[L\eta_N+L^2/N+L^3d_N]\), since \(\sum_{\ell<n}(n-\ell)\ell=O(n^3)\). The normally convergent source identity (8) contributes at most \(C_R(1+L)d_N\); the factors exponential in the source harmonic are absorbed by its geometric coefficient decay. Replacing a negative-mode test by the Hermitian conjugate contributes at most \(C_RL^2h_N\) per entry. Multiplying the largest entry bound by the matrix dimension \(2L\) proves (23). The same transport estimate proves (22). Factors \(e^{cLh_N}\) are uniformly bounded under the displayed hypothesis and are absorbed in \(C_R\).

For the specific all-rank construction at stage \(M=M(N)\) in the matching theorem,

$$
d_N\le\frac{C}{M}+N^{-1+o(1)},\qquad
h_N\le N^{-1+o(1)},\qquad
\eta_N\le\frac{C}{M}+N^{-1/4+o(1)}.
\tag{24}
$$

The last estimate follows from its normalized Euclidean force bound with interface radius \(\lfloor\sqrt N\rfloor\). Its diagonal stage choice also makes every fixed power of \(M\) equal to \(N^{o(1)}\). Choose

$$
\boxed{L_N=\max\{1,\lfloor M(N)^{1/5}\rfloor\}.}
\tag{25}
$$

Then \(L_N\to\infty\), and the right sides of (22) and (23) tend to zero. In particular, (21) holds for this growing Fourier band at every sufficiently large integer rank. This identifies an increasing acoustic subspace on which the actual variable-density Jacobian is coercive; the remaining microscopic and interface complement is still not controlled.

## Role in a global inverse

The physical modular source does not threaten the limiting long-wave invertibility: its entire acoustic perturbation fits inside the explicit margin (19). Thus a successful microscopic gluing theorem need not absorb the full source by multiplying a potentially large optical inverse constant by the crude source row norm.

The optical term in (14), however, is generally order one. Although it has zero limiting projection on every fixed folded Fourier mode, it has not vanished as a particle vector. A global inverse must solve for this component, control the interfaces, and bound its feedback into the acoustic sector. In a uniformly gapped optical sector its expected correction has size \(N^{-1}\); this last statement describes the required mechanism and is not proved here for the varying cell word.

Equations (14)–(21) identify and control the complete acoustic part of that problem. They do not establish an inverse on the complementary particle space, preservation of microscopic divisor clearance, a nonlinear critical point, or participation in the original signed gauge cycle.
