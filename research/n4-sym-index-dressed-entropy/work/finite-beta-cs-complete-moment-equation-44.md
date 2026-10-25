# Complete moment equation at the Chern–Simons endpoint

Date: 2026-10-25. Batch 44, baseline 3ee47cb. The complete modular source closes in periodic moments and their first lifted moments. Its contribution is an explicitly bounded quadratic map in a weighted sequence norm. The physical first Gaussian mode, however, probes a fractional modular moment whose response is \(d\log d\), while all integer modular moments of the explicit Chern–Simons family are \(O(d)\).

This distinction fixes the source scale in the endpoint equation. A conditional family with \(O(d)\) integer moments must have outer residual \(R=O(d)\); the outer source itself must first absorb the larger \(d\log d\) displacement of the physical moment. An exact scalar equation below eliminates \(R\) from the first moment equation. It is a necessary reduction of the full conditional problem, not a replacement for its support and endpoint conditions.

The [explicit regularized family](finite-beta-cs-regularized-descent-43.md) also has an exact nonstationarity property: no member with \(d\ne0\) solves the complete conditional equation for any finite physical Gaussian head. The proof uses its affine-periodic residual and does not estimate a singular inverse. The entry was reread in full. Only analytic deductions are used; separate independent review remains pending.

## Convention

Retain the additive physical coordinate \(z=p^r\) and the complete pair factor of the [affine pair identity](finite-beta-affine-pair-normal-form.md). Write

\[
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
b_{\rm v}=2\pi\tau=-\frac\pi5+i\beta,\qquad
p=e^{ib_{\rm v}},\qquad \beta=\frac{\pi}{\sqrt{15}}.
\tag{1}
\]

The original regulator remains \(0\le\delta\le\beta/4\), with the physical choice \(\delta_N=\beta/N^2\). The modular coefficients satisfy

\[
|C_m|\le\frac{51}{50m}400^{-m},\qquad
|V_m|\le\frac{33}{10m}400^{-m}.
\tag{2}
\]

These uppercase coefficients differ from the original Gaussian coefficient
\[
c_1=(1-q_\delta)
\left[1-\frac{(1-v_\delta)^2}{(1-p)^2}\right].
\]
Every source mode in (2) is retained.

For the force and moment identities, assume the support remains in a neighborhood of the regularized CS support where all pair differences lie in a strict modular strip, no distinct points differ by a nonzero integer, and the ordinary diagonal principal value exists. The logarithmic sheet is the continuation used by the regularized-family note. These assumptions are preserved by a sufficiently small admissible support deformation; they are not conclusions of the sequence estimates below.

For an even normalized complex measure with zero first angular moment, define

\[
P(\xi)=\int e^{2\pi i\xi r}\,d\mu(r),\qquad
L(\xi)=\int r e^{2\pi i\xi r}\,d\mu(r)
=\frac1{2\pi i}\partial_\xi P(\xi).
\tag{3}
\]

Thus \(P(-\xi)=P(\xi)\), \(L(-\xi)=-L(\xi)\), \(P(0)=1\), and \(L(0)=0\). Integer subscripts mean integer arguments. The physical first moment is

\[
M=P(\tau)=\int\cos(b_{\rm v}r)\,d\mu(r).
\tag{4}
\]

It is not \(P_1\). This distinction persists even though both are called first moments in their respective angular coordinates.

## Complete force and the physical head

The continuum action, apart from its fixed scalar, is

\[
\mathcal E_\delta[\mu]
=i\pi\int r^2\,d\mu(r)
+\frac12\iint\log(2\sin\pi(r-s))^2\,d\mu(r)d\mu(s)
+\sum_{m\ge1}(2C_mP_mL_m+V_mP_m^2).
\tag{5}
\]

Its logarithm is the positive-contact continuation fixed in the regularized-family note. Differentiate the complete symmetric pair functional before imposing evenness. The derivative of its first variation, divided by \(2\pi\), is

\[
\mathcal F_\delta[\mu](r)
=ir+\operatorname{PV}\int\cot\pi(r-s)\,d\mu(s)
+\mathcal B_\delta[P,L](r),
\tag{6}
\]

where

\[
\boxed{\quad
\mathcal B_\delta[P,L](r)
=\sum_{m\ge1}\left\{
2im C_mP_m\,r\cos(2\pi mr)
+\left[\frac{iC_mP_m}{\pi}
-2m(C_mL_m+V_mP_m)\right]\sin(2\pi mr)
\right\}.
\quad}
\tag{7}
\]

