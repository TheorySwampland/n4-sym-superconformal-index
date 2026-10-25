# Finite corridor contraction and trace restriction

Date: 2026-10-25. Batch 43. The exploration entry was reread in full. At the actual one-nome point, the native Taylor polynomial approximates the complete complex Haar density in $L^1$, with an error exponentially small in $N^2$. This is stronger than approximation of its integral: it transfers every bounded, nome-independent observable, including restrictions on the first trace. After the entire finite Fredholm sum has been contracted, the part with $|\operatorname{Tr}U|\ge0.99N$ is exponentially small, and the part with $|\operatorname{Tr}U|\le\sqrt N$ has at most linear-rank exponential growth. Together with a new upper-sector estimate, this places the unresolved possible positive quadratic-rank growth in an intermediate trace region of a shorter, actual finite corridor. The signed value in that region remains unresolved. The derivation awaits separate review.

## Complete density and finite contraction

Use the complete source on the native curve

$$
f_k(p)=1-\frac{(1-\omega^{2k}p^{17k})^3}{(1-p^k)(1-p^{50k})},
\qquad \omega=e^{2\pi i/3},
$$
$$
p_*=e^{-13/170-5\pi i/102},\qquad s=|p_*|,
\qquad C(p)=\prod_{k\ge1}(1-f_k(p)).
\tag{1}
$$

The normalized index ratio and its complex Haar density are

$$
R_N(p)=\int_{U(N)}K_N(p,U)\,dU,
\qquad
K_N(p,U)=C(p)\exp\sum_{k\ge1}\frac{f_k(p)}k
|\operatorname{Tr}U^k|^2.
\tag{2}
$$

All Haar measures in this note are probability measures. For each fixed rank, the exponential Fourier decay of the source on compact nome disks makes $K_N$ holomorphic as a continuous function of $U$, hence as an $L^1(U(N))$-valued function. The normalization $C(p)$ is included before every Taylor truncation.

Set

$$
D_N=348N^2,\qquad
\widehat K_N(U)=(T_{D_N}K_N)(p_*,U),
\qquad
g_{N,m}=(T_{D_N}G_N^{(m)})(p_*).
\tag{3}
$$

The exact native onset $b_m=m^2+17Nm$ from [batch 39](marked-one-nome-layer-39.md) implies the finite identity

$$
\boxed{
\int\widehat K_N\,dU
=1+\sum_{m=1}^{12N}g_{N,m}.
}
\tag{4}
$$

Indeed, $b_{12N}=D_N$ and $b_{12N+1}>D_N$. This is a coefficientwise finite identity, followed by evaluation of a polynomial. It does not assign a value to an infinite Fredholm or marked series at $p_*$.

## Total variation of the Taylor remainder

The circle certificate in [batch 42](marked-native-finite-jet-42.md) proves, on $|p|=R=19/20$,

$$
\sum_{k\ge1}\frac{(\operatorname{Re}f_k(p)-1)_+}{k}<8,
\qquad
\sum_{k\ge1}(\operatorname{Re}f_k(p))_+<62,
\qquad |C(p)|<e^{64}.
\tag{5}
$$

The proof of that circle bound applies to the positive integral of the modulus of the density, not only to the modulus of its signed integral. To make this strengthening explicit, put $a_k=\operatorname{Re}f_k(p)$ and smooth the empirical eigenvalue measure with $r=1-1/N$. The source minus smoothed Haar energy obeys

$$
\begin{aligned}
\sum_{k\ge1}\frac{(a_k-r^k)|\rho_k|^2}{k}
&=\sum_{k\ge1}\frac{(a_k-1)r^k|\rho_k|^2}{k}
+\sum_{k\ge1}\frac{a_k(1-r^k)|\rho_k|^2}{k}\\
&\le 8+\frac{62}{N}.
\end{aligned}
\tag{6}
$$

Here $|\rho_k|\le1$ and $1-r^k\le k/N$. The finite Weyl remainder is at most $3N/2$. Thus, for $N\ge2$,

$$
\boxed{
\sup_{|p|=R}\int|K_N(p,U)|\,dU
\le e^{64+8N^2+64N}.
}
\tag{7}
$$

