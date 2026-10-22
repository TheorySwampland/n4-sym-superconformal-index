# Logarithmic Fredholm realization and lower infinity collar

Date: 2026-10-22. The actual lower-lip-anchored all-nilpotent branch is an explicitly marked continuation of a scalar logarithmic Fredholm determinant. Its imaginary monodromy parameter gives a positive operator on the negative real boundary. A direct Fredholm-series estimate proves that this branch has no contact in

$$
\boxed{\operatorname{Im}m<0,\qquad |m-1|\ge8.}
\tag{1}
$$

The same power series does not describe the upper infinity approach on the marked principal domain. That approach has a nontrivial braid continuation, described below. In particular (1) is a lower collar, not a two-sided infinity theorem.

## Actual marking and scalar parameter

Use the actual matrices and old infinity stem from the [Painlevé contact construction](complex-gap-actual-pvi-contact.md):

$$
A=M_0=\begin{pmatrix}1&\varepsilon\\0&1\end{pmatrix},\quad
B=M_1=\begin{pmatrix}1&0\\\varepsilon&1\end{pmatrix},\quad
C=M_m=BA^{-1}B^{-1},\quad D=M_\infty^{\rm old}=C^{-1},
$$

where \(\varepsilon=\pm1\), and the old peripheral relation is

$$
ACBD=I.
\tag{2}
$$

Distinguish the spectral variable \(x\) from the moving modulus \(m\). Make the fixed spectral Möbius change

$$
z=\frac1{1-x},\qquad t=\frac1{1-m}.
\tag{3}
$$

Its pole assignment is

$$
(x=\infty,m,0,1)\longmapsto(z=0,t,1,\infty).
$$

For real \(m<0\), these are the real source poles \(0<t<1\). The map preserves the upper and lower half-planes. In the old peripheral words \((a,c,b,d)\), the conventional scalar generators are

$$
n_0=d,\qquad n_t=c,\qquad n_1=a,\qquad
n_\infty=d^{-1}bd.
\tag{4}
$$

The last stem change is the peripheral Hurwitz move

$$
(b,d)\longmapsto(d,d^{-1}bd),
$$

followed by the cyclic boundary reset from \((a,c,d,d^{-1}bd)\) to \((d^{-1}bd,a,c,d)\). Thus (4) retains the finite paths transported by (3) and gives the conventional relation \(n_\infty n_1n_tn_0=1\). At the actual matrices,

$$
\boxed{
(N_0,N_t,N_1,N_\infty)
=(C^{-1},C,A,CBC^{-1})=(C^{-1},C,A,A^{-1}).
}
\tag{5}
$$

Consequently

$$
\operatorname{tr}(N_0N_t)=2,\qquad
\operatorname{tr}(N_1N_t)=3,\qquad
\operatorname{tr}(N_0N_1)=1.
\tag{6}
$$

All local traces are \(+2\), every local matrix is nonidentity, and the representation is irreducible. The canonical matrix residue eigenvalues remain zero. Scalar exponent differences must not replace those matrix eigenvalues.

The continuous hypergeometric determinant of [Lisovyy, §3 and §6](https://arxiv.org/pdf/0910.1914) has parameters

$$
(z_0,z'_0,w_0,w'_0)=(\nu,\nu,-\nu,-\nu),\qquad
\nu=i\gamma,\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}\pi.
\tag{7}
$$

Here subscripts distinguish the kernel parameters from the spectral coordinate. Its matrix exponents are all zero, and its pair traces are exactly (6): the composite exponent at \(0,t\) is zero and the composite exponent at \(1,t\) is \(2\nu\). In particular

$$
2\cos(2\pi\nu)=3,\qquad
\frac{\sin^2(\pi\nu)}{\pi^2}=-\kappa,
\qquad \kappa=\frac1{4\pi^2}.
\tag{8}
$$

