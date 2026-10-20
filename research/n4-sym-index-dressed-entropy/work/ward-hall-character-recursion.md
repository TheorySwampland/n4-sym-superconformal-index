# Finite Hall-order recursion for the complete character

The exact affine source identity becomes a finite recursive calculation after choosing the auxiliary Hall parameter \(v=u^K\), with any integer \(K\ge2\). Each coefficient of Hall order \(M>0\) reduces to coefficients of order at most \(\lfloor M/K\rfloor\), and every partition encountered has size at most the original degree plus \(M\). The full grand-fugacity polynomial is retained throughout.

The transfer kernel has one sign for each added bath degree, and its unsigned coefficients are nonnegative integers. For a hook with tail \(b\), the first transfer only uses character shapes of Durfee size at most

$$
K+\left\lfloor\frac{\sqrt{4b+1}-1}{2}\right\rfloor.
\tag{1}
$$

An exact Bernstein resummation also combines the infinite bath with the long first row, leaving one polynomial insertion of degree \(b\). These identities are constructive reductions, not a uniform estimate on their absolute sums. The deductions below await review.

## Finite alphabet and normalization

Write \(X_\mu(\xi;u)=X_\mu(\xi;0,u)\), and let

$$
\mathcal F_u(A)
=\operatorname{Tr}(\Psi_A\mathsf R_\xi(0,u))
=\sum_\lambda X_\lambda(\xi;u)s_\lambda[A].
\tag{2}
$$

For a fixed integer \(K\ge2\), introduce the ordinary finite alphabets

$$
C_K=1+u+\cdots+u^{K-1},
\qquad
Q_K=u+u^2+\cdots+u^{K-1},
\qquad C_K-Q_K=1.
\tag{3}
$$

All alphabet operations are plethystic; in particular
\(p_m[C_K]=(1-u^{Km})/(1-u^m)\). The source transform of [the affine Hall identity](ward-hall-affine-source-domain.md) is now the polynomial alphabet

$$
B=C_KA-Q_K.
$$

Its bath value and reciprocal are explicit:

$$
\mathcal F_{u^K}(-Q_K)
=\prod_{j=1}^{K-1}
\frac{(u^j;u^K)_\infty}{(\xi u^j;u^K)_\infty},
$$
$$
\boxed{
P_K(\xi,u)
:=\frac1{\mathcal F_{u^K}(-Q_K)}
=\prod_{j=1}^{K-1}
\frac{(\xi u^j;u^K)_\infty}{(u^j;u^K)_\infty}
=\prod_{\substack{m\ge1\\K\nmid m}}
\frac{1-\xi u^m}{1-u^m}.
}
\tag{4}
$$

Thus the complete normalized identity is

$$
\boxed{\mathcal F_u(A)=P_K(\xi,u)\mathcal F_{u^K}(C_KA-Q_K).}
\tag{5}
$$

The factor (4) retains both the scalar vacuum quotient and the complete grand quotient. Its constant term in \(u\) is one, and \([u^a]P_K\) is a polynomial in \(\xi\) of degree at most \(a\). Equations (4)–(5) can be read as formal identities in \(u\), at every fixed external symmetric-function degree; no source-contour convergence assumption is needed for that interpretation.

## Signed positive transfer

Let \(\mu\vdash d\), \(\lambda\vdash n\), and use \(*\) for the internal, or Kronecker, product of symmetric functions. Define

$$
\boxed{
T^{(K)}_{\mu\lambda}(u)
=\sum_{\substack{\nu\subseteq\lambda\\|\nu|=d}}
s_{\lambda'/\nu'}[Q_K]\,
(s_\nu*s_\mu)[C_K].
}
\tag{6}
$$

This is zero for \(n<d\). For \(n\ge d\), it is a polynomial in \(u\) with nonnegative integer coefficients, and

$$
\operatorname{ord}_u T^{(K)}_{\mu\lambda}\ge n-d,
\qquad
T^{(K)}_{\mu\lambda}(0)=\delta_{\mu\lambda}.
\tag{7}
$$

For the valuation, every letter of \(Q_K\) has positive \(u\)-degree and \(s_{\lambda'/\nu'}\) has degree \(n-d\). Positivity follows from skew Schur positivity, nonnegative Kronecker coefficients, and the ordinary finite alphabets (3). At \(u=0\), only \(n=d\), \(\nu=\lambda\), and the trivial constituent of \(s_\lambda*s_\mu\) remain.

Expanding first over the bath and then over the product alphabet gives

