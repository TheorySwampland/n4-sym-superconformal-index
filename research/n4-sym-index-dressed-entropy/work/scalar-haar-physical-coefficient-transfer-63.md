# Haar transfer for the complete physical coefficient array

Date: 2026-10-27. Batch 63. A Poisson-smoothed Vandermonde estimate gives a new upper envelope for the complete original coefficient array. The scalar phase penalty remains in the estimate, and the original physical relation and SU subtraction are imposed before taking a modulus. No boundary-degree or string-composition restriction is made.

For the scalar-normalized numerator \(\mathscr P_N\), the result is
\[
\limsup_{N\to\infty}N^{-2}
\log\|\mathscr P_N\|_{R_N;\le K_N}
\le
\inf_{0<t<1}\left\{-\eta\log t+
\sup_{\theta}\sum_{m\ge1}
\frac{[\operatorname{Re}f_m(\theta;t)-1]_+}{m}\right\},
\qquad
K_N/N^2\longrightarrow\eta,
\quad R_N=e^{\kappa/N^2}.
\tag{1}
\]
The symbol \([v]_+=\max(v,0)\) acts on a real number. The four phases in (1) range over the complete original phase torus with the first electric radius equal to one and the other four physical radii equal to \(t\).

The one-mode supremum in this envelope reduces exactly to two phases. The [paired-mode estimate](scalar-haar-paired-mode-envelope-63.md) gives an explicit elementary majorant and a certified numerical upper bound for the dressed benchmark. The present note proves the transfer to the complete original coefficients and to the specified window. It does not claim a matching lower bound or scalar capture.

## Original coefficient support

Keep
\[
q=xuv/p,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad g=(1-x)h,\qquad f=x+g,
\tag{2}
\]
and the scalar-normalized SU numerator
\[
\mathscr P_N
=\left[\prod_{j=2}^N(1-x^j)\right]\mathcal I_{SU(N)}
=(x;x)_N\operatorname{PE}[-g]\,\mathcal I_{U(N)}.
\tag{3}
\]
All Adams substitutions in this note act on the original variables, including the relation for \(q\).

For a monomial \(x^a u^b v^c p^d\), put \(H=b+c+d\). The exact [finite-head transfer](scalar-dense-assembly-finite-head-transfer-61.md) establishes, at each original transverse coefficient,
\[
\begin{gathered}
[\mathscr P_N]_{H\le K}\in
\mathbb C[x,u,v,p,p^{-1}],\qquad
0\le a\le A_{N,K}:=(N+2)K,\\
0\le b,c\le K,\qquad -K\le d\le K.
\end{gathered}
\tag{4}
\]
The bounds on \(b,c,d\) also follow directly from the physical source: every elementary \(u,v,p,q\) has \(H=1\), and the exponents after substituting \(q=xuv/p\) obey these bounds under multiplication. The finite-head formula supplies the nonnegative scalar powers and the scalar degree bound, after the complete signed assembly has been performed.

Consequently the number of coefficients in this prefix is at most
\[
Q_{N,K}=(A_{N,K}+1)(K+1)^2(2K+1).
\tag{5}
\]
This is an overcount, which is sufficient here. Define the original coefficient norm
\[
\|\mathscr P_N\|_{R;\le K}
=\sum_{\substack{a,b,c,d\\0\le b+c+d\le K}}
R^a\left|[x^a u^b v^c p^d]\mathscr P_N\right|.
\tag{6}
\]
Coefficients are grouped in the original four variables before taking their absolute values.

## Interior Cauchy transfer

Take \(0<r,t<1\) and the original torus
\[
|x|=r,\qquad |u|=|v|=|p|=t,
\qquad |q|=rt.
\tag{7}
\]
It lies in the defining interior chamber. Cauchy extraction on this four-dimensional torus gives
\[
\left|[x^a u^b v^c p^d]\mathscr P_N\right|
\le r^{-a}t^{-H}
\sup_{(7)}|\mathscr P_N|.
\]
Although the expansion is Laurent in \(p\), its annular Cauchy extraction is ordinary and the condition on \(q\) is retained. Combining this with (4)–(5), for \(R\ge1\), gives the exact finite-degree estimate
\[
\boxed{
\|\mathscr P_N\|_{R;\le K}
\le
Q_{N,K}(R/r)^{(N+2)K}t^{-K}
\sup_{(7)}|\mathscr P_N|.
}
\tag{8}
\]
In particular, choose
\[
r_N=e^{-\tau/N^2},\qquad R_N=e^{\kappa/N^2},
\qquad \tau>0,\quad\kappa\ge0.
\tag{9}
\]
For \(K=O(N^2)\), the logarithm of the scalar-radius factor in (8) is only \(O(N)\). Thus the cubic scalar degree permitted by (4) causes no quadratic loss in this transfer. No assertion that the coefficients are supported in a quadratic scalar interval is needed.

## Smoothed Haar estimate