This is a degenerate kernel specialization, rather than a direct application of the paper's strict initial parameter inequalities. It is obtained by taking the zero-exponent limit of its kernel and monodromy formulas. The resulting kernel is trace class for \(0<t<1\), and its invertible Riemann–Hilbert problem supplies the zero-exponent canonical realization. Irreducibility and the nonidentity local matrices in (5) retain the logarithmic, nonzero nilpotent local data in this limit. The general determinant construction and its scalar specialization are also given in [Gavrylenko–Lisovyy, Theorem A and §4.2](https://arxiv.org/pdf/1608.00958).

The actual lower-lip anchor \(m<0-i0\) maps to \(0<t<1-i0\). Continuation into the principal modulus domain therefore takes the scalar branch below \(t=1\). Its target domain is

$$
\mathcal D_t=\mathbb C\setminus(-\infty,1],
\tag{9}
$$

with the indicated lower-bank anchor. The upper bank of \((0,1)\) reached inside (9) need not have the same germ.

The provisional objection based on comparing the literal actual pair triple \((3,3,1)\) with the scalar family is superseded by (3)–(6). A pair-trace comparison is meaningful only after the peripheral marking and pole assignment agree.

## Explicit logarithmic determinant

The hypergeometric functions in this specialization reduce to

$$
A(x)=1,\qquad B(x)=-\log(1-x).
$$

Thus the scalar tau function normalized at \(t=0\) is

$$
\boxed{
D(t)=\det(I+\kappa K_{\log}|_{(0,t)}),\qquad
K_{\log}(x,y)
=\frac{\log(1-x)-\log(1-y)}{y-x}
=\int_0^1\frac{ds}{(1-sx)(1-sy)}.
}
\tag{10}
$$

For real \(0<t<1\), the last expression is a positive Gram kernel, so \(D(t)>0\). With \(x=1-e^{-r}\), its unitary transform has the convolution kernel

$$
\frac{r-s}{2\sinh((r-s)/2)},\qquad
0<r,s< -\log(1-t).
\tag{11}
$$

This positivity concerns the negative real \(m\)-boundary. It does not prove a positive-operator representation throughout (9), where the continuation passes the logarithmic endpoint.

Canonical Riemann–Hilbert uniqueness, with the explicitly matched nilpotent data (5), identifies the actual tau with the marked continuation of (10), up to a nonzero constant. No elementary modulus prefactor occurs. To check this directly, put \(X=\operatorname{tr}(A_mA_0)\), \(\Sigma=m(m-1)\mathcal H_m\). The transformed Hamiltonian satisfies