$$
s_\lambda[C_KA-Q_K]
=\sum_{\nu\subseteq\lambda}
(-1)^{n-|\nu|}
s_{\lambda'/\nu'}[Q_K]s_\nu[C_KA].
$$

The coefficient of \(s_\mu[A]\) in \(s_\nu[C_KA]\) is \((s_\nu*s_\mu)[C_K]\). Consequently (5) becomes

$$
\boxed{
X_\mu(\xi;u)
=P_K(\xi,u)
\sum_{n\ge d}(-1)^{n-d}
\sum_{\lambda\vdash n}
T^{(K)}_{\mu\lambda}(u)
X_\lambda(\xi;u^K).
}
\tag{8}
$$

The alternating sign depends only on the added bath degree \(n-d\), and not on an intermediate shape. Formula (8) retains that sign before any estimate.

## Finite coefficient recursion

Put

$$
x_{\mu,M}(\xi)=[u^M]X_\mu(\xi;u).
$$

Equations (7)–(8) give the finite identity

$$
\boxed{
x_{\mu,M}
=\sum_{n=d}^{d+M}(-1)^{n-d}
\sum_{\lambda\vdash n}
\sum_{r=0}^{\lfloor(M-n+d)/K\rfloor}
x_{\lambda,r}\,
[u^{M-Kr}]\bigl(P_KT^{(K)}_{\mu\lambda}\bigr).
}
\tag{9}
$$

