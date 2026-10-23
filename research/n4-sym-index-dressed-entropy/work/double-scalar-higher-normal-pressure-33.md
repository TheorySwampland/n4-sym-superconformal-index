# Full normal pressure at higher cyclotomic wall

Date: 2026-10-23. The actual closed physical component at a primitive cubic or quartic scalar wall has a sharp upper pressure on a complete complex normal circle, including every normal order required by the scalar residue. The result retains the original central and diffuse filters and the scalar Laurent weight. A positive Haar majorant gives the sharp bound on an inside approach interval; quantitative polynomial continuation transfers that bound to a small full complex disk at subquadratic cost.

The same argument applies to any fixed cyclotomic order satisfying the explicit source inequality below. It controls every fixed finite collection of orders after choosing a sufficiently small physical nome. It does not give a uniform gap for all orders growing with rank, nor identify this closed component with the full scalar contour assembly.

## Physical parameter and statement

Fix \(a\ge1\), \(d\in\{3,4\}\), and a primitive \(d\)-th root \(\omega\). Choose a real base point satisfying

\[
0<p,q<1,\qquad u>1,\qquad qu<p^{2a},\qquad
\mathfrak b=
\frac{2[pq+pu+qu+u^{-1}]}{(1-p)(1-q)}<1.
\tag{1}
\]

Retain the isolation of other physical divisors required by [the cyclotomic current](double-scalar-cyclotomic-theta-current.md). In particular, the original canceled physical pair factor is holomorphic and nonzero on a fixed ratio annulus. The scalar coordinate and original balance are

\[
t=p^{-a}\lambda,\qquad
\lambda=\omega(1-h)^{1/d},\qquad
t_0=p^{-a}\omega,\qquad
w=\frac{pq}{tu}.
\tag{2}
\]

Let

\[
m=\lfloor N/d\rfloor,\qquad
J_N[B](h)=h^m\mathcal I_N^{\rm cl}(h;B).
\tag{3}
\]

The insertion \(B\) is one or either original binomial filter \(C_{K_N}(Q_N)\), \(D_{K_N}(Q_N)\), with its original threshold and \(K_N\le C_*N^2\). On a sufficiently small fixed complex parameter neighborhood of the base point, define

\[
\sigma_d=\frac1{2d}\operatorname{Re}\log K_d(1),
\tag{4}
\]

where \(K_d\) is the complete physical polygon kernel at nomes \(p^d,q^d\), flavors \(p^{-ad},u^d\), with the logarithm continued from the positive real slice.

There are constants \(c,L,C>0\), independent of rank, such that for

\[
\rho_N=cN^{-L-1}
\]

and all sufficiently large \(N\),

\[
\boxed{
\sup_{|h|\le\rho_N}|J_N[B](h)|
\le\exp\!\left[
\sigma_dN^2+C\frac{N^2}{\log N}
\right].
}
\tag{5}
\]

Consequently, uniformly for integer \(|k|\le C_1N^2\),

\[
\boxed{
\left|
\operatorname*{Res}_{t=t_0}
t^{-k}\mathcal I_N^{\rm cl}(t;B)\frac{dt}{t}
\right|
\le |t_0|^{-k}
\exp\!\left[
\sigma_dN^2+C\frac{N^2}{\log N}
\right].
}
\tag{6}
\]

The assertion is an upper bound at all ranks, with no divisibility requirement on \(N\). At the real base point, \(\sigma_d=s_d<s_2\) by [the physical pressure hierarchy](double-scalar-competing-wall-assembly-32.md). A uniform strict gap from the antipodal pressure therefore holds for these complete cubic and quartic residues on a sufficiently small fixed complex neighborhood.

## Exact regular physical Fourier coefficient

Factor the original pair as

\[
\mathfrak K(z;t,u)=U(z;\lambda)Q_\lambda(z),
\qquad
Q_\lambda(z)=
\frac{(1-z)(1-z^{-1})}
{(1-\lambda z)(1-\lambda/z)}.
\tag{7}
\]

The normally convergent logarithm of the complete regular factor is

\[
\log U(z;\lambda)
=2c_0(\lambda)+
\sum_{n\ge1}\frac{v_n(\lambda)}n(z^n+z^{-n}),
\qquad
c_0(\lambda)=a\log u+\log\lambda.
\tag{8}
\]

Only the real part of the indicated constant is used, so the local choice of the phase logarithm causes no ambiguity. For real parameters satisfying (1), put

