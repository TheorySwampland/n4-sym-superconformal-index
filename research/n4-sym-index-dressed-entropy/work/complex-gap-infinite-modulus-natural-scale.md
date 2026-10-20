# Natural spectral scale at infinite modulus

Date: 2026-10-20. The actual short-pair determinant has a holomorphic natural-scale limit at \(m=\infty\). Set

$$
s=\frac1m,\qquad \lambda=\frac hm,\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}{\pi}.
$$

For \(\lambda\) in any compact set,

$$
\boxed{
S_{\rm loc}(m,h)
=\frac{\cos\!\left(\pi\sqrt{\lambda+\frac14}\right)}{\pi}
+O_\lambda(m^{-1}).
}
\tag{1}
$$

The cosine of the square root is entire in \(\lambda\). More strongly, the left side is the restriction of a function holomorphic jointly in \(s\) near zero and in every finite \(\lambda\), not merely an asymptotic expression. Its marked target values are exactly \(0\) and \(\pm i/(2\pi)\).

Consequently every target sequence with \(m\to\infty\) and bounded \(h/m\) approaches one of the discrete slopes

$$
\boxed{
\lambda_*\in
\{n(n+1):n\ge1\}
\ \cup\
\{n(n+1)-\gamma^2\pm i(2n+1)\gamma:n\ge0\}.
}
\tag{2}
$$

Each allowed slope has a unique local necessary curve

$$
h=m\lambda_*+O(1).
\tag{3}
$$

These curves impose the short-pair target value only. The central amplitude and the remaining marked condition must still hold; no existence of a full target is asserted.

## Exact rescaled equation

The [short-interval reduction](complex-gap-infinite-modulus-scale.md) uses

$$
\varepsilon=1+q,\qquad
u=1-\varepsilon t,\qquad
\eta=h\varepsilon^2.
$$

It gives

$$
Y'=\frac{V}{t(1-t)},\qquad
V'=-\frac{\eta Y}
{[2-\varepsilon(t+1)][2-\varepsilon t]}.
\tag{4}
$$

Put

$$
\zeta=\frac1{\sqrt m}=\frac{\varepsilon}{2-\varepsilon},
\qquad
\varepsilon=\frac{2\zeta}{1+\zeta},
\qquad
\lambda=h\zeta^2.
$$

After canceling the common factor \(4/(1+\zeta)^2\), (4) becomes exactly

$$
Y'=\frac{V}{t(1-t)},\qquad
V'=-\frac{\lambda Y}{p_\zeta(t)},
\tag{5}
$$

where

$$
\boxed{
p_\zeta(t)
=(1-\zeta t)(1+\zeta(1-t))
=1+\zeta(1-2t)-\zeta^2t(1-t).
}
\tag{6}
$$

The normalized left column has \(Y(0)=1\), \(V(0)=0\), and

$$
p_\zeta(0)V'(0)=-\lambda.
$$

Its endpoint value is the canonical direct determinant

$$
\mathcal S(\zeta,\lambda)=S_{\rm loc}=V(1).
\tag{7}
$$

Equivalently,