For \(M>0\), every \(r\) on the right is strictly less than \(M\). Thus the complete origin character polynomial supplies the base case, and (9) recursively computes every finite Hall coefficient. The origin base case is given by the signed Bernstein formula in [the complete hook and origin resummation](ward-hook-resummation.md) and the all-shape origin argument in [the character test](ward-character-test.md#full-origin-bound).

The recursion depth is at most \(1+\lfloor\log_K M\rfloor\) before reaching order zero. The degree remains bounded throughout: a transition from \((d,M)\) to \((n,r)\) satisfies

$$
n-d+Kr\le M,
\qquad n+r\le d+M.
$$

Induction therefore keeps every encountered partition size at most the initial \(d+M\). No truncation in \(\xi\) is required. Individual terms may have larger \(\xi\)-degree than the final character, and their cancellation must be retained.

## Explicit doubling step

For \(K=2\), the bath is the single letter \(Q_2=u\), while \(C_2=1+u\). The bath skew polynomial is nonzero precisely when \(\lambda/\nu\) is a vertical strip, and then it equals \(u^{n-d}\). Hence

$$
T^{(2)}_{\mu\lambda}(u)
=u^{n-d}
\sum_{\substack{\nu\vdash d\\\lambda/\nu\text{ vertical}}}
\Theta_{\mu\nu}(u),
\tag{10}
$$

where the remaining polynomial is the explicit restriction-and-induction kernel

$$
\boxed{
\Theta_{\mu\nu}(u)
=(s_\mu*s_\nu)[1+u]
=\sum_{r=0}^d u^r
\sum_{\substack{\alpha\vdash d-r\\\beta\vdash r}}
c^\mu_{\alpha\beta}c^\nu_{\alpha\beta}.
}
\tag{11}
$$

To prove (11), expand \(s_\nu[X+uX]\) by the Littlewood–Richardson coproduct and then multiply its two Schur factors. The constant coefficient of \(\Theta\) is \(\delta_{\mu\nu}\), and its coefficients are symmetric under \(r\leftrightarrow d-r\). The complete doubling prefactor is

$$
P_2(\xi,u)=\frac{(\xi u;u^2)_\infty}{(u;u^2)_\infty}.
$$

## Hook localization

Take the hook source \(A=x-(-y)\), so

$$
s_{(d-b,1^b)}[A]=(x+y)x^{d-b-1}y^b.
$$

The transformed source is the finite superalphabet

$$
B=xC_K-[Q_K+(-y)C_K],
\tag{12}
$$

with \(K\) positive letters and \(2K-1\) negative letters. Define the polynomial

$$
\mathcal T^{(K)}_\lambda(x,y;u)
=\frac{s_\lambda[B]-s_\lambda[-Q_K]}{x+y}.
\tag{13}
$$

The numerator vanishes at \(y=-x\), proving divisibility. The complete hook series is

$$
\boxed{
\frac{\mathcal F_u(x-(-y))-1}{x+y}
=P_K\sum_\lambda
X_\lambda(\xi;u^K)\mathcal T^{(K)}_\lambda(x,y;u).
}
\tag{14}
$$

In particular,

$$
[x^{d-b-1}y^b]\mathcal T^{(K)}_\lambda
=(-1)^{|\lambda|-d}T^{(K)}_{(d-b,1^b),\lambda}.
\tag{15}
$$

There is a useful geometric restriction beyond the finite degree bound in (9). Set \(B_0=xC_K-Q_K\). Exact skew branching gives

$$
[y^j]s_\lambda[B]
=\sum_{\substack{\nu\subseteq\lambda\\|\lambda/\nu|=j}}
s_\nu[B_0]s_{\lambda'/\nu'}[C_K].
\tag{16}
$$

The supersymmetric Schur vanishing rule says that \(s_\nu[B_0]=0\) unless \(\nu_{K+1}\le K-1\). Thus a nonzero coefficient in (16) requires at most \(j\) boxes of \(\lambda\) outside the region \(i\le K\) or \(j\le K-1\). Extraction from the quotient (13) only uses numerator \(y\)-degrees at most \(b\), so a nonzero hook transfer in (15) requires at most \(b\) such boxes.

If the Durfee size of \(\lambda\) is \(R>K\), its Durfee square alone contains \((R-K)(R-K+1)\) boxes outside that region. This proves (1). It localizes the transferred character geometry independently of the long first row, while retaining all allowed bath degrees.

## Column specialization

For \(\mu=(1^d)\), the internal product with the sign representation conjugates the other shape. Formula (6) simplifies to

$$
\boxed{
T^{(K)}_{(1^d),\lambda}(u)
=\sum_{\substack{\nu\subseteq\lambda\\|\nu|=d}}
s_{\lambda'/\nu'}[Q_K]s_{\nu'}[C_K]
=[z^d]s_{\lambda'}[Q_K+zC_K].
}
\tag{17}
$$

There is no Kronecker sum in (17). The alphabet on the right has \(2K-1\) ordinary letters, so only \(\lambda_1\le2K-1\) contributes. This is a finite-width transfer of the complete column trace, together with the Hall-order truncation from (9).

## Long-row Bernstein resummation

Let \(\mathcal L_v\) be the linear functional on symmetric functions defined by
\(\mathcal L_v(s_\lambda)=X_\lambda(\xi;v)\), extended in the Hall-order completion. Write \(\Omega[Z]=\exp(\sum_{m\ge1}p_m[Z]/m)\). The entire signed transfer kernel of a character has the compact form

$$
W_\mu(X;u)=\Omega[-Q_KX]s_\mu[C_KX],
\qquad
X_\mu(\xi;u)=P_K\mathcal L_{u^K}(W_\mu).
\tag{18}
$$

For \(\mu=(a,\tau)\), with \(|\tau|=b\) and \(a\ge\tau_1\), the ordinary Bernstein identity gives

$$
\boxed{
W_{(a,\tau)}(X;u)
=[z^a]\Omega[(zC_K-Q_K)X]\,
s_\tau[C_KX-z^{-1}].
}
\tag{19}
$$

The second factor is one polynomial insertion of degree at most \(b\), including all Bernstein signs. Thus the infinite vertical bath and the long first row have been combined into a single scalar kernel before the finite tail is inserted. For \(K=2\), that kernel is

$$
\Omega[(z+u(z-1))X].
$$

At \(z=1\), the scalar alphabet is exactly one for every \(K\), because \(C_K-Q_K=1\).

There is an equivalent finite differential version. In the Schur polynomial \(s_\tau\), substitute for each power sum the commuting differential operator

$$
p_m\longmapsto
p_m[C_K]\,m\partial_{A_m}-z^{-m}.
$$

Then

$$
\boxed{
X_{(a,\tau)}(\xi;u)
=P_K[z^a]
\left.
s_\tau\!\left[p_m[C_K]\,m\partial_{A_m}-z^{-m}\right]
\mathcal F_{u^K}(A)
\right|_{A_m=p_m[C_K]z^m-p_m[Q_K]}.
}
\tag{20}
$$

The bracket in (20) denotes the stated power-sum substitution, not evaluation on ordinary numerical letters. Its total weighted differential order is at most \(b\). The identity follows by differentiating the Cauchy kernel \(\Omega[AX]\), for which \(m\partial_{A_m}\) inserts \(p_m[X]\).

## Scope

The finite recursion (9), the signed positive kernel (6), the hook localization (1), and the complete Bernstein resummation (19) all preserve the full Ward trace. They bypass the source-domain restriction for coefficientwise computation. They do not establish a degree-uniform norm for the transformed bath sum. Taking absolute values in the bath degree before summing would discard the alternating sign in (8), while separate bounds on the derivatives in (20) can still overcharge the tail. A useful next estimate must control this normalized, completed transform or its finite tail insertion.