Write \(p_m(U)=\operatorname{Tr}U^m\) and \(E_N=N(N-1)/2\). For a unit complex number \(z\),
\[
|1-rz|^2=r|1-z|^2+(1-r)^2\ge r|1-z|^2.
\tag{10}
\]
Apply (10) to every unordered eigenvalue pair. Expanding the smooth logarithm gives
\[
\begin{aligned}
|\Delta(U)|^2
&\le r^{-E_N}
\prod_{i<j}|1-rz_i/z_j|^2\\
&=r^{-E_N}
\exp\!\left[-\sum_{m\ge1}
\frac{r^m}{m}\bigl(|p_m(U)|^2-N\bigr)\right].
\end{aligned}
\tag{11}
\]
This is a pointwise finite-rank inequality. In particular it does not invoke a large-deviation theorem or discard a neighborhood of coincident eigenvalues.

Let \(x=re^{i\theta_x}\), and evaluate the complete \(g_m\) on (7). Inserting (11) into the Weyl integral for (3) leaves the real coefficient
\[
b_m(r,\theta;t)
=\operatorname{Re}f_m-r^m
=\operatorname{Re}g_m-r^m(1-\cos(m\theta_x)).
\tag{12}
\]
The last term is the retained scalar phase penalty. Since \(|p_m(U)|\le N\), the full integral satisfies
\[
\boxed{
|\mathscr P_N|
\le
\frac{2^N}{N!\,r^{E_N}(1-r)^N}
\exp\!\left[
G(t)+N^2\sum_{m\ge1}\frac{[b_m(r,\theta;t)]_+}{m}
\right],
}
\tag{13}
\]
where one permissible rank-independent SU allowance is
\[
G(t)=2\sum_{m\ge1}\frac{\overline h(t^m)}m,
\qquad
\overline h(s)=\frac{4s+2s^2}{(1-s)^2}.
\tag{14}
\]
Indeed \(|g_m|\le2\overline h(t^m)\) on (7), so (14) bounds the modulus of \(\operatorname{PE}[-g]\). The remaining factors in (13) come from \(|(x;x)_N|\le2^N\), the Weyl factor \(1/N!\), and \(\sum r^m/m=-\log(1-r)\). All signed source contributions were summed in (3) before this inequality was applied.

At \(r=r_N\), the logarithm of the prefactor outside the quadratic exponential in (13) is \(O_{t,\tau}(N\log(N+1))\).

## Unit scalar phase and the full envelope

On the balanced boundary torus define
\[
\begin{gathered}
x=e^{i\theta_x},\qquad
u=t e^{i\theta_u},\quad
v=t e^{i\theta_v},\quad
p=t e^{i\theta_p},\quad q=xuv/p,\\
\Psi(t,\theta)
=\sum_{m\ge1}\frac{[\operatorname{Re}f_m-1]_+}{m},
\qquad
C(t)=\sup_{\theta\in\mathbb T^4}\Psi(t,\theta).
\end{gathered}
\tag{15}
\]
This evaluates only the regular mode expressions, not the original singular scalar integral at \(|x|=1\). Because \(\operatorname{Re}x^m-1\le0\),
\[
0\le[\operatorname{Re}f_m-1]_+
\le|g_m|\le2\overline h(t^m).
\tag{16}
\]
The series in (15) therefore converges uniformly over all four phases. The same tail bound applies uniformly for \(r\le1\) to the positive parts in (13). Finite-mode continuity and the uniform tail give
\[
\sup_{\theta}\sum_{m\ge1}\frac{[b_m(r_N,\theta;t)]_+}{m}
\longrightarrow C(t).
\tag{17}
\]
Combining (8), (13), and (17) proves (1). This is a bound on the entire scalar coefficient norm at \(R_N\), rather than a bound only on an evaluated scalar phase.

There is an optional sharper expression before the modewise positive parts. The finite integral in (13) is also bounded using the supremum over probability measures \(\rho\) of \(\sum b_m|\widehat\rho_m|^2/m\). Equation (1) uses the simpler positive-part envelope and does not presume that independently optimal Fourier moments can be realized by a common measure.

## Exact one-mode pairing

Let
\[
M(t)=\max_{\theta\in\mathbb T^4}
\bigl(\operatorname{Re}f(\theta;t)-1\bigr).
\tag{18}
\]
The maximum is nonnegative, since the choice \(p=u\), \(q=v\) gives \(x=1\), \(f=1\). For every mode, its phase torus is covered by the Adams map. Consequently
\[
C(t)\le\sum_{m\ge1}\frac{M(t^m)}m.
\tag{19}
\]
Only the inequality is claimed: optimal phases at separate modes need not come from one original phase vector.

The maximization in (18) has an exact two-phase reduction. Set \(A=(1-u)(1-v)\) and
\[
P=\frac p{1-p},\qquad Q=\frac q{1-q}.
\]
Then
\[
f=1-A-A(P+Q)+A\bigl((uv)^{-1}-1\bigr)PQ.
\tag{20}
\]
For \(|p|=|q|=t\), the Cayley variables \(P,Q\) lie on the same circle of real center \(t^2/(1-t^2)\) and radius \(t/(1-t^2)\). Parameterize them as \(P=c+d e^{i(a+b)}\), \(Q=c+d e^{i(a-b)}\). The real part of (20) is affine in \(\cos b\), so its maximum is attained at \(\cos b=\pm1\), where \(P=Q\), hence \(p=q\).