For example, this follows by averaging the derivative of
\(s\,C_m(e^{2\pi ims}-e^{-2\pi ims})+
V_m(e^{2\pi ims}+e^{-2\pi ims})\).
The affine term contributes both the \(r\cos\) term and the \(iC_mP_m/\pi\) term; neither is optional.

At a fixed source \(2g\cos(b_{\rm v}r)\), removal of the original first regular Gaussian pair mode changes the conditional action to

\[
\mathcal E_{\delta,g}^{\rm cond}[\mu]
=\mathcal E_\delta[\mu]-c_1M^2+2gM.
\tag{8}
\]

Consequently, with the exact outer residual \(R=g-c_1M\), the conditional force equation is

\[
\boxed{\qquad
\mathcal F_\delta[\mu](r)
=\frac{b_{\rm v}}{\pi}R\sin(b_{\rm v}r).
\qquad}
\tag{9}
\]

The scalar trace multiplier is zero by parity. Restoring the outer Gaussian requires \(R=0\). Thus the full physical saddle solves (6) with zero right side; a conditional solution with \(R\ne0\) is not yet an outer saddle.

For a finite modular head, define
\[
\alpha_m=C_mL_m+V_mP_m,\qquad \beta_m=C_mP_m.
\tag{10}
\]
Then its force is a linear combination of \(r\cos(2\pi mr)\) and \(\sin(2\pi mr)\), with only two moment coefficients per mode. This is an exact finite-rank property of the modular force at fixed support. Where \(C_m\ne0\), its algebraic outer potential can equivalently be written as

\[
2\alpha_mP_m+2\beta_mL_m
-\left(\frac{2\alpha_m\beta_m}{C_m}
-\frac{V_m\beta_m^2}{C_m^2}\right).
\tag{11}
\]

Stationarity in \(\alpha_m,\beta_m\) gives (10) and restores
\(2C_mP_mL_m+V_mP_m^2\). Equation (11) is only a finite-dimensional source representation; no Gaussian cycle is assigned by this algebraic identity. Formula (7) remains valid without dividing by \(C_m\), including a mode at which it vanishes.

## Exact residual of the regularized family

For the family from batch 43, set

\[
t_0=-2\pi i,\qquad t=t_0+d,\qquad
c_d=\frac{t_0}{t},\qquad 0<d\le\frac1{20}.
\tag{12}
\]

Its density \(\mu_d\) satisfies the bare equation
\[
ic_dr+\operatorname{PV}\int\cot\pi(r-s)\,d\mu_d(s)=0.
\]
Hence its complete physical residual is exactly

\[
\boxed{\quad
\mathcal F_\delta[\mu_d](r)
=\frac{id}{t}\,r+\mathcal B_\delta[P(d),L(d)](r).
\quad}
\tag{13}
\]

Every integer moment here is given by the exact batch-43 resolvent and moment relation:

\[
\begin{aligned}
\sum_{m\ge1}P_m(d)z^m
&=-\frac1t\log
\frac{1+z+\sqrt{(1-z)^2-4(e^d-1)z}}2,\\
c_dL_m(d)&=-P_m(d)-\sum_{j=1}^{m-1}P_j(d)P_{m-j}(d).
\end{aligned}
\tag{14}
\]

In particular \(P_m(d)=d/t_0+O_m(d^2)\) and
\(L_m(d)=-d/t_0+O_m(d^2)\). On each fixed smaller modular strip, normal convergence gives the leading complete force profile

\[
\begin{aligned}
\mathcal F_\delta[\mu_d](r)
=\frac d{t_0}\bigg[
ir+\sum_{m\ge1}\bigg\{
2imC_m r\cos(2\pi mr)\\
+\left[\frac{iC_m}{\pi}-2m(V_m-C_m)\right]
\sin(2\pi mr)\bigg\}
\bigg]+O(d^2).
\end{aligned}
\tag{15}
\]

The bare coefficient mismatch is \(O(d)\), and the complete modular correction is \(O(d)\) with exponentially small coefficients. Formula (13), rather than only this expansion, is the exact forcing for a density correction.

There is a stronger structural obstruction to leaving the density unchanged. Let
\(\Delta f(r)=f(r+1)-f(r)\). The explicit right side of (13) is affine-periodic, so

\[
\Delta^2\mathcal F_\delta[\mu_d]=0,\qquad
\int_0^1\Delta\mathcal F_\delta[\mu_d](r)\,dr=\frac{id}{t}.
\tag{16}
\]

The modular terms in the second identity have zero periodic mean. The residual is holomorphic on a horizontal strip containing the support and all real translates: the support's imaginary span is strictly inside the normally convergent modular annulus. Thus an identity holding on the support also holds throughout that strip.

