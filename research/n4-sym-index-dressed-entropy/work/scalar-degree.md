# Scalar numerator degree and tail

This batch establishes an obstruction to bounding the scalar numerator degree by \(O(N^2)+O(H)\), even at zero transverse spin. It also establishes a subexponential bound near the extreme high-degree end of that numerator. Neither result determines the local coefficient envelope at scalar charge \(O(N^2)\).

The exact scalar module factorization from [scalar-module.md](scalar-module.md) is

\[
F_{N,\beta}(x)
=\sum_{a_1\geq0}c_N(a_1,\beta)x^{a_1}
=\frac{P_{N,\beta}(x)}{D_N(x)},
\qquad D_N(x)=\prod_{r=2}^N(1-x^r).
\]

Here \(P_{N,\beta}\) is an integral polynomial. The new degree statements and tail bound below are deductions from this factorization and harmonic multiplicity theory; they remain subject to the research unit's usual subsequent review.

## Exact edge obstruction

Set \(x_2=x_3=0\), and write \(y=p\). The letter function becomes the half-index function

\[
f=\frac{x-p}{1-p}.
\]

The exact Macdonald formula of [Hatsuda, equation (37)](https://arxiv.org/html/2503.03952v1#S2.SS2), followed by removal of the abelian factor, gives

\[
\mathcal I_{SU(N)}(x,0,0,p)
=\frac{(x;p)_\infty}
{(x;x)_N(x^Np;p)_\infty}.
\]

Thus the normalized numerator series on this edge is

\[
\sum_{d\geq0}P_{N,(0,0,d)}(x)p^d
=\frac{(xp;p)_\infty}{(x^Np;p)_\infty}.
\]

Every term of \(p\)-degree \(d\) has \(x\)-degree at most \(Nd\). The unique term attaining that degree takes \(d\) copies of the denominator mode \(x^Np\) and the constant numerator term. Consequently

\[
\deg P_{N,(0,0,d)}=Nd,\qquad
[x^{Nd}]P_{N,(0,0,d)}=1.
\]

For \(d\sim N^2\), the actual degree is \(\Theta(N^3)\). This is not an entropy counterexample: [coefficient.md](coefficient.md) proves zero \(N^2\) exponential rate on the corresponding support facet.

## Sharp degree at balanced charge

Write \(u=x_2\), \(v=x_3\), and temporarily keep \(p,q\) as separate formal letters, imposing \(q=xuv/p\) after recording their charges. There is an exact splitting

\[
f=x+(1-x)\widetilde g,\qquad
\widetilde g=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]

Each residual letter can be represented as

\[
x^\delta u^e v^f p^r q^s,\qquad
\delta\in\{0,1\},\quad e,f,r,s\geq0,
\quad e+f+r+s\geq1.
\]

It is harmless to retain cancelling positive and negative species separately. The positive transverse grading is \(h=e+f+r+s\). After imposing \(q=xuv/p\), the letter has intrinsic scalar degree \(\delta+s\).

For fixed \(\beta=(b,c,d)\), put \(K=b+c+d\). A Fock monomial with \(m\) residual letters satisfies

\[
m\leq K,\qquad
S:=\sum s\leq\min(b,c),\qquad
s_{\rm intrinsic}\leq m+S.
\]

Its covariant harmonic degree is at most \((N-1)m\). This sharpens the earlier bound to

\[
\boxed{\deg P_{N,(b,c,d)}
\leq N(b+c+d)+\min(b,c).}
\]

For balanced charge \(\beta=(b,b,d)\), with \(b\geq0\) and \(d\geq-b\), this bound is attained:

\[
\boxed{
M:=\deg P_{N,(b,b,d)}=N(2b+d)+b,
\qquad [x^M]P_{N,(b,b,d)}=1.}
\]

To attain the upper bound, one must have \(m=K=2b+d\), \(S=b\), and \(\delta=1\) for every letter. These conditions force the unique occupation pattern consisting of \(b+d\) bosonic \(xp\) letters and \(b\) bosonic \(xq\) letters. Their representation is

\[
\operatorname{Sym}^{b+d}\mathfrak{sl}_N
\otimes\operatorname{Sym}^{b}\mathfrak{sl}_N.
\]

Let \(\theta\) be the highest root. This representation contains \(V_{K\theta}\) exactly once; all its other highest weights are strictly lower in dominance order.

The needed harmonic multiplicity formula is [Hesselink, *Characters of the Nullcone*, Theorem](https://pure.rug.nl/ws/portalfiles/portal/3431452/1980MathAnnHesselink.pdf):

\[
B_\lambda(x)=
\sum_{w\in W}(-1)^{\ell(w)}
\mathcal P_x(w(\lambda+\rho)-\rho),
\qquad
\prod_{\alpha>0}(1-xe^\alpha)^{-1}
=\sum_\nu \mathcal P_x(\nu)e^\nu.
\]

For a dominant root-lattice weight \(\lambda\), \(B_\lambda\) is monic of degree \(\operatorname{ht}\lambda\). The identity Weyl term has a unique maximal-degree partition into simple roots; every other Weyl term has strictly smaller height. Since \(\operatorname{ht}\theta=N-1\), the unique maximal harmonic contribution is \(x^{K(N-1)}\), proving the stated degree and leading coefficient.

In particular, on the geometric plateau's transverse scaling \((b,b,d)=(3N^2,3N^2,0)\),

\[
\deg P_{N,(3N^2,3N^2,0)}
=6N^3+3N^2.
\]

Thus zero transverse spin does not restore an \(O(N^2)\) polynomial support bound.

## Extreme tail theorem

The large support endpoint is non-entropic in a quantified sense. Let \(\beta=(b,b,d)\), \(K=2b+d\), and \(M=NK+b\) as above. There is a universal constant \(C\) such that, for \(N\geq2\) and \(0\leq D\leq N^3\),

\[
\log\left(
1+\sum_{\substack{j\geq0\\j\geq M-D}}
|[x^j]P_{N,\beta}(x)|
\right)
\leq
C\left(N\log(N+1)+\log(K+1)+\sqrt{ND}\right).
\]

In particular, if \(K=O(N^2)\) and \(D=o(N^3)\), the numerator coefficients within distance \(D\) of the maximum degree have zero \(N^2\) exponential rate. The same conclusion holds whenever \(\log(K+1)=o(N^2)\).

### Harmonic deficit

For \(0<z<1\), reverse the harmonic polynomial around its degree. Hesselink's formula implies

\[
z^{\operatorname{ht}\lambda}B_\lambda(z^{-1})
\leq N!\,\mathcal K_N(z),
\qquad
\mathcal K_N(z)=
\prod_{\ell=2}^{N-1}(1-z^{\ell-1})^{-(N-\ell)}.
\]

Indeed, in the Weyl term with \(\nu=w(\lambda+\rho)-\rho\), the height shift
\(\operatorname{ht}\lambda-\operatorname{ht}\nu\) is nonnegative. For a positive-root partition of \(\nu\), the reversed exponent equals that shift plus

\[
\sum_{\alpha>0}(\operatorname{ht}\alpha-1)n_\alpha.
\]

After choosing all nonsimple-root multiplicities, the simple-root multiplicities are uniquely determined. Dropping the requirement that the latter be nonnegative bounds the term by \(\mathcal K_N\). There are \(N!\) Weyl terms, and type \(A_{N-1}\) has \(N-\ell\) positive roots of height \(\ell\).

For \(z=e^{-\tau}\), \(0<\tau\leq1\),

\[
\log\mathcal K_N(e^{-\tau})\leq C N/\tau.
\]

### Fock deficit

Use the linear charge functional

\[
L(a_2,a_3,a_4)
=N(a_2+a_3+a_4)+\frac{a_2+a_3}{2}.
\]

At the balanced charge it equals \(M\). For an adjoint weight \(\mu\), define
\(\Delta=N-1-\operatorname{ht}\mu\). Its multiplicity is at most \(\Delta+1\). A residual letter \(x^\delta u^e v^f p^r q^s\) with transverse degree \(h=e+f+r+s\) has deficit

\[
L(\text{charge})-(\delta+s)-\operatorname{ht}\mu
=N(h-1)+1-\delta+\frac{e+f}{2}+\Delta.
\]

Every deficit is nonnegative. The only zero-deficit modes are the highest adjoint-weight components of \(xp\) and \(xq\). Each can occur at most \(K\) times at fixed transverse charge; their total contribution is bounded by \((K+1)^2\).

Drop parity before making estimates. Replacing every exterior factor by the corresponding bosonic geometric factor increases each weight multiplicity. The remaining \(h=1\) modes have half-integral positive deficit and at most \(C(n+1)\) modes at deficit \(n/2\). Their partition product has logarithm \(O(\tau^{-2})\).

For \(h\geq2\), the mode count is at most \(C(h+1)(\Delta+1)\), while the deficit is at least \(N(h-1)+\Delta\). Hence their logarithmic partition bound is at most

\[
C\sum_{m\geq1}
\frac{e^{-m\tau N}}
{m(1-e^{-m\tau N})^2(1-e^{-m\tau})^2}
\leq C\tau^{-2}
\qquad(\tau N\geq1).
\]

These estimates deliberately discard transverse charge constraints except for the two zero-deficit modes.

To combine this weight estimate with harmonic multiplicities, decompose a positive Fock representation at intrinsic scalar degree \(s\) as \(W_s=\bigoplus_\lambda m_{s,\lambda}V_\lambda\). Highest-weight multiplicity is bounded by the corresponding weight multiplicity, giving

\[
\sum_\lambda m_{s,\lambda}
z^{M-s-\operatorname{ht}\lambda}
\leq
\sum_\mu \dim(W_s)_\mu
z^{M-s-\operatorname{ht}\mu}.
\]

One can use the dual representations where required by the invariant pairing; adjoint tensor constructions are self-dual and the height bound is unchanged. Combining with the reversed harmonic estimate gives

\[
\sum_j|[x^j]P_{N,\beta}|e^{-\tau(M-j)}
\leq (K+1)^2N!\,
\exp(C\tau^{-2}+CN/\tau),
\qquad 0<\tau\leq1,\quad\tau N\geq1.
\]

For the tail of width \(D\), multiply by \(e^{\tau D}\). If \(D\leq N\), choose \(\tau=1\). If \(N\leq D\leq N^3\), choose \(\tau=\sqrt{N/D}\). Then

\[
\tau D=N/\tau=\sqrt{ND},
\qquad \tau^{-2}=D/N\leq\sqrt{ND},
\]

which proves the theorem.

### Scope

The theorem concerns a strip close to the \(O(N^3)\) outer endpoint. It does not show that every coefficient at scalar degree larger than \(O(N^2)\) is subexponential. A degree that differs from the endpoint by a fixed positive fraction of \(N^3\) is outside the vanishing-rate conclusion. Convolution with \(D_N^{-1}\) also requires separate analysis before translating a numerator statement into the original coefficient envelope.

## Derivative tower factor

The exact edge ratio suggests

\[
\mathcal T_N(x;p,q)=
\operatorname{PE}\left[
(x^N-x)\left(\frac p{1-p}+\frac q{1-q}\right)
\right]
=
\frac{(xp;p)_\infty(xq;q)_\infty}
{(x^Np;p)_\infty(x^Nq;q)_\infty}.
\]

It reproduces each half-index edge and the unique maximal-degree monomial of the balanced numerator. Both \(\mathcal T_N\) and its inverse have uniformly subexponential absolute coefficient mass. In the physical grading \(j(x)=2,\ j(p)=j(q)=3\), for all \(N\geq2\),

\[
\sum_{j(a)\leq J}|[\text{monomial }a]\mathcal T_N^{\pm1}|
\leq \exp[O(\sqrt J)].
\]

A proof majorizes all four product factors by a fixed power of
\(\prod_{m\geq1}(1-r^{2+3m})^{-1}\), using \(r^{2N+3m}\leq r^{2+3m}\). Its logarithm is \(O((1-r)^{-1})\), and coefficient optimization gives the stated bound. Identifying \(q=xuv/p\) can only decrease the absolute coefficient mass after grouping equal monomials.

One may define a residual numerator by dividing by \(\mathcal T_N\), but this is a formal normalization until an improved estimate on the residual is established. The factor is not local at the intensive-charge scale. For example, \(O(N)\) copies of the mode \(x^Np\) carry scalar charge \(O(N^2)\) with transverse charge only \(O(N)\); the factor can therefore transport scalar charge by a finite intensive amount at subexponential cost. Its inverse is signed. These facts prevent concluding that multiplication or division preserves the prescribed local envelope.

A broader normalization \(\operatorname{PE}[(x-x^N)\widetilde g]\) matches every one-letter covariant contribution because \(B_{\rm adj}=x+\cdots+x^{N-1}\). Its two signs also have uniform \(\exp[O(J^{2/3})]\) absolute mass bounds. However it can introduce large-degree tails on positive-scalar faces where the original numerator already has a better degree bound, so it is not automatically a useful residual definition.

Even the derivative-only normalization leaves a degree growing with rank at the first mixed transverse charge. Define \(\mathcal R_N=P_N/\mathcal T_N\), coefficientwise in the transverse variables. An exact calculation gives

\[
\mathcal R_{N,(1,1,0)}(x)
=1-x^{N-1}-x^N-2x^{N+1}+x^{2N-1}+2x^{2N}.
\]

Its degree is \(2N\), with leading coefficient two. For a derivation, write \(B_{\rm ad}\) and \(B_{\rm ad\otimes ad}\) for the corresponding harmonic numerators. Extracting the \(up\) coefficient from the Macdonald formula gives

\[
(1-x)^2B_{\rm ad\otimes ad}
=1+x^2-x^{N-1}-x^N-2x^{N+1}
+x^{2N-1}+x^{2N}.
\]

The fixed \((1,1,0)\) transverse representation then yields

\[
P_{N,(1,1,0)}
=(1+x)(1-x)^2B_{\rm ad\otimes ad}
-(1-x^2)B_{\rm ad}.
\]

The tower factor contributes \(x(x^N-x)^2\) at this charge, and its pure \(p\) and pure \(q\) sectors already agree with the exact numerator. Subtracting that term gives the displayed residual. This is a normalization check and an explicit limitation; it is not a general residual-support theorem.

## Targeted computation

The exact degree law was independently exposed by a small symbolic calculation before the general proof. The implementation and results are retained in [scalar_numerator.py](scalar_numerator.py) and [scalar_numerator_result.json](scalar_numerator_result.json).

| Rank | Balanced charge \(b\) | Exact numerator degree |
| --- | --- | --- |
| 2 | \(1,2,3,4,5\) | \(5,10,15,20,25\) |
| 3 | \(1,2,3\) | \(7,14,21\) |

Every listed leading coefficient is one. For example

\[
P_{2,(1,1,0)}(x)=1-x-x^2+x^5.
\]

The computation was used to identify the representation mechanism, not as evidence for the large-rank entropy proposition.