With that pair fixed, write \(u=t e^{i(c+d)}\), \(v=t e^{i(c-d)}\). Expanding
\[
f-1
=-\frac{1-u-v+uv}{(1-p)(1-q)}
+\frac{pq\bigl((uv)^{-1}-u^{-1}-v^{-1}+1\bigr)}{(1-p)(1-q)}
\tag{21}
\]
again makes its real part affine in \(\cos d\). Therefore the maximum is attained at \(u=v\). Both replacements are legitimate on the original physical phase torus because \(x=pq/(uv)\) remains a free unit phase. Thus
\[
\boxed{
M(t)
=\max_{a,c\in\mathbb R}
\left\{-\operatorname{Re}
\frac{(1-e^{2i(a-c)})(1-t e^{ic})^2}
{(1-t e^{ia})^2}\right\}.
}
\tag{22}
\]
This argument is elementary and does not assume paired phases before taking the maximum. For a concrete bound, the [companion envelope](scalar-haar-paired-mode-envelope-63.md) introduces
\[
c_0=\frac{1+t^2}{1-t^2},\qquad
k=\frac{2t}{1-t^2},\qquad
w_* =\frac{2c_0+\sqrt{c_0^2+3k^2}}3.
\tag{23}
\]
Its exact two-real-variable form of (22) is
\[
M(t)=
\max_{\substack{c_0-k\le w\le c_0+k\\0\le y\le1}}
2w\left[-y^2+
\sqrt{k^2-(w-c_0)^2}\,y\bigl(1+\sqrt{1-y^2}\bigr)\right].
\tag{24}
\]
Using \(-y^2+2ry\le r^2\) and then maximizing the resulting cubic gives the explicit bound
\[
M(t)\le B(t):=
2w_*\left[k^2-(w_*-c_0)^2\right],
\qquad B(t)=8t^2+O(t^4).
\tag{25}
\]
The companion note proves these reductions and controls the tail of \(\sum B(t^m)/m\). Thus (19) can be replaced by a fully explicit convergent majorant.

## Specified coefficient window

For the first electric scalar, put \(\eta=\alpha_2+\alpha_3+\alpha_4\). The scalar denominator and its positive coefficient prefix obey the already established [window transfer](scalar-full-source-window-upper-62.md):
\[
\mathcal I_{SU(N)}
=\mathscr P_N\prod_{j=2}^N(1-x^j)^{-1},
\qquad
\sum_{r=0}^{M}[x^r]\prod_{j=2}^N(1-x^j)^{-1}
\le e^{\pi\sqrt{2M/3}}
\quad(M\ge1).
\tag{26}
\]
For the specified quadratic scalar window, \(M=O(N^2)\), so this convolution is subquadratic. For its transverse window, take \(K=\lceil(\eta+3\epsilon)N^2\rceil\). Apply (1) at each fixed \(t\), then take the prescribed limits in \(N\) and \(\epsilon\). Electric permutation gives
\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
L_{N,\epsilon}(\alpha)
\le
\inf_{0<t<1}\left\{-\eta_*\log t+C(t)\right\}
\le
\inf_{0<t<1}\left\{-\eta_*\log t+
\sum_{m\ge1}\frac{M(t^m)}m\right\},
}
\tag{27}
\]
where \(\eta_*=\sum_{i=1}^3\alpha_i+\alpha_4-\max_i\alpha_i\ge0\). For \(\eta_*<0\), an exact transverse support inequality makes sufficiently small windows empty. Each expression at fixed \(t\) is increasing in \(\eta_*\), which justifies taking the smallest electric choice. At \(\eta_*=0\), the explicit small-\(t\) bound in the companion note makes the right side zero.

This passage uses absolute values of already signed original coefficients, all integer ranks, and the specified order of limits. It supplies no lower bound and does not relocate a large scalar coefficient into the requested window.

## Diagnostic and remaining gap

The fresh [bounded diagnostic](scalar-physical-torus-diagnostic-63.py) searched the looser quantity \(\sup_\theta\sum_m[\operatorname{Re}g_m]_+/m\), before the scalar penalty in (12) was retained. Its located values at \(t=0.25,0.35,0.45\) were approximately \(1.38105,2.33650,4.06144\). They are lower bounds on that looser phase supremum, not certified upper bounds and not inputs to (24). The job used modes through 64 and completed in approximately one second; it was a new phase search, not a rerun of an old numerical certificate.

The main theorem here is (1), with the exact one-mode reduction (22) and original-window consequence (27). The companion elementary majorant gives a certified upper rate below \(8.133312\) at \(\alpha=(5,3,3,0)\), improving the complete batch-62 envelope \(6\log(3+\sqrt{10})+2\pi\sqrt2\). This remains above the fixed dressed value \(\pi\sqrt{15}/2\). A matching lower bound and the original equality remain separate obligations.