If \(\mu_d\) solved (9), applying \(\Delta^2\) would give
\[
R\,\Delta^2\sin(b_{\rm v}r)=0.
\]
Since \(e^{ib_{\rm v}}=p\ne1\) and \(e^{-ib_{\rm v}}\ne1\), this sine second difference is not identically zero. Hence \(R=0\), and the averaged first difference in (16) then forces \(d=0\), a contradiction. Therefore

\[
\boxed{\quad
d\ne0\ \Longrightarrow\
\mu_d\text{ is not a complete conditional equilibrium
at any first-mode source }g.
\quad}
\tag{17}
\]

The same argument applies to any fixed finite physical head. After \(\Delta^2\), the distinct exponentials \(e^{\pm im b_{\rm v}r}\) are linearly independent and have nonzero multipliers \((p^{\pm m}-1)^2\). Every residual source must vanish, after which (16) still excludes \(d\ne0\). This statement concerns the explicit density family; it does not exclude a nearby corrected density.

## Closed exponential moment equation

For \(n\ge1\), set

\[
Q_n=P_n+\sum_{j=1}^{n-1}P_jP_{n-j},\qquad
D_m=m(C_mL_m+V_mP_m)+\frac{C_mP_m}{2\pi i}.
\tag{18}
\]

Multiplying (9) by \(e^{2\pi inr}\) and integrating gives the complete equation

\[
\boxed{\begin{aligned}
L_n+Q_n+\mathfrak B_n(P,L)
&=-\tau R\,[P(n+\tau)-P(n-\tau)],\\
\mathfrak B_n(P,L)
&=\sum_{m\ge1}\big[
D_m(P_{n+m}-P_{n-m})\\
&\hspace{33mm}
+mC_mP_m(L_{n+m}+L_{n-m})
\big].
\end{aligned}}
\tag{19}
\]

The sign of the right side follows from
\(\sin(b_{\rm v}r)=(e^{2\pi i\tau r}-e^{-2\pi i\tau r})/(2i)\).
For a modified bare coefficient \(c\), replace \(L_n\) on the left by \(cL_n\).

To check the cotangent term directly, put \(z=e^{2\pi ir}\) and \(w=e^{2\pi is}\). Its symmetrized integral is
\[
\frac i2\iint
\frac{z^n-w^n}{z-w}(z+w)\,d\mu(r)d\mu(s)=iQ_n.
\]
The singular diagonal has canceled. Averaging (7) supplies precisely the two shifts in (19).

No quadratic lifted moment \(\int r^2e^{2\pi inr}d\mu\) appears. The integer equations close at lift order one, apart from the explicitly displayed fractional moments belonging to the physical head. The shifts \(n+m\) mean that this is not a triangular recursion in \(n\).

At the triangular boundary, \(P_n=L_n=0\) for every nonzero integer \(n\). The source part separates exactly into its diagonal linear term and a quadratic remainder:

\[
\mathfrak B_n
=-nC_nL_n
-\left(nV_n+\frac{C_n}{2\pi i}\right)P_n
+\mathfrak B_n^{(2)}.
\tag{20}
\]

The linear term comes only from \(P_0=1\) in the summand \(m=n\). A finite source head changes finitely many diagonal entries at this boundary. Away from the boundary, its moment Jacobian has finite-band shifts together with a finite-column coupling through its head moments; it is not merely a finite-rank matrix on the entire moment sequence.

## Weighted moment control of the complete bath

Use the sequence norm

\[
A(P,L)=\sum_{n\ge1}8^{-n}(|P_n|+|L_n|).
\tag{21}
\]

It is adapted to the small modular coefficients, rather than to the singular cotangent inverse. In particular it does not assert a function-space inverse for the full equilibrium problem.

The exact estimates from the regularized-family note imply

\[
|P_m(d)|\le\frac{|d|4^m}{8},\qquad
|L_m(d)|\le\frac{|d|4^m}{4}
\left(1+\frac{m|d|}{8}\right),
\]
\[
\boxed{\qquad A(P(d),L(d))\le\frac{121}{320}|d|,
\qquad |d|\le\frac1{20}.\qquad}
\tag{22}
\]

Indeed \(\sum_{m\ge1}2^{-m}=1\) and
\(\sum_{m\ge1}m2^{-m}=2\).