$$
\mathcal H_t=-\frac{\Sigma'}t+\frac{X}{t-1},\qquad
X=m\Sigma'-\Sigma,\qquad \frac{dt}{dm}=t^2,
$$

and hence \(\mathcal H_t\,dt/dm=\mathcal H_m\). Therefore

$$
\boxed{
\tau_{\rm iso}(m)=cD(t),\qquad
\Sigma(m)=(1-t)\frac{D'(t)}{D(t)}.
}
\tag{12}
$$

Primes on \(D\) mean \(t\)-derivatives; the prime on \(\Sigma\) in the Hamiltonian calculation means an \(m\)-derivative.

## Actual contact determinant

The [nilpotent Schlesinger transform](complex-gap-contact-schlesinger-transform.md) proves directly that the adjacent tau function is

$$
\widehat\tau=c_1\tau_{\rm iso}\sqrt{-\Sigma'}.
\tag{13}
$$

Its explicit rational gauge preserves the marked \(GL_2\) monodromy, shifts the spectra at the actual poles \(0,1\) to \(\{-1,0\}\) and \(\{0,1\}\), and retains the required resonant logarithms. Thus (13) is an exact contact determinant, not a tau-positivity substitute. Its kernel-specific bordered operator has not been identified here.

Writing \(u^2=-\Sigma'\), (12) also gives a formula sufficient for a quantitative collar:

$$
\boxed{
\left(\frac{D(t)u(m)}t\right)^2
=S(t):=DD'-(1-t)DD''+(1-t)(D')^2.
}
\tag{14}
$$

## Explicit small disk estimate

For complex \(|t|<1\), define the operator in (10) on \(L^2(0,1)\) with kernel \(tK_{\log}(tx,ty)\). Its Fredholm expansion and the Cauchy determinant identity give

$$
D(t)=\sum_{n\ge0}\frac{\kappa^n t^{n^2}}{(n!)^2}
\int_{[0,1]^{2n}}
\frac{\Delta(s)^2\Delta(x)^2}
{\prod_{i,j}(1-ts_i x_j)^2}\,d^ns\,d^nx.
\tag{15}
$$

The \(n=1\) term is \(-\kappa\log(1-t)\). Set

$$
D_0(t)=1-\kappa\log(1-t),\qquad E=D-D_0.
$$

For \(|t|\le R=1/4\), put \(a=R/(1-R)^2=4/9\). For every \(n\ge2\), each Vandermonde-square integral is at most \(1/6\), by retaining only its \((x_1-x_2)^2\) factor. Also \(n^2\ge4+5(n-2)\) and \((n!)^2\ge4((n-2)!)^2\). Thus

$$
\boxed{
|E|\le\frac{\kappa^2a^4}{144}e^{\kappa a^5}
<\frac{\kappa^2}{3000}.
}
\tag{16}
$$

The last elementary bound uses \(a^4<1/25\), \(\kappa<1/36\), and \(e^{\kappa a^5}<6/5\).

Cauchy's estimate on the smaller disk \(|t|\le1/8\) now gives

$$
|E|\le\frac{\kappa^2}{3000},\qquad
|E'|\le\frac{\kappa^2}{375},\qquad
|E''|\le\frac{16\kappa^2}{375}.
\tag{17}
$$

On that disk, \(|D_0|+|E|<2\), \(|D_0'|<1\), and \(|D_0''|<1\). The expression (14) evaluated at \(D_0\) is exactly \(\kappa^2/(1-t)\). Expanding its difference at \(D_0+E\) and using (17) gives

$$
\begin{aligned}
\left|S-\frac{\kappa^2}{1-t}\right|
&\le\frac{17}{8}|E|+\frac{17}{4}|E'|
+\frac94|E''|+\frac98|E'|^2\\
&<\frac{\kappa^2}{8}.
\end{aligned}
\tag{18}
$$

Since \(|1-t|\le9/8\), this proves

$$
|S(t)|>\frac{55}{72}\kappa^2>0.
\tag{19}
$$

Furthermore,

$$
|D-1|\le\kappa\log(8/7)+\frac{\kappa^2}{3000}
<\frac1{200},
\tag{20}
$$

so the canonical bundle is trivial there. Equations (14) and (19) exclude contacts in the unbraided small disk. On the actual principal branch, its lower half is reached directly from the lower-bank anchor. This proves (1). The normalized contact coordinate has \(u/t\to\pm\kappa\) in that approach.

## Upper approach requires its braid

To reach the upper small-\(t\) half-disk within (9) from the lower-bank anchor, the continuation goes around \(t=1\). Put \(P=N_1N_t=AC\). The two orientation conventions for the full twist conjugate \(N_t,N_1\) by \(P^{-1}\) or by \(P\). Their finite pair triples are respectively

$$
(3,3,1),\qquad(3,3,-2).
\tag{21}
$$

Both have composite exponent \(\sigma=i\gamma\) in the convention \(\operatorname{tr}(N_0N_t)=2\cos(2\pi\sigma)\). Their local tau behavior is \(t^{-\gamma^2}\) times a normalized general hypergeometric block determinant, rather than the Taylor germ (15). Consequently (12) gives \(u^2\to-\gamma^2\), so this is a promising nonzero limit. A quantitative uniform remainder for that braided determinant, or an independent differential estimate, is still needed to turn it into an explicit upper collar.

The lower disk estimate cannot be analytically reused across the excluded interval as though the braid were trivial. No upper collar, global Pick property, or total interior contact count is asserted by this note.
