# Fixed rectangular Bethe sector at the balanced regulator

Date: 2026-10-20. For every fixed \(m\ge1\) with \(5\nmid m\), and every fixed integer \(s\), the actual standard Hong--Liu residue with label \((m,n,ms)\), \(N=mn\), is eventually isolated on the balanced approach \(\delta_N=\beta/N^2\). Its quadratic rate is the cubic rate computed in [the basic-sector note](finite-beta-basic-bethe-sector.md). In particular, every member of this family other than \((m,s)=(1,0)\) has strictly negative quadratic rate.

The Jacobian need not have a nonzero constant limit after its elementary normalization: one or two transverse eigenvalues can be exponentially small in \(n\). This note computes their first nonzero term and proves that their total logarithmic cost is \(O(N)\), rather than \(O(N^2)\). The result is uniform as \(N\to\infty\) for each fixed pair \((m,s)\); it does not give constants uniform in growing labels. It excludes \(5\mid m\), general \(r\notin m\mathbb Z\), and nonstandard or continuous Bethe sectors.

The Fourier analysis, arithmetic nonvanishing argument, and resulting estimate below are new deductions awaiting independent review.

## Statement

Keep the physical parameters

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},
$$
$$
\Delta_1=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2=\Delta_3=\tau+\frac25-\frac{i\delta}{4\pi}.
\tag{1}
$$

For fixed \(s\in\mathbb Z\), put

$$
T=\tau+s,\qquad Q=e^{-2\pi i/T},\qquad
\lambda=-\log|Q|>0.
\tag{2}
$$

The grid of the label \((m,n,ms)\) is

$$
u_{j,k}=\bar u+\frac jm+\frac{kT}{n},
\qquad 0\le j<m,\quad 0\le k<n.
\tag{3}
$$

The label \(ms\) can be read modulo \(n\): increasing \(r\) by \(n\) permutes \(j\) in each \(k\)-slice. Consequently, negative fixed representatives \(ms\) describe legitimate standard configurations as well.

Write \(\mathcal I_{m,n,ms}\) for the full isolated residue, including the usual center and Weyl multiplicity. Define

$$
z_m=
\begin{cases}
1,&m\equiv1,4\pmod5,\quad 2\mid m,\\
2,&m\equiv2,3\pmod5,\quad 3\mid m,\\
0,&\text{otherwise}.
\end{cases}
\tag{4}
$$

Then, along \(n\to\infty\),

$$
\boxed{
\log\left|\mathcal I_{m,n,ms}(\beta/N^2)\right|
=N^2\operatorname{Re}\mathcal S_{m,ms}(0)
+\frac{\lambda z_m}{5m^2}N+\log N+O_{m,s}(1).
}
\tag{5}
$$

Here

$$
\mathcal S_{m,ms}(0)
=-\frac{\pi i c_m}{m}
\left(1+\frac{d_m}{mT}\right)^2,
\tag{6}
$$

with the same constants as in the basic-sector note:

| \(m\bmod5\) | \(c_m\) | \(d_m\) |
| --- | --- | --- |
| \(1\) | \(1/5\) | \(2/5\) |
| \(2\) | \(-3/5\) | \(-1/5\) |
| \(3\) | \(3/5\) | \(1/5\) |
| \(4\) | \(-1/5\) | \(-2/5\) |

The \(O(N)\) term in (5) is a genuine Jacobian enhancement. For example, \(m=3,s=0\) gives \(\lambda z_m/(5m^2)=\pi\sqrt{15}/9\), while \(m=4,s=0\) gives \(\pi\sqrt{15}/32\).

## Exact Jacobian

Use