There is also a uniform bath bound for arbitrary sequences of finite norm (21). Write
\(\|X\|_8=\sum_{n\ge1}8^{-n}|X_n|\).
The diagonal term in (20) obeys
\[
\|\mathfrak B^{(1)}\|_8\le\frac{449}{40000}A.
\]
For the quadratic term, the shift bound with its zero-index constant removed is
\[
\left\|\{P_{n+m}-P_{n-m}+\mathbf1_{n=m}\}_{n\ge1}\right\|_8
\le2\,8^m\|P\|_8,
\]
and the same bound holds for \(L_{n+m}+L_{n-m}\), since \(L_0=0\).
Also
\[
|D_m|\le\frac{449}{100}\,400^{-m}8^m A,\qquad
|mC_mP_m|\le\frac{51}{50}\,400^{-m}8^m A.
\]
These inequalities use only (2), \(\pi>3\), and
\(|P_m|,|L_m|\le8^mA\). Therefore

\[
\boxed{\qquad
\|\mathfrak B(P,L)\|_8
\le\frac{449}{40000}A+\frac{1102}{525}A^2.
\qquad}
\tag{23}
\]

The physical tail is retained exactly and can be estimated after any cutoff \(K\):

\[
\boxed{\quad
\|\mathfrak B_{>K}(P,L)\|_8
\le\frac{449}{100}\,400^{-K-1}A
+\frac{551}{50}A^2
\frac{(4/25)^{K+1}}{1-4/25}.
\quad}
\tag{24}
\]

For the quadratic part, each source mode costs \(8^{2m}\), which is dominated by \(400^{-m}\). Thus all sums and their moment derivatives converge in this norm. The bounds explain why a finite represented head has a controlled complete remainder; they do not delete that remainder.

## Fractional resolvent moment and its endpoint logarithm

The outer observable (4) is not determined by substituting a noninteger index into the integer coefficient formula in (14). The correct continuation retains the winding of the logarithmic cut.

For the bare CS measure at general \(t\), put
\[
s=e^t-1,\qquad
I_\xi(s)=tP_t(\xi).
\]
Continuation from positive real \(t\) gives the exact expression

\[
\boxed{\qquad
I_\xi(s)
=s\,{}_2F_1(1-\xi,1+\xi;2;-s).
\qquad}
\tag{25}
\]

At the required point \(t=t_0+d\), the right side means continuation along
\(t=d-iu\), \(0\le u\le2\pi\), exactly as in the density definition. It generally differs from the principal hypergeometric value at the final real \(s=e^d-1\).

One derivation differentiates the CS measure at fixed logarithmic coordinate \(u_{\rm CS}=-2\pi ir\). The density vanishes at the moving endpoints, so there is no endpoint boundary term. With \(v=\sinh(u_{\rm CS}/2)\), the differentiated density becomes an arcsine measure. For positive real \(t\),

\[
\begin{aligned}
\partial_t[tP_t(\xi)]
&=\frac1\pi\int_{-\sqrt{s}}^{\sqrt{s}}
\frac{e^{-2\xi\,\operatorname{arsinh}v}}{\sqrt{s-v^2}}\,dv\\
&={}_2F_1(-\xi,\xi;1;-s).
\end{aligned}
\tag{26}
\]

Expansion at \(s=0\), or Euler's hypergeometric transformation followed by integration, gives (25), with \(I_\xi(0)=0\) on this initial sheet. Both formulas then continue along the same nonsingular \(t\)-path as the exact density. At integer \(\xi\), the polynomial expressions hide this monodromy; they cannot be used to discard it at \(\xi=\tau\).

The function (25) satisfies the scalar equation

\[
s(1+s)I_\xi''+sI_\xi'-\xi^2I_\xi=0.
\tag{27}
\]

On the terminal wound sheet, the proven triangular limit supplies a different boundary value:

\[
I_\xi(0)=t_0A_\xi,\qquad
A_\xi=\left(\frac{\sin\pi\xi}{\pi\xi}\right)^2.
\tag{28}
\]

The singularity at \(s=0\) in (27) has exponents zero and one. Substituting
\(I_\xi=A_0+A_{\log}s\log s+A_1s+\cdots\) gives
\(A_{\log}=\xi^2A_0\).
Frobenius expansion and \(s=d+O(d^2)\) consequently yield

\[
\boxed{\quad
P_d(\xi)
=A_\xi+\frac{\sin^2\pi\xi}{\pi^2}\,d\log d
+B_\xi d+O_\xi(d^2|\log d|),
\quad d\downarrow0.
\quad}
\tag{29}
\]

Here \(B_\xi\) is fixed by the specified continuation. The expansion is locally uniform in the complex frequency \(\xi\); its coefficient functions are holomorphic in \(\xi\). Differentiating in frequency gives