\[
\begin{aligned}
D_n&=(1-p^n)(1-q^n),\\
\alpha_n&=
\frac{[p^n+q^n-(pq)^n](u^n-1)}{D_n},\\
\beta_n&=
\frac{(pq)^n+(1-p^n-q^n)u^{-n}}{D_n},\\
A_n&=\frac{1-u^{-n}}{1-q^n}\sum_{j=1}^a p^{jn},\\
B_n&=\frac{1-u^{-n}}{1-q^n}\sum_{j=1}^a(qu/p^j)^n.
\end{aligned}
\tag{9}
\]

The exact coefficient is

\[
\boxed{
v_n(\lambda)
=(1-\lambda^n)\alpha_n+
(1-\lambda^{-n})\beta_n+
\lambda^{-n}A_n-\lambda^nB_n.
}
\tag{10}
\]

For derivation, first telescope the \(a\) powers of \(p\) in the gamma quotient. The finite theta quotient contributes \(2a\log u\) and coefficient \(\lambda^{-n}A_n-\lambda^nB_n\). In the remaining gamma quotient, remove its rational pole by

\[
\Gamma_e(x;p,q)
=\frac1{1-x}
\exp\!\left[
\sum_{n\ge1}
\frac{[p^n+q^n-(pq)^n]x^n-(pq/x)^n}
{nD_n}
\right],
\tag{11}
\]

where the notation in (11) means multiplication of \((1-x)^{-1}\) by the exponential. Its common annulus is \(pq<|x|<\min(p^{-1},q^{-1})\). The rational factor at the exterior flavor \(u\) obeys

\[
\frac{(1-\lambda uz)(1-\lambda u/z)}
{(1-uz)(1-u/z)}
=\lambda^2
\frac{(1-u^{-1}\lambda^{-1}z)(1-u^{-1}\lambda^{-1}/z)}
{(1-u^{-1}z)(1-u^{-1}/z)}.
\tag{12}
\]

Combining its Fourier expansion with the regular exponential terms gives precisely the first two terms of (10). Conditions (1) imply \(pu<1\) and \(p+q<1\), so all the displayed annuli contain the physical circle for \(\lambda\) sufficiently close to \(\omega\). No physical source is dropped in (10).

For clarity, (11) can equivalently be written without the product convention as

\[
\log[(1-x)\Gamma_e(x;p,q)]
=\sum_{n\ge1}
\frac{[p^n+q^n-(pq)^n]x^n-(pq/x)^n}
{nD_n}.
\tag{13}
\]

Write

\[
c_n=\alpha_n+\beta_n,\qquad b_n=A_n-B_n.
\tag{14}
\]

Then \(b_n>0\), and

\[
0<c_n\le
\frac{(pu)^n+(qu)^n+(pq)^n+u^{-n}}
{(1-p)(1-q)}
\le\frac{\mathfrak b}{2}<1.
\tag{15}
\]

The sequences in (9) decay exponentially. At the wall, if \(\vartheta_n=\arg(\omega^n)\), equation (10) gives

\[
\boxed{
\operatorname{Re}v_n(\omega)
=(1-\cos\vartheta_n)c_n+b_n\cos\vartheta_n.
}
\tag{16}
\]

For \(d=3\) or \(4\), every nonresonant mode \(d\nmid n\) has \(\cos\vartheta_n\le0\). Therefore

\[
\operatorname{Re}v_n(\omega)
\le\frac{\mathfrak b}{2}(1-\cos\vartheta_n).
\tag{17}
\]

The strict margin in (17) persists uniformly on a small fixed complex parameter neighborhood. Exponential decay handles all sufficiently high modes, and continuity handles the remaining finitely many modes.

## Sharp inside estimate with the original filter

Take \(\lambda=r\omega\) with \(r<1\) sufficiently close to one. Uniform annular regularity gives constants \(C>0\), \(0<\chi<1\) such that

\[
|v_n(r\omega)|+|\partial_rv_n(r\omega)|\le C\chi^n.
\tag{18}
\]

For every nonresonant mode, there is a common \(\eta<1\) with

\[
\operatorname{Re}v_n(r\omega)
\le\eta r^n(1-\cos\vartheta_n).
\tag{19}
\]

To justify the simultaneous assertion, choose \(r_0>\chi\). The ratio of the left side to \(r^n\) is arbitrarily small for all sufficiently large \(n\), uniformly for \(r\in[r_0,1]\). The nonzero phase distances \(1-\cos\vartheta_n\) form a finite set bounded away from zero at fixed \(d\). The finitely many remaining inequalities follow from (17) by continuity after increasing \(r_0\).

Define the real Haar-field coefficient

