# Macdonald boundary commutator and normal ordering

The cycle estimate in [corner-insertion.md](corner-insertion.md) proves an absolute convergence region near a facet. The identities below identify the cancellation discarded by its positive majorant. Every failure of the stable Fock-space cycle recursion is a commutator with a finite-rank diagonal operator. The entire transverse perturbation can also be resummed exactly into a modified occupation-number trace. These are formal identities and a proposed next mechanism, not an estimate of a positive interior coefficient rate. The derivation is new and awaits independent review.

## Stable Fock representation

Work with the stable Macdonald scalar product at parameters \((v,t)\):

\[
\langle p_\lambda,p_\mu\rangle
=\delta_{\lambda\mu}z_\lambda\chi_\lambda,
\qquad
\chi_m=\frac{1-v^m}{1-t^m},
\qquad
\chi_\lambda=\prod_m\chi_m^{n_m(\lambda)}.
\]

Let \(D\) be the homogeneous degree operator, \(M_m\) multiplication by \(p_m\), and \(M_m^\dagger\) its bilinear adjoint. Thus

\[
M_m^\dagger=m\chi_m\frac{\partial}{\partial p_m},
\qquad
[M_m^\dagger,M_n]=\delta_{mn}m\chi_m,
\qquad
M_m^\dagger u^D=u^m u^D M_m^\dagger.
\]

The adjoint is algebraic, not a complex-conjugate transpose. All operators preserve or shift homogeneous degree by specified finite amounts, so traces weighted by \(u^D\) are well-defined formal series.

Define \(\mathsf P_N\) to be diagonal in the stable Macdonald basis:

\[
\mathsf P_N P_\nu=r_N(\nu)P_\nu,
\qquad
r_N(\nu)=
\begin{cases}
R_{N,\nu},&\ell(\nu)\leq N,\\
0,&\ell(\nu)>N,
\end{cases}
\]

where

\[
R_{N,\nu}
=\prod_{i=1}^{\ell(\nu)}
\frac{(t^{N-i+1};v)_{\nu_i}}
{(t^{N-i}v;v)_{\nu_i}}.
\]

This operator contains both the row cutoff and the finite-variable norm correction. It is not an orthogonal projection unless all its nonzero eigenvalues happen to equal one. With \(M_\lambda=\prod_m M_m^{n_m(\lambda)}\), the exact inserted facet formula becomes

\[
\boxed{\quad
\mathcal L_{N,\lambda}
=H_N\operatorname{Tr}\big(u^D M_\lambda^\dagger
\mathsf P_N M_\lambda\big).
\quad}
\]