$$
-(p_\zeta V')'
=\lambda\frac{V}{t(1-t)},
\qquad V(0)=0,\quad
p_\zeta(0)V'(0)=-\lambda.
\tag{8}
$$

For \(|\zeta|<1\), the coefficient \(p_\zeta\) has no zero on the closed real interval. No limiting equation has been substituted in (5)–(8).

## Holomorphic dependence and reflection

At each endpoint, the first-order system (5) has a simple pole with a fixed nilpotent residue. The normalized analytic column is holomorphic in \((\zeta,\lambda)\). This follows directly from its Frobenius recursion: the positive-index coefficient equations invert a positive integer minus the adjoint action of that nilpotent residue, and the regular coefficients are holomorphic for \(|\zeta|<1\).

Continue the two endpoint columns only to \(t=1/2\). Ordinary analytic parameter dependence there shows that their determinant is holomorphic in \(\zeta\) and entire in \(\lambda\), locally uniformly in both parameters. This argument avoids assigning a finite value to the logarithmically divergent component at the other endpoint; the determinant and \(V(1)\) remain finite.

The polynomial (6) has the exact symmetry

$$
p_{-\zeta}(t)=p_\zeta(1-t).
\tag{9}
$$

Reflection \(t\mapsto1-t\), followed by the constant matrix
\(\operatorname{diag}(1,-1)\) on \((Y,V)^{\mathsf T}\), maps the system at \(\zeta\) to the system at \(-\zeta\). It exchanges the two canonical \(e_1\)-columns. The exchange reverses the determinant sign, and the constant matrix has determinant \(-1\), so these signs cancel. Therefore

$$
\boxed{\mathcal S(-\zeta,\lambda)=\mathcal S(\zeta,\lambda).}
\tag{10}
$$

There is consequently a holomorphic function \(\mathfrak S(s,\lambda)\) near \(s=0\), entire in each finite \(\lambda\), such that

$$
\mathcal S(\zeta,\lambda)=\mathfrak S(\zeta^2,\lambda).
\tag{11}
$$

For every compact \(K\subset\mathbb C_\lambda\), analyticity gives constants \(r_K,C_K>0\) with

$$
\sup_{\lambda\in K}
|\mathfrak S(s,\lambda)-\mathfrak S(0,\lambda)|
\le C_K|s|,
\qquad |s|<r_K.
\tag{12}
$$

This is an actual remainder estimate with a finite compact-dependent constant. The constant and radius are not evaluated numerically.

## Limiting determinant

At \(\zeta=0\), equation (8) reduces to

$$
V''+\frac{\lambda}{t(1-t)}V=0,\qquad
V(0)=0,\quad V'(0)=-\lambda.
\tag{13}
$$

Choose \(\nu\) satisfying \(\nu(\nu+1)=\lambda\). The normalized solution is

$$
V(t)=-\lambda t\,
{}_2F_1(-\nu,\nu+1;2;t).
\tag{14}
$$

The [hypergeometric value at unity](https://dlmf.nist.gov/15.4.E20) is

$$
{}_2F_1(-\nu,\nu+1;2;1)
=\frac1{\Gamma(\nu+2)\Gamma(1-\nu)}.
$$

The [Gamma reflection identity](https://dlmf.nist.gov/5.5.E3) then gives

$$
V(1)=-\frac{\sin(\pi\nu)}{\pi}
=\frac{\cos\!\left(\pi\sqrt{\lambda+\frac14}\right)}{\pi}.
\tag{15}
$$

Both sides are entire in \(\lambda\), so removable exceptional values follow by continuation. Equation (12) proves (1).

## Exact marked values and candidate curve

Use \(R=D_{\rm r}\), \(C_0=D_{\rm c}\), \(S=D_{\rm s}\), and \(\sigma=2\pi i\). The exact local marking is

$$
S_{\rm loc}=
\begin{cases}
S,&\operatorname{Im}q<0,\\
S+\sigma hC_0R,&\operatorname{Im}q>0.
\end{cases}
\tag{16}
$$

At a higher target,

$$
R^2=C_0^2,\qquad
hC_0^2=-\frac1{4\pi^2},
\qquad
S\in\{0,-\sigma hC_0R\}.
$$

Thus

$$
\boxed{
S_{\rm loc}\in
\left\{0,\frac{i}{2\pi},-\frac{i}{2\pi}\right\}.
}
\tag{17}
$$

The two nonzero values depend on the unsquared sign \(R/C_0=\pm1\). They must not be replaced merely by a modulus condition when identifying a candidate curve.

Let

$$
F(\lambda)=
\frac{\cos\!\left(\pi\sqrt{\lambda+\frac14}\right)}{\pi}.
$$

The solutions of \(F(\lambda)=0\) are \(\lambda=n(n+1)\), \(n\ge0\). The solutions of \(F(\lambda)=\pm i/(2\pi)\), taken together, are

$$
\lambda=n(n+1)-\gamma^2\pm i(2n+1)\gamma,
\qquad n\ge0.
\tag{18}
$$

Every root is simple. Indeed,

$$
F'(\lambda)
=-\frac{\sin\!\left(\pi\sqrt{\lambda+\frac14}\right)}
{2\sqrt{\lambda+\frac14}},
$$

with the usual removable value at \(\lambda=-1/4\); none of the roots in question has a zero numerator.

For each root \(\lambda_*\) and its specified value \(c=F(\lambda_*)\), the implicit-function theorem therefore gives a unique holomorphic curve

$$
\mathfrak S(s,\lambda_*(s))=c,
\qquad
\lambda_*(s)=\lambda_*+O(s).
\tag{19}
$$

On compact \(\lambda\)-sets, these curves exhaust the solutions of (17) for sufficiently small \(s\). To see this, remove small disjoint neighborhoods of the finitely many limiting roots in the compact set. The three functions \(F-c\) have a positive minimum modulus on the remainder, and (12) excludes zeros there. Inside each root neighborhood, local uniqueness gives (19).

The root \(\lambda_*=0\) does not yield a target. For every \(s\), \(\mathfrak S(s,0)=0\) because (5) has \(V\equiv0\). Simplicity at \((s,\lambda)=(0,0)\) implies that its unique local zero curve is exactly \(\lambda=0\), hence \(h=0\), contrary to the central target normalization. This also agrees with the [explicit lower spectral scale](complex-gap-infinite-modulus-scale.md).

Since \(h=m\lambda_*(1/m)\), equation (19) proves (2)–(3).

## Character assignment and remaining condition

In the reference modulus domain, \(\operatorname{Im}m\) has the opposite sign from \(\operatorname{Im}q\). Equations (16)–(17) consequently give:

| Modulus side | Zero determinant value | Nonzero determinant value |
|---|---|---|
| \(\operatorname{Im}m>0\) | \(\chi_1=(3,1,3)\) | \(\chi_2=(3,1,2)\) |
| \(\operatorname{Im}m<0\) | \(\chi_2=(3,1,2)\) | \(\chi_1=(3,1,3)\) |

Accordingly the real slopes \(n(n+1)\) belong to the zero-value class on that side, and the nonreal slopes (18) to the nonzero-value class. This table records a necessary assignment, not sufficiency for a full target.

The additional equation is the physical central amplitude

$$
hC_0(m,h)^2=-\frac1{4\pi^2},
$$

together with the appropriate unsquared matching information. The short-interval limit determines neither the long connecting amplitude nor its growth on the curves (19). The companion [long-interval matching proof](complex-gap-infinite-modulus-long-match.md) supplies that calculation and excludes every curve in (19) as a full target near infinity: its right determinant has a nonzero leading coefficient proportional to \((-m)^\nu\), where \(\nu(\nu+1)=\lambda_*\) and \(\operatorname{Re}\nu\ge0\), while the target requires decay of order \(|m|^{-1/2}\).

Together, the two results exclude every bounded-\(h/m\) target escape. The remaining regime is \(|h/m|\to\infty\), outside the compact-\(\lambda\) remainder estimate.