$$
G(u,d;T)
=-\frac1{2\pi i}
\left[
\frac{\theta_0'(u+d;T)}{\theta_0(u+d;T)}
+\frac{\theta_0'(-u+d;T)}{\theta_0(-u+d;T)}
\right].
\tag{7}
$$

The theta nome is unchanged by replacing \(\tau\) with \(T=\tau+s\). Integer shifts of a chemical potential also leave \(G\) unchanged, and \(G(u,d+T;T)=G(u,d;T)+2\). Hence the full three-flavor kernel is exactly

$$
f_\delta(u)=\sum_{a=1}^3G(u,\Delta_a;\tau)
=4+G(u,h_1;T)+2G(u,h_2;T),
\tag{8}
$$
$$
h_1=\frac15+\frac{i\delta}{2\pi},\qquad
h_2=\frac25-\frac{i\delta}{4\pi},\qquad h_1+2h_2=1.
\tag{9}
$$

No flavor source has been truncated.

Let

$$
\widehat f_{b,c}^{(n)}
=\frac1{mn}\sum_{j=0}^{m-1}\sum_{k=0}^{n-1}
f_\delta\!\left(\frac jm+\frac{kT}{n}\right)
e^{-2\pi i(bj/m+ck/n)},
\tag{10}
$$
$$
b_N=\widehat f_{0,0}^{(n)}-1,\qquad
E_{b,c}^{(n)}=b_N-\widehat f_{b,c}^{(n)}.
\tag{11}
$$

The exact Fourier diagonalization yields

$$
H_N=N^N b_N^{N-1}\mathcal D_N,\qquad
\mathcal D_N=
\prod_{\substack{0\le b<m,\ 0\le c<n\\(b,c)\ne(0,0)}}
\frac{E_{b,c}^{(n)}}{b_N}.
\tag{12}
$$

The finite Jacobian factorization and Fourier reduction are the exact identities of [Mamroud, Appendix B.2](https://arxiv.org/abs/2212.11925), and [Aharony--Benini--Mamroud--Milan, Appendix B.3](https://arxiv.org/abs/2104.13932). The product-group Fourier characters in (10) are valid for (3). A general \(r\) produces a twisted group law and requires different characters.

## Continuous Fourier coefficient

Put \(\omega=e^{2\pi i/m}\) and define

$$
F_{b,c}(\delta)
=\frac1m\sum_{j=0}^{m-1}\omega^{-bj}
\int_0^1 f_\delta(j/m+tT)e^{-2\pi ict}\,dt,
\qquad c\in\mathbb Z.
\tag{13}
$$

For \(5\nmid m\), every integration circle stays a positive distance from the chiral poles at \(\delta=0\). The same holds on some neighborhood \(|\delta|<\delta_*(m,s)\). Consequently, the Fourier series and the alias identity

$$
\widehat f_{b,c}^{(n)}
=\sum_{\ell\in\mathbb Z}F_{b,c+\ell n}
\tag{14}
$$

converge absolutely there, with an exponential Fourier bound.

For \(j=0,\ldots,m-1\), define

$$
M_j=-1+
\mathbf1_{\{m/5<j<4m/5\}}
+2\mathbf1_{\{2m/5<j<3m/5\}},
\qquad
\sigma_m=\sum_jM_j.
\tag{15}
$$

There is no endpoint ambiguity because \(5\nmid m\). Explicitly,

$$
\sigma_m=
\begin{cases}
-1,&m\equiv1,3\pmod5,\\
+1,&m\equiv2,4\pmod5.
\end{cases}
\tag{16}
$$

The zero-frequency coefficient is

$$
F_{b,0}(\delta)
=\mathbf1_{\{b=0\}}
+\frac1{mT}\sum_jM_j\omega^{-bj}.
\tag{17}
$$

It is independent of \(\delta\) on this neighborhood.

For a nonzero residue modulo \(5m\), use its representative in \(\{1,\ldots,5m-1\}\), and set

$$
A_{1j}=[-m-5j]_{5m},\quad B_{1j}=[m-5j]_{5m},\quad
A_{2j}=[-2m-5j]_{5m},\quad B_{2j}=[2m-5j]_{5m}.
\tag{18}
$$

For \(c\ge1\), put

$$
v_c=\exp\!\left(-\frac{2\pi i c}{5mT}\right),\qquad
\eta_c=\exp\!\left(\frac{\delta c}{2T}\right).
\tag{19}
$$

Then the exact coefficient is

$$
F_{b,c}(\delta)
=\frac{P_b(v_c,\eta_c)}
{mT(1-Q^c)},
\tag{20}
$$
$$
P_b(v,\eta)=
\sum_{j=0}^{m-1}\omega^{-bj}
\left[
\eta^{-2}v^{A_{1j}}-\eta^2v^{B_{1j}}
+2\eta v^{A_{2j}}-2\eta^{-1}v^{B_{2j}}
\right].
\tag{21}
$$

Evenness of \(f_\delta\) gives \(F_{b,-c}=F_{-b,c}\), with the first index understood modulo \(m\).

To derive (17)--(21), apply the theta modular identity with dual period \(-1/T\). If \(L(v)=(2\pi i)^{-1}\theta_0'(v)/\theta_0(v)\), then the mean of \(L(t+a(-1/T))\) is \(-\lfloor a\rfloor\) for real nonintegral \(a\). Its positive and negative Fourier coefficients in a fundamental strip are respectively

$$
-\frac{Q^{ca}}{1-Q^c},\qquad
\frac{Q^{c(1-a)}}{1-Q^c}.
\tag{22}
$$

More explicitly, with \(T'=-1/T\) the modular identity gives

$$
f_\delta(x+tT)
=1-\frac1T+\frac1T
\left[
G(t-xT',(1-h_1)T';T')
+2G(t-xT',(1-h_2)T';T')
\right].
\tag{22a}
$$

The constant \(1-1/T\) in this identity is exact: the \(\delta\)-dependent polynomial pieces cancel because \(h_1+2h_2=1\). At \(\delta=0\), the two means in the square bracket are respectively \(\mathbf1_{\{1/5<x<4/5\}}\) and \(\mathbf1_{\{2/5<x<3/5\}}\). They are winding integers, obtained from the two means of \(L\), and stay exactly equal to these values under a small complex perturbation of \(h_1,h_2\) that does not cross a pole. This proves (17) throughout the moving chamber, not merely up to \(O(\delta)\). In particular, for \(b\in Z_m\), the equality

$$
F_{0,0}(\delta)-1-F_{b,0}(\delta)=0
\tag{22b}
$$

holds identically on that neighborhood. There is no \(O(\delta_N)\) term competing with the exponentially small aliases in (36).

The remaining Fourier coefficients of \(L\) in (22), together with its quasiperiod \(L(v-1/T)=L(v)-1\), give (18)--(21), including the factors \(\eta_c\).

The four exponent families in (18) occupy four distinct nonzero residue classes modulo \(5\). Within each family, the exponents are distinct. Thus all \(4m\) monomials displayed in (21) have distinct exponents. This simple separation will also prevent cancellation in the first alias term.

## Nonzero longitudinal mode

Equations (14), (17), and (20) imply

$$
b_N=\frac{\sigma_m}{mT}+O(e^{-a n}),
\qquad a=a(m,s)>0,
\tag{23}
$$

at the balanced regulator. In particular \(b_N\ne0\) eventually.

For fixed \(c\ne0\), the normalized limiting eigenfactor is

$$
d_{b,c}=1-\frac{mT}{\sigma_m}F_{b,c}(0).
\tag{24}
$$

These factors are all nonzero. For \(c>0\), a zero would imply

$$
\sigma_m(1-v_c^{5m})-P_b(v_c,1)=0.
\tag{25}
$$

This is a nonzero polynomial with algebraic coefficients: its constant coefficient is \(\sigma_m\ne0\).

At the physical angular parameter, define

$$
D_s=3(10s-1)^2+5.
\tag{26}
$$

Directly,

$$
\frac1T=\frac{30(10s-1)}{D_s}
-i\frac{10\sqrt{15}}{D_s},
$$
$$
v_c=
\exp\!\left(-\frac{4\pi\sqrt{15}\,c}{mD_s}\right)
\exp\!\left(-\frac{12\pi i\,c(10s-1)}{mD_s}\right).
\tag{27}
$$

The second factor is a root of unity. The first is a value of

$$
(-1)^{\,4i\sqrt{15}c/(mD_s)},
\tag{28}
$$

and is transcendental by the Gelfond--Schneider theorem: the base is algebraic and different from \(0,1\), while the exponent is algebraic and irrational. Hence \(v_c\) is transcendental and cannot solve (25).

Moreover \(d_{b,c}=1+O(e^{-a|c|})\). Therefore

$$
\prod_{c=1}^{\infty}\prod_{b=0}^{m-1}d_{b,c}^{\,2}
\tag{29}
$$

converges to a nonzero complex number. The square follows from \(F_{b,-c}=F_{-b,c}\) after multiplying over \(b\). Continuity in \(\delta\), followed by the exponential tail bound, supplies a common nonvanishing neighborhood for all these longitudinal factors.

## Transverse zero mode

For \(b\ne0\), the zero-frequency limit is

$$
d_{b,0}=1-\frac1{\sigma_m}
\sum_jM_j\omega^{-bj}.
\tag{30}
$$

Its zeros can be classified exactly. Let \(m=5q+k\), \(k\in\{1,2,3,4\}\), and \(p=\lfloor2m/5\rfloor\). If \(z^m=1\), \(z\ne1\), write

$$
D_\ell(z)=\sum_{j=-\ell}^{\ell}z^j.
\tag{31}
$$

The interval sums in (15) give

$$
\sum_jM_jz^j=-D_q(z)-2D_p(z).
\tag{32}
$$

Thus a zero is equivalent to

$$
\sigma_m+D_q(z)+2D_p(z)=0.
\tag{33}
$$

Multiplying its left side by \((z-1)z^p\) gives

$$
2z^{2p+1}+z^{p+q+1}
+\sigma_m z^{p+1}-\sigma_m z^p-z^{p-q}-2.
\tag{34}
$$

The following substitutions reduce this expression to a factored Laurent polynomial:

| \(k\) | \(w\) | Relation | Expression (34) |
| --- | --- | --- | --- |
| \(1\) | \(z^q\) | \(z=w^{-5}\) | \(w^{-3}(w-1)^3(w+1)^2\) |
| \(2\) | \(z^{2q+1}\) | \(z=w^5\) | \(w^{-4}(w-1)^3(w^2+w+1)\) |
| \(3\) | \(z^{2q+1}\) | \(z=w^{-5}\) | \(w^{-4}(w-1)^3(w^2+w+1)\) |
| \(4\) | \(z^{q+1}\) | \(z=w^5\) | \(w^{-3}(w-1)^3(w+1)^2\) |

In every row the power defining \(w\) is coprime to \(m\). Therefore \(w=1\) would imply the excluded \(z=1\). The remaining zero set is

$$
Z_m=
\begin{cases}
\{m/2\},&m\equiv1,4\pmod5,\quad 2\mid m,\\
\{m/3,2m/3\},&m\equiv2,3\pmod5,\quad 3\mid m,\\
\varnothing,&\text{otherwise}.
\end{cases}
\tag{35}
$$

In particular \(|Z_m|=z_m\le2\).

These limiting zeros must not be set to zero in the finite-rank Jacobian. For \(b\in Z_m\), the exact alias identity instead gives

$$
E_{b,0}^{(n)}
=\frac2{mT}\sum_{\ell\ge1}
\frac{R_b(v_{\ell n},\eta_{\ell n})}{1-Q^{\ell n}},
\tag{36}
$$
$$
R_b(v,\eta)=
\sum_j\left(1-\cos\frac{2\pi bj}{m}\right)
\left[
\eta^{-2}v^{A_{1j}}-\eta^2v^{B_{1j}}
+2\eta v^{A_{2j}}-2\eta^{-1}v^{B_{2j}}
\right].
\tag{37}
$$

The unique term with exponent \(1\) has coefficient

$$
\begin{array}{c|cccc}
m\bmod5&1&2&3&4\\ \hline
[v]R_b(v,1)&-2&3&-3&2 .
\end{array}
\tag{38}
$$

Here (38) is only asserted when \(b\in Z_m\). For example, in the \(m\equiv2,3\) cases the relevant trigonometric weight is \(1-\cos(2\pi/3)=3/2\); in the even cases it is \(2\).

At \(\delta_N=\beta/(m^2n^2)\), \(\eta_n=1+O(n^{-1})\). Every other monomial in the \(\ell=1\) summand has strictly larger exponent, and every \(\ell\ge2\) term has exponent at least \(2\). It follows that

$$
\boxed{
\frac{E_{b,0}^{(n)}}{b_N}
=
\begin{cases}
4\,Q^{n/(5m)}[1+O(n^{-1})],&z_m=1,\\
6\,Q^{n/(5m)}[1+O(n^{-1})],&z_m=2,
\end{cases}
\quad b\in Z_m.
}
\tag{39}
$$

All powers of \(Q\) here mean the exponential determined by \(\log Q=-2\pi i/T\), without resetting to a principal logarithm. Formula (39) proves actual nonvanishing of the small eigenvalues.

## Determinant and residue

Define the nonzero constant

$$
\mathcal A_{m,s}=
\begin{cases}
1,&z_m=0,\\
4,&z_m=1,\\
36,&z_m=2
\end{cases}
\cdot
\prod_{\substack{1\le b<m\\b\notin Z_m}}d_{b,0}
\cdot
\prod_{c=1}^{\infty}\prod_{b=0}^{m-1}d_{b,c}^{\,2}.
\tag{40}
$$

Comparing the finite alias product with its two ends \(c\) and \(n-c\), using the absolute exponential Fourier bound for the middle, proves

$$
\boxed{
\mathcal D_N(\beta/N^2)
=\mathcal A_{m,s}
Q^{n z_m/(5m)}[1+O_{m,s}(n^{-1})].
}
\tag{41}
$$

For the factors outside \(Z_m\), the difference between the finite product and (40) is exponentially small in \(n\) plus \(O(\delta_N)\). The \(O(n^{-1})\) relative error in (41) comes from the small transverse factors (39). If \(z_m=0\), it can be improved to \(O(N^{-2})\).

The full modular product formula for a fixed standard residue, before discarding its determinant, is [Mamroud, equations (3.7) and (3.10)](https://arxiv.org/abs/2212.11925). For fixed \(m,s\) with \(5\nmid m\), every transformed flavor remains in a fixed open strip as \(\delta\to0\). Its remaining product errors are therefore exponentially small in \(n\), uniformly in a neighborhood of the balanced sequence. The non-Jacobian prefactor has modulus equal to a nonzero fixed constant times \(N[1+O(\delta_N)]\); the known parity factors have unit modulus.

The cubic action varies analytically in this strip, so

$$
N^2\bigl[\mathcal S_{m,ms}(\delta_N)-\mathcal S_{m,ms}(0)\bigr]=O(1).
\tag{42}
$$

Combining that exact modular formula with (41) proves (5). In particular,

$$
\lim_{\substack{N\to\infty\\m\mid N}}
\frac1{N^2}\log
\left|\mathcal I_{m,N/m,ms}(\beta/N^2)\right|
=\operatorname{Re}\mathcal S_{m,ms}(0).
\tag{43}
$$

All eigenfactors and all residue prefactors are nonzero for sufficiently large \(N\), which is the asserted eventual isolation.

The sign comparison in the basic-sector note then proves strict negativity for every fixed pair in this family except \((1,0)\). Consequently, any fixed finite collection of these complementary sectors is exponentially smaller than the basic sector. Equation (43) does not justify a sum over \(m\) or \(s\) growing with \(N\), and does not control the omitted standard or nonstandard sectors.

## Numerical check

As a check of the small-mode coefficient, the exact theta logarithmic derivatives in (7)--(11) were evaluated at 80-digit precision for \((m,b)=(3,1)\) and \((4,2)\), \(n=8,16,32\), with the physical \(\delta_N\). The ratio of \(E_{b,0}^{(n)}\) to its leading term \(2C_b(mT)^{-1}Q^{n/(5m)}\), where \(C_b\) is (38), was:

| \(m\) | \(n=8\) | \(n=16\) | \(n=32\) |
| --- | --- | --- | --- |
| \(3\) | \(1.02096882+0.02784951i\) | \(1.01052395+0.01377974i\) | \(1.00527157+0.00685374i\) |
| \(4\) | \(1.02356161+0.03141217i\) | \(1.01183398+0.01552256i\) | \(1.00592918+0.00771553i\) |

This check is consistent with the proved \(O(n^{-1})\) relative error. It is not the nonvanishing argument, which is given by the Fourier expansion and the unique first exponent in (36)--(39).