Indeed, in the normalized Macdonald basis \(\sqrt{b_\nu}P_\nu\), the multiplication coefficient is \(a_{\lambda,\nu}^{\kappa}\sqrt{b_\nu/b_\kappa}\). The diagonal trace is therefore exactly the algebraic square in the insertion formula of [slab.md](slab.md#macdonald-insertion).

## Boundary commutator identity

For a part \(m\) of \(\lambda\), let \(\mu=\lambda\setminus\{m\}\). Then

\[
\boxed{\quad
(1-u^m)\mathcal L_{N,\lambda}
=m\chi_m n_m(\lambda)\mathcal L_{N,\mu}
+\mathcal E_{N,\lambda,m},
\quad}
\]

where the exact remainder is

\[
\mathcal E_{N,\lambda,m}
=H_N\operatorname{Tr}\left[
u^D M_\lambda^\dagger
[\mathsf P_N,M_m]M_\mu\right].
\]

Here is the derivation. For any degree-preserving operator \(B\), cyclicity of the graded trace and the displayed commutation relation give

\[
(1-u^m)\operatorname{Tr}(u^D M_m^\dagger B M_m)
=m\chi_m\operatorname{Tr}(u^D B)
+\operatorname{Tr}(u^D M_m^\dagger[B,M_m]).
\]

Take \(B=M_\mu^\dagger\mathsf P_NM_\mu\). Multiplication operators commute, while

\[
[M_\mu^\dagger,M_m]
=n_m(\mu)m\chi_m M_{\mu\setminus\{m\}}^\dagger
\]

when \(n_m(\mu)>0\), and this commutator is zero otherwise. Its contribution is \(n_m(\mu)m\chi_m\mathcal L_{N,\mu}\). Together with the first term, it gives the multiplicity \(n_m(\lambda)\) above.

If \(\mathsf P_N\) is replaced by the identity, the remainder vanishes and iteration yields precisely

\[
\operatorname{Tr}(u^D M_\lambda^\dagger M_\lambda)
=Z(u)z_\lambda\prod_m
\left(\frac{\chi_m}{1-u^m}\right)^{n_m(\lambda)}.
\]

The transverse single-letter perturbation contains a factor \(1-u^m\). The identity shows where that factor can cancel before coefficient norms are taken, and where finite-rank corrections obstruct the cancellation.

The commutator is explicitly localized in the Macdonald basis:

\[
[P_\kappa]\big([\mathsf P_N,M_m]P_\nu\big)
=\big(r_N(\kappa)-r_N(\nu)\big)
a_{(m),\nu}^{\kappa}.
\]

For one box added in row \(i\leq N\), with both partitions inside the rank cutoff,

\[
\frac{R_{N,\nu+\mathbf1_i}}{R_{N,\nu}}
=\frac{1-t^{N-i+1}v^{\nu_i}}
{1-t^{N-i}v^{\nu_i+1}},
\]

and hence

\[
R_{N,\nu+\mathbf1_i}-R_{N,\nu}
=R_{N,\nu}\frac{(v-t)t^{N-i}v^{\nu_i}}
{1-t^{N-i}v^{\nu_i+1}}.
\]

At fixed coefficient radii this difference has norm at most a constant times \(T^{N-i}V^{\nu_i}\). A transition to row \(N+1\) instead has difference \(-R_{N,\nu}\). Thus the remainder has a norm-correction part decaying away from the lower-left edge and a genuine cutoff part. This localization alone does not control repeated commutators at transverse degree \(O(N^2)\).

## Exact occupation trace

For a partition \(\gamma=(1^{r_1}2^{r_2}\cdots)\), define the diagonal matrix element

\[
d_{N,\gamma}(t,v)
=[p_\gamma]\big(\mathsf P_Np_\gamma\big).
\]

This is the same diagonal entry in the normalized power-sum basis. Let

\[
\delta_m=f(t^m,u^m,z^m,v^m)-f_0(t^m,u^m,v^m),
\qquad
w_m=u^m+\chi_m\delta_m.
\]

Define an operator \(\mathsf W\), diagonal in the power-sum basis, by

\[
\mathsf Wp_\gamma=\left(\prod_m w_m^{r_m}\right)p_\gamma.
\]

The exact full U(N) index is

\[
\boxed{\quad
\mathcal I_N^U
=H_N\operatorname{Tr}(\mathsf W\mathsf P_N)
=H_N\sum_\gamma d_{N,\gamma}(t,v)
\prod_m w_m^{r_m}.
\quad}
\]

To verify the normal ordering, consider one mode. An insertion multiplicity \(r\) acting on occupation \(n\) contributes

\[
\frac{\delta_m^r}{m^rr!}
u^{mn}(m\chi_m)^r\frac{(n+r)!}{n!}
d_{N,n+r}.
\]

At fixed final occupation \(k=n+r\), summing the allowed \(r\) gives

\[
\sum_{r=0}^k\binom kr
(u^m)^{k-r}(\chi_m\delta_m)^r
=(u^m+\chi_m\delta_m)^k.
\]

The same calculation applies independently to every mode and to a general diagonal entry indexed by their occupation vector. Off-diagonal entries of \(\mathsf P_N\) do not contribute to this trace. This proves the formula without positivity assumptions.

In the present index, the modified weights simplify to

\[
w_m=u^m+
\frac{z^m(1-u^m)(1-(tu/v)^m)}
{1-(tuz/v)^m},
\qquad
\boxed{\quad
1-w_m=
\frac{(1-u^m)(1-z^m)}{1-(tuz/v)^m}.
\quad}
\]

The identities are coefficientwise formal in \(u,z\), with the original Laurent grading retained: every \(w_m\) has strictly positive \((u,z)\) degree, so each fixed coefficient involves only finitely many occupation vectors. The resummed occupation series has its own absolute-convergence requirement; convergence of the index alone does not justify this change of basis in an infinite trace.

There is a nonempty analytic region where that requirement follows from the cycle bound. Setting the thermal variable to zero in a single insertion gives

\[
\mathcal L_{N,\gamma}(t,0,v)
=H_N z_\gamma\chi_\gamma d_{N,\gamma}.
\]

The cycle bound, the uniform norm of \(H_N^{-1}\), and the geometric bound on \(\|\chi_\gamma^{-1}\|\) therefore give \(\|d_{N,\gamma}\|_{T,V}\leq M D^{|\gamma|}\) at fixed \(T,V\), with constants independent of rank. For sufficiently small \(U,R\), the product

\[
\prod_{m\geq1}
\left(1-D^m\|w_m\|_{T,U,R,V}\right)^{-1}
\]

converges and bounds the occupation sum absolutely. This supplies its analytic interpretation in a smaller region. Elsewhere the displayed trace remains a coefficientwise identity unless a separate convergence estimate is supplied.

Replacing \(\mathsf P_N\) by the identity gives \(\prod_m(1-w_m)^{-1}\). Together with \(H_\infty=(v;v)_\infty/(t;t)_\infty\), this is exactly the known stable U(N) product. Thus all finite-rank departure is isolated in the diagonal coefficients \(d_{N,\gamma}-1\), as well as the elementary prefactor difference \(H_N-H_\infty\).

## Remaining estimate

At real positive Macdonald parameters, \(\mathsf P_N\) is a positive operator with uniformly bounded eigenvalues. Its power-sum diagonal entries are then bounded by the same constant. At complex parameters the scalar product is bilinear, and bounded eigenvalues in the Macdonald basis do not bound these diagonal entries or their independent parameter coefficient norms.

The existing corner argument controls a positive majorant of repeated multiplication, but does not estimate the cancellations in \(\mathcal E_{N,\lambda,m}\) or in the diagonal weights \(d_{N,\gamma}\). Such an estimate could improve the fugacity radius beyond the present confinement tube. In particular, the dual tube currently pays two small tangential factors and gives \(O(\epsilon\log(1/\epsilon))\) at zero spin difference, whereas the comparison entropy is linear in \(\epsilon\). The identities above identify the exact normal-ordering cancellation that would need to survive a finite-rank bound. They do not establish that it does survive, and they do not settle the interior proposition.