For $N=1$, the direct integral and $\sum a_k^+/k<62$ give the same bound. No new numerical estimate is required for (7): the complete angular and infinite-mode certificate from batch 42 establishes every source bound used in (5).

Write $K_N(p,U)=\sum_{j\ge0}k_{N,j}(U)p^j$. Cauchy's coefficient formula and Minkowski's inequality give

$$
\int|k_{N,j}(U)|\,dU
\le R^{-j}e^{64+8N^2+64N}.
$$

The existing exact margins $\log(R/s)>1/40$ and $(1-s/R)^{-1}<41$ therefore prove

$$
\boxed{
\int\left|K_N(p_*,U)-\widehat K_N(U)\right|\,dU
\le\varepsilon_N,
\qquad
\varepsilon_N:=41e^{64+64N-7N^2/10}.
}
\tag{8}
$$

For $N\ge320$, one can replace the last expression by $41e^{64}e^{-N^2/2}$. In particular, for every measurable $h_N:U(N)\to\mathbb C$ with $|h_N|\le1$,

$$
\boxed{
\left|\int h_N(U)\widehat K_N(U)\,dU
-\int h_N(U)K_N(p_*,U)\,dU\right|
\le\varepsilon_N.
}
\tag{9}
$$

The observable may depend on rank and on the fixed physical point. It is held fixed as the nome varies in the Cauchy argument. Equation (8) is a total-variation estimate for the two complex densities; it preserves their phases. It does not bound the total variation of the physical density itself by a small quantity.

## Shorter actual sector corridor

Let

$$
M_N=\lfloor2N/5\rfloor,\qquad
H_N=\lceil239N/20\rceil,
\qquad
\mathscr J_N=\sum_{m=M_N+1}^{H_N-1}g_{N,m}.
\tag{10}
$$

The controlled low-sector sum from batch 42 satisfies, for $N\ge1040$,

$$
\sum_{m=1}^{M_N}|g_{N,m}|\le\ell_N,
\qquad
\ell_N:=\frac{e^{-N/80}}{1-e^{-N/80}}
+\frac{82}{5}Ne^{120-7N^2/10}.
\tag{11}
$$

The new [upper-sector calculation](finite-nome-upper-sector-strip-43.md), applied directly to the actual Taylor polynomials, gives

$$
\sum_{m=H_N}^{12N}|g_{N,m}|
\le h_N^{\rm sec}:=e^{-13N^2/40}.
\tag{12}
$$

For every $N\ge1040$, equations (4), (8), and (10)--(12) imply

$$
\boxed{
|R_N(p_*)-1-\mathscr J_N|
\le\varepsilon_N+\ell_N+h_N^{\rm sec}.
}
\tag{13}
$$

The upper strip has a number of sectors proportional to rank. Its removal uses a bound on $T_{D_N}G_N^{(m)}$ itself, so no inference from a small complete sector to a possibly large Taylor polynomial is involved.

## Transfer of the physical trace bound

Write $C_*=C(p_*)$ and

$$
\mathcal E_N^>=\{U:|\operatorname{Tr}U|\ge0.99N\}.
$$

The complete physical source bound in [the nonlinear trace calculation](one-nome-first-trace-nonlinear-tail-42.md), equation (19), is

$$
\int_{\mathcal E_N^>}\exp\operatorname{Re}
\sum_{k\ge1}\frac{f_k(p_*)}{k}|\operatorname{Tr}U^k|^2\,dU
\le e^{-0.014N^2},\qquad N\ge512.
\tag{14}
$$

Combining this with (8) gives an estimate on the absolute mass of the actual finite polynomial restricted to the same event:

$$
\boxed{
\int_{\mathcal E_N^>}|\widehat K_N(U)|\,dU
\le |C_*|e^{-0.014N^2}+\varepsilon_N
\le e^{64-0.014N^2}+\varepsilon_N.
}
\tag{15}
$$

This is stronger than a bound only on the signed restricted integral. The event is imposed after the complete finite sum in (4) has been contracted. It is not identified with a subset of individual Fredholm sector labels.