\[
f_n(r)=\operatorname{Re}\bigl[(r\omega)^n+v_n(r\omega)\bigr].
\tag{20}
\]

Equation (19) proves

\[
f_n(r)\le r^n\qquad(d\nmid n).
\tag{21}
\]

For \(d\mid n\), retain the entire source coefficient:

\[
f_n(r)=r^n+\operatorname{Re}v_n(r\omega).
\tag{22}
\]

The retained divisible-mode potential, including the scalar constant, is exactly

\[
2c_0(\omega)+
2\sum_{d\mid n}\frac{v_n(\omega)}n\cos(n\phi)
=\frac1d\log K_d(e^{id\phi}).
\tag{23}
\]

At the attractive real point its real maximum occurs at \(\phi=0\) modulo \(2\pi/d\). The strict maximum and even quadratic expansion used in [the complex polygon saddle](double-scalar-polygon-complex-saddle.md) preserve

\[
\frac1d\operatorname{Re}\log K_d(e^{id\phi})
\le\frac1d\operatorname{Re}\log K_d(1)=2\sigma_d
\tag{24}
\]

on a sufficiently small fixed complex neighborhood at this fixed \(d\). Thus the entire divisible-mode pair action is bounded by \(\sigma_dN(N-1)\). Replacing \(r\omega\) by \(\omega\) in its regular source costs \(O((1-r)N^2)\) by (18). This uses the whole physical potential, including any negative real Fourier coefficients; no termwise positive-part replacement is needed.

Restore the exact vector Haar measure in the original closed period. On the unit root torus, the original collective statistic lies in \([0,1]\), so either original binomial filter has modulus at most one. Taking the absolute value only at this stage and using (21)–(24) gives

\[
|\mathcal I_N^{\rm cl}(r\omega;B)|
\le
\exp\!\left[
\sigma_dN^2+C(1-r)N^2+CN
\right]
Z_N(r),
\tag{25}
\]

where

\[
Z_N(r)=
\int_{U(N)}
\exp\!\left[
\sum_{n\ge1}\frac{r^n}{n}|\operatorname{Tr}U^n|^2
\right]dU
=\prod_{j=1}^N(1-r^j)^{-1}.
\tag{26}
\]

The last identity follows from the ordinary Cauchy identity and Haar character orthogonality. All diagonal subtractions omitted from the displayed leading term in (25) cost \(O(N)\): the regular source is absolutely summable, and
\(\sum (r\omega)^n/n=-\log(1-r\omega)\) is bounded at fixed \(\omega\ne1\). The Cartan factor is finite and nonzero on the isolated patch and also costs \(O(N)\).

Since \(1-r^j\ge1-r\), equations (25)–(26) imply

\[
\boxed{
\log|\mathcal I_N^{\rm cl}(r\omega;B)|
\le\sigma_dN^2+
C(1-r)N^2+
CN+N\log\frac1{1-r}.
}
\tag{27}
\]

This is a bound for the entire signed physical period before any normal-order expansion. The original filter has not changed degree or threshold.

## Polynomial continuation lemma

The following elementary lemma transfers an inside estimate to the full small disk.

Let \(F_N\) be holomorphic on \(|h|\le R_N\), where \(R_N=cN^{-b}\) for fixed positive \(b,c\). Suppose, uniformly in the retained physical parameters,

\[
\sup_{|h|\le R_N}|F_N(h)|\le e^{C_0N^2},
\tag{28}
\]

and, for \(\rho_N=R_NN^{-L}\),

\[
\sup_{h\in[\rho_N/4,\rho_N/2]}|F_N(h)|
\le e^{\sigma N^2+O(N\log N)}.
\tag{29}
\]

Here \(\sigma\) is bounded on the parameter set, and \(L>0\) is fixed. Then

\[
\boxed{
\sup_{|h|\le\rho_N}|F_N(h)|
\le e^{\sigma N^2+O(N^2/\log N)}.
}
\tag{30}
\]

For proof, truncate the Taylor series at

\[
M_N=\left\lceil A\frac{N^2}{\log N}\right\rceil,
\qquad P_N(h)=\sum_{j=0}^{M_N}[h^j]F_N(h)\,h^j.
\tag{31}
\]

Cauchy's coefficient bound from the larger disk gives

\[
\sup_{|h|\le\rho_N}|F_N(h)-P_N(h)|
\le
\frac{e^{C_0N^2}N^{-L(M_N+1)}}{1-N^{-L}}.
\tag{32}
\]