\[
L_d(\xi)
=\frac{A_\xi'}{2\pi i}
+\frac{\sin2\pi\xi}{2\pi^2i}\,d\log d
+\frac{B_\xi'}{2\pi i}d
+O_\xi(d^2|\log d|).
\tag{30}
\]

For positive integer \(m\), both logarithmic coefficients vanish, and (14) gives \(B_m=1/t_0\). At the physical noninteger frequency \(\tau\), the logarithmic coefficient is nonzero:

\[
\boxed{\quad
M_d=P_d(\tau)
=A_\tau+K_\tau d\log d+B_\tau d
+O(d^2|\log d|),
\qquad
K_\tau=\frac{\sin^2\pi\tau}{\pi^2}\ne0.
\quad}
\tag{31}
\]

The formal self-consistent source evaluated on this family is therefore

\[
g_d^{\rm sc}=c_1M_d
=g_\triangle+c_1K_\tau d\log d+c_1B_\tau d
+O(d^2|\log d|),\qquad
g_\triangle=c_1A_\tau.
\tag{32}
\]

Its derivative is logarithmically singular. Equation (32) only imposes the outer moment relation on the explicit measure; (17) proves that it does not make that measure an inner saddle.

The comparison of (22) and (31) has a practical consequence: the physical fractional moment is not uniformly bounded by the integer moment norm as \(d\downarrow0\). The family itself has \(A(P,L)=O(d)\) but
\(|M_d-A_\tau|\asymp d|\log d|\).
A formulation using (21) must track \(M\), or the corresponding fractional resolvent data, separately.

## Reduced outer equation and endpoint scale

The \(n=1\) instance of (19) gives an exact scalar elimination of the conditional residual:

\[
\boxed{\begin{aligned}
R&=-\frac{L_1+P_1+\mathfrak B_1(P,L)}
{\tau[P(1+\tau)-P(1-\tau)]},\\
g&=c_1P(\tau)
-\frac{L_1+P_1+\mathfrak B_1(P,L)}
{\tau[P(1+\tau)-P(1-\tau)]}.
\end{aligned}}
\tag{33}
\]

The denominator has the nonzero triangular limit

\[
\tau[A_{1+\tau}-A_{1-\tau}]
=-\frac{4\tau^2\sin^2\pi\tau}
{\pi^2(1-\tau^2)^2}\ne0.
\tag{34}
\]

Thus (33) is a regular local scalar reduction near this boundary. At an outer saddle, it requires
\[
L_1+P_1+\mathfrak B_1(P,L)=0,\qquad g=c_1P(\tau).
\tag{35}
\]
The remaining instances of (19) and the full support equation still have to hold. Equation (35) alone is not an existence criterion.

More generally, suppose a conditional family has
\(A(P,L)=O(d)\) and \(P(1\pm\tau)\to A_{1\pm\tau}\).
The bound (23) and the nonzero denominator imply \(R=O(d)\).
If it has a fractional expansion
\[
P(\tau)=A_\tau+d\log d\,\mathfrak m_\tau+O(d),
\]
then necessarily

\[
\boxed{\qquad
g=g_\triangle+c_1\mathfrak m_\tau\,d\log d+O(d).
\qquad}
\tag{36}
\]

For the explicit CS family \(\mathfrak m_\tau=K_\tau\); a corrected equilibrium must determine its own fractional response. A correction small only in (21) need not preserve this coefficient.

Finally suppose \(P_n=d\Pi_n+o(d)\),
\(L_n=d\Lambda_n+o(d)\), and \(R=d\mathfrak r+o(d)\), in the corresponding weighted norm, with the shifted fractional moments tending to their triangular values. Dividing (19) by \(d\) gives the complete leading endpoint moment equation

\[
\boxed{\quad
(1-nC_n)\Lambda_n
+\left(1-nV_n-\frac{C_n}{2\pi i}\right)\Pi_n
+\tau\mathfrak r\,[A_{n+\tau}-A_{n-\tau}]
=0,\qquad n\ge1.
\quad}
\tag{37}
\]

All physical modular modes remain in the diagonal coefficients. At a full outer saddle \(\mathfrak r=0\); for a conditional family its value is fixed by the coupled endpoint problem. The explicit bare values
\(\Pi_n=1/t_0,\ \Lambda_n=-1/t_0\) do not automatically satisfy (37).

Equations (7), (19), (24), (31), and (33) give a complete-source force, a controlled moment remainder, and the appropriate outer scalar equation. They leave the density correction and endpoint compatibility to the actual support problem. Their principal new constraint is that the \(d\log d\) physical moment response must be retained even when every modular source moment is \(O(d)\).