At the other end, put

$$
\mathcal E_N^<=\{U:|\operatorname{Tr}U|\le\sqrt N\},
\qquad
C_b=\prod_{k\ge2}(1-a_k)^{-1},\quad
a_k=\max(\operatorname{Re}f_k(p_*),0).
$$

The complete stable-bath estimate gives $C_b<\infty$ uniformly in rank. Since $\operatorname{Re}f_1(p_*)<3$,

$$
\boxed{
\int_{\mathcal E_N^<}|\widehat K_N(U)|\,dU
\le |C_*|C_b e^{3N}+\varepsilon_N.
}
\tag{16}
$$

More generally, $\sqrt N$ may be replaced by any trace threshold $t_N=o(N)$, with $e^{3N}$ replaced by $e^{3t_N^2}$. Such a region has zero upper pressure on the $N^2$ scale.

Define the remaining actual finite polynomial by

$$
\mathscr V_N=
\int_{\{\sqrt N<|\operatorname{Tr}U|<0.99N\}}
\widehat K_N(U)\,dU.
\tag{17}
$$

For every $N\ge1040$, equations (4), (11), (12), (15), and (16) imply

$$
\boxed{
\begin{aligned}
|\mathscr J_N-\mathscr V_N|
\le{}&1+|C_*|C_b e^{3N}
+|C_*|e^{-0.014N^2}\\
&+2\varepsilon_N+\ell_N+h_N^{\rm sec}.
\end{aligned}
}
\tag{18}
$$

The right side is $e^{o(N^2)}$. Therefore, writing $\log^+x=\log\max\{1,x\}$, the following three quantities have exactly the same upper quadratic-rank growth rate:

$$
\boxed{
\limsup_{N\to\infty}\frac{\log^+|R_N(p_*)|}{N^2}
=\limsup_{N\to\infty}\frac{\log^+|\mathscr J_N|}{N^2}
=\limsup_{N\to\infty}\frac{\log^+|\mathscr V_N|}{N^2}.
}
\tag{19}
$$

This equality localizes any possible positive rate. It neither proves that this rate is positive nor controls cancellations inside the remaining intermediate trace integral. The use of $\log^+$ is essential: adding a term of subquadratic growth need not preserve a negative logarithmic rate.

## Signed auxiliary tail and normalization

For the same physical source, let

$$
B_N(z)=\int_{U(N)}
\exp\sum_{k\ge2}\frac{f_k(p_*)}{k}|\operatorname{Tr}U^k|^2
I_0\!\left(2\sqrt z\,|\operatorname{Tr}U|\right)\,dU.
\tag{20}
$$

Its stable value at the origin is

$$
B_\infty=\prod_{k\ge2}(1-f_k(p_*))^{-1},
\qquad \frac{C_*B_\infty}{1-f_1(p_*)}=1.
\tag{21}
$$

The globally valid physical ray is $\phi=5\pi/6$. With $f=f_1(p_*)$, define

$$
\mathcal T_N(A)=\frac{e^{i\phi}}f\int_A^\infty
e^{-e^{i\phi}t/f}B_N(e^{i\phi}t)\,dt.
\tag{22}
$$

This integral is absolutely convergent at each fixed rank; its phase is retained. The new [Laguerre bath estimate](one-nome-laguerre-bath-tail-43.md) strengthens the earlier logarithmic Ward core to a linearly growing one. For $k\ge2$, put

$$
r_k=\frac{f_k(p_*)}{f_k(p_*)-1}.
$$

The physical bound $\operatorname{Re}f_k<0.21<1/2$ gives $|r_k|<1$. Exponential mode decay permits a fixed $\tau>1$ with $\tau^k|r_k|<1$ for every $k\ge2$ and

$$
K_\tau=\prod_{k\ge2}\frac{1+\tau^k|r_k|}{1-\tau^k|r_k|}<\infty.
$$

Set