Choose the fixed \(A\) so that \(AL>C_0-\inf\sigma+2\). The right side of (32) is then at most \(e^{(\sigma-1)N^2}\) for large \(N\).

For a polynomial \(P\) of degree at most \(M\), the elementary Chebyshev expansion after the affine change \(x=8h/\rho_N-3\) proves

\[
\sup_{|h|\le\rho_N}|P(h)|
\le2(M+1)23^M
\sup_{h\in[\rho_N/4,\rho_N/2]}|P(h)|.
\tag{33}
\]

Indeed, the interval maps to \([-1,1]\), each complex Chebyshev coefficient has modulus at most twice the interval supremum, and \(|x|\le11\) on the disk implies \(|T_j(x)|\le23^j\). Equations (29), (32), and (33) prove (30), because \(M_N=O(N^2/\log N)=o(N^2)\).

This lemma does not infer arbitrary analytic continuation from pointwise positivity. Its essential second input is the coarse full-disk bound (28), with quadratic exponential cost, and the polynomial separation between the two disk radii.

## Application to all required normal order

For the physical current, \(J_N[B]\) is holomorphic after the exact pole of order at most \(m\) has been cleared. The [coarse full-disk theorem](double-scalar-cyclotomic-coarse-disk-33.md) supplies (28) on \(R_N=c/N\), in fact uniformly over the allowed cyclotomic orders on a common physical annulus. At fixed \(d\), its mechanism is the exact one-sided Hall representation on nested tori of fixed total logarithmic spread:

\[
z_i=
\exp\!\left[\frac{\rho(N+1-2i)}{2N}\right]e^{i\theta_i}.
\tag{34}
\]

With \(c>0\) sufficiently small, all one-sided denominators stay off these tori for \(|h|\le c/N\). For a separation \(j-i=k\), their reciprocal costs at most \(CN/k\), so

\[
\log|W_\lambda|
\le\sum_{k=1}^{N-1}(N-k)\log(CN/k)
\le CN^2.
\tag{35}
\]

The complete source on this fixed annulus costs \(e^{CN^2}\); the original filter with \(K_N=O(N^2)\) does as well. The cleared scalar factor \(h^m/[N]_\lambda!\) costs at most \(e^{O(N\log N)}\) at fixed \(d\). These estimates give (28) for \(F_N=J_N[B]\). They retain the entire original-root integral and do not expose or discard any normal-order population.

On the real interval in (29), \(1-r\asymp h\) for fixed \(d\). Equation (27) supplies (29), since \(h^m\le1\). Applying the continuation lemma proves (5).

Finally, the exact scalar residue is

\[
\operatorname*{Res}_{t=t_0}
t^{-k}\mathcal I_N^{\rm cl}(t;B)\frac{dt}{t}
=-\frac{t_0^{-k}}d
[h^{m-1}]
J_N[B](h)(1-h)^{-k/d-1}.
\tag{36}
\]

For \(|k|\le C_1N^2\), the last analytic weight has modulus at most \(e^{CN^2\rho_N}\) on \(|h|=\rho_N\). Cauchy extraction through order \(m-1\le N\) costs \(\rho_N^{-(m-1)}=e^{O(N\log N)}\). Both are absorbed by the error in (5), proving (6). Every coefficient required by the actual signed residue is included.

## Other fixed cyclotomic order

The proof uses the cubic or quartic condition only in (17). For any fixed primitive root \(\omega\) of order \(d\), it instead suffices that

\[
\boxed{
\sup_{\substack{n\ge1\\d\nmid n}}
\left[
c_n+
b_n\frac{\cos\vartheta_n}{1-\cos\vartheta_n}
\right]<1.
}
\tag{37}
\]

Exponential decay makes this a finite effective condition with a strict margin. A convenient sufficient inequality is

\[
\frac{\mathfrak b}{2}
+\frac{ap}{1-q}
\frac{\max(\cos(2\pi/d),0)}
{1-\cos(2\pi/d)}
<1,
\tag{38}
\]

because \(0<b_n\le ap/(1-q)\). Every prescribed finite range \(3\le d\le D\) satisfies (38) when the physical nome \(p\) is chosen sufficiently small, \(u>2\) is fixed, and \(q\) is sufficiently small subject to (1).

Condition (38) is not uniform over all \(d\le N\) at fixed physical parameters. For primitive phases approaching one, its phase denominator is of order \(d^{-2}\), while \(b_1\) remains fixed and positive. The scalar Haar majorant used here therefore leaves a possible nonresonant attractive excess in that regime. No bound for those remaining high orders, same-wall companion currents, or the full scalar contour incidence is asserted by this theorem.