$$
\alpha_\phi=\operatorname{Re}(e^{i\phi}/f)-\cos\phi\in(0,1),
\qquad \beta_{\phi,\tau}=\tau-\alpha_\phi>0,
$$
$$
A_N=\frac{(N+1)\log\tau}{\tau},\qquad
\gamma_\tau=\frac{\alpha_\phi\log\tau}{\tau}>0,
\qquad
c_\tau=1+\frac{2|1-f|K_\tau}{|f|\beta_{\phi,\tau}}.
\tag{23}
$$

Equation (20) of that note and the exact normalization (21) give

$$
|R_N(p_*)-1-C_*\mathcal T_N(A_N)|
\le c_\tau e^{-(N+1)\gamma_\tau}.
$$

For every $N\ge1040$, combining this with (13) yields an exponentially accurate bridge for the actual finite corridor:

$$
\boxed{
\left|\mathscr J_N-C_*\mathcal T_N(A_N)
\right|
\le c_\tau e^{-(N+1)\gamma_\tau}
+\varepsilon_N+\ell_N+h_N^{\rm sec}.
}
\tag{24}
$$

The scalar $C_*$ is the stable-index normalization $\prod(1-f_k)$, whereas the original SU index uses the different Cartan factor $\exp[-\sum f_k/k]$. The finite corridor concerns $R_N=I_N/I_\infty$, so (21) is the normalization required in this bridge. The quantitative Laguerre estimate is essential to (24): qualitative convergence of $B_N(0)$ alone would not justify its exponential error.

The extreme trace cap remains removable at this larger auxiliary cutoff. Let $\mathcal T_N^>(A)$ denote (22) with $\mathbf1_{\mathcal E_N^>}$ inserted in the Bessel expectation. Equation (19b) of the nonlinear trace note gives

$$
|B_N^>(te^{i\phi})|
\le e^{-2.84N^2+2N\sqrt{c_\phi t}},
\qquad c_\phi=\cos^2(\phi/2).
$$

For every $N\ge512$, the complete Laplace integral of the same event is bounded by (14). Subtracting its finite core gives the explicit estimate

$$
\boxed{
|C_*\mathcal T_N^>(A_N)|
\le |C_*|e^{-0.014N^2}
+\frac{|C_*|A_N}{|f|}
e^{-2.84N^2+2N\sqrt{c_\phi A_N}}.
}
\tag{25}
$$

Since $A_N=O(N)$, the second term is $e^{-2.84N^2+O(N^{3/2})}$. Thus (24) also holds with the auxiliary tail restricted to $|\operatorname{Tr}U|<0.99N$, after adding the explicit error in (25). The finite polynomial and the retained auxiliary tail now share an exponentially accurate signed bridge, and both have a controlled extreme trace part.

The auxiliary cutoff $A_N$, the trace event in (17), the nome degree $D_N$, and the Fredholm label $m$ are different variables. The identities above connect their signed integrals with controlled errors; they do not identify their domains term by term. A bound on the retained auxiliary tail or on the signed intermediate trace integral would control the actual finite corridor. Neither has been proved here.

## Scope and verification

The new analytic step is the $L^1$ Cauchy estimate (8), including uniform transfer to trace restrictions and the actual finite polynomial. The exponentially accurate bridge (24) combines that finite reconstruction with the independently derived batch-43 Laguerre theorem, keeping the normalization explicit. All numerical inequalities are taken from existing complete-mode interval certificates in batch 42; none was replaced by a finite-mode or angular-grid assumption. The new upper-sector estimate is analytic and is documented separately. No new numerical worker was used in this derivation.

A separate analytical check within this batch found no error in the strengthened circle estimate, the $L^1$ Cauchy step, the $\log^+$ rate comparison, the stable-product normalization, or the extension of the trace-cap estimate to the linear cutoff. Local links and display-math delimiter pairing were also checked. These checks do not independently rerun the inherited numerical certificates or settle the remaining signed integral.

The result uses the full source on the specified one-nome curve. It does not prove a marked analytic neighborhood, convergence of the infinite Fredholm sum at the physical point, confinement, or the original coefficient-window entropy formula. Its remaining quantity is an actual finite signed object with an explicit physical error, and its extreme first-trace and upper-sector parts have now been controlled.
