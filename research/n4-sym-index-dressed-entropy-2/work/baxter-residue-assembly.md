# Complete finite-rank Baxter residue assembly

Date: 2026-10-28. Ninth analytic batch. Status: complete rank-first meromorphic residue identity and exact symmetrized contact cancellation. The resulting signed source traces remain unevaluated at the required quadratic rate.

The Baxter insertion has a normally meromorphic continuation after the physical length restriction is imposed. Every pole is supported on an actual boundary corner of a Macdonald shape. Its complete residue factors into two finite-rank multipliers, with the original signed source coefficient still coupling the two shapes. An ordered sum over all such residues reconstructs the physical trace from an explicit finite-length endpoint. No outer boundary or long-shape continuation is omitted.

The complete Hall–Littlewood packet also cancels the bare vertex pole at a derivative-nome contact. Consequently one complete packet has a common-circle representation at every packet size; the earlier six-vertex limitation concerned the bare nested product. Products and inverses of packets still require their cross-packet contacts.

These are identities for the complete signed assembly, not a pressure bound inferred from the unweighted packet or a positive kernel. Neither the full pressure below $27/1000$ at transverse radius $1/4$ nor the alternative allowance at $2/9$ is established.

The [unit entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The exact finite-rank trace and its convergence are those of [signed-row-resummation.md](signed-row-resummation.md); the spectral Baxter ratio and vertex conventions are from [signed-row-vertex.md](signed-row-vertex.md). No report or earlier companion is modified.

## Physical trace before continuation

Keep the original fugacities and source

\[
q=xuv/p,\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\tag{1}
\]

Let $a_\lambda=[P_\lambda]T_HP_\lambda$ for the stable Macdonald basis with parameters $(p,x)$. The original SU index is

\[
I_N=\frac{R_N(p,x)e^{-G}}{D_N(x)}\,\mathcal T_N(1),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j),
\]
\[
\mathcal T_N(z)
=\sum_{\ell(\lambda)\le N}d_{z;N,\lambda}a_\lambda,
\qquad
d_{z;N,\lambda}
=\prod_{(i,j)\in\lambda}
\frac{1-zp^{j-1}x^{N-i+1}}
{1-zp^jx^{N-i}}.
\tag{2}
\]

Thus the spectral content parameter of the earlier Baxter formula is $y=zx^N$. The length restriction in (2) is imposed first. All source degrees and all physical derivative orders remain present in $a_\lambda$.

Use the legal anisotropic radii

\[
|u|=|v|=a=\frac14,\qquad |p|=P=\frac45,
\qquad |x|=r<1,\qquad |q|\le b:=a^2/P<a.
\tag{3}
\]

All phases are free. The angular radius has zero linear Cauchy cost at the spin-zero target. The previously proved bounds give $|H_m|\le(41/59)^m$, and $(41/59)/P=205/236<1$.

When distinct poles are convenient, one may take the explicit slow scalar radius

\[
L_N=\lceil\log(N+e)\rceil+\sqrt2,
\qquad r_N=P^{1/L_N}.
\tag{4}
\]

Then $r_N\to1$, the scalar Cauchy cost vanishes, and an equality $P^s r_N^t=1$ with integers $s,t$ forces $s=t=0$. Consequently all pole moduli below are distinct independently of the phases. The reference and SU prefactors in (2) have subquadratic logarithmic cost on (4).

## Normally meromorphic finite-rank family

The only possible poles of (2) are

\[
z_{i,k}=x^{i-N}p^{-k},
\qquad 1\le i\le N,\quad k\ge1.
\tag{5}
\]

They form a locally finite set. In particular, every shape of length at most $N$ has the common analytic disk $|z|<1/P$, including the physical point $z=1$. The accumulating poles of an unrestricted all-length family do not occur in this rank-first problem.

For fixed $N$, let $K$ be a compact set avoiding (5). Uniformly in every row length $\lambda_i$, each row of

\[
\frac{d_{z;N,\lambda}}{d_{1;N,\lambda}}
=\prod_{i=1}^N
\frac{(zx^{N-i+1};p)_{\lambda_i}}
{(x^{N-i+1};p)_{\lambda_i}}
\frac{(px^{N-i};p)_{\lambda_i}}
{(zpx^{N-i};p)_{\lambda_i}}
\tag{6}
\]

is bounded on $K$. Indeed, the corresponding infinite $p$-products converge uniformly there, and the denominator products are nonzero; their finite initial segments are also bounded away from zero. The absolute convergence of $\sum_\lambda|d_{1;N,\lambda}a_\lambda|$ therefore proves normal convergence of (2) on $K$.

Multiplying by $1-z/z_{i,k}$ gives the same local argument at one distinct pole. Hence $\mathcal T_N$ is normally meromorphic, its poles are at most simple, and each residue may be taken through the complete signed shape sum. At coincident exceptional parameters the grouped identity is obtained by meromorphic continuation; individual simple-pole labels should then be grouped before taking the limit.

## Exact corner cancellation

At the candidate pole $z_{i,k}$, the denominator factor from cell $(i,k)$ equals the numerator factor from cell $(i+1,k+1)$. They cancel whenever the latter cell is present. Thus a nonzero residue requires exactly

\[
\lambda_i\ge k\ge\lambda_{i+1},
\qquad \lambda_{N+1}=0.
\tag{7}
\]

Every such shape has the unique form

\[
\lambda=(k+\alpha_1,\ldots,k+\alpha_i,\beta_1,\beta_2,\ldots),
\]
\[
\ell(\alpha)\le i,\qquad \beta_1\le k,\qquad
\ell(\beta)\le N-i.
\tag{8}
\]

The rectangle $(k^i)$ is the contact block. The east part is $\alpha$, while the south part $\beta$ lies in a finite $(N-i)\times k$ rectangle.

For a rank-$i$ rectangle define

\[
\mathscr D_{i,k}(w)
=\prod_{h=0}^{i-1}\frac{(wx^{h+1};p)_k}{(wpx^h;p)_k}.
\]

Cancellation of its common two-dimensional product factors gives

\[
\boxed{
\mathscr D_{i,k}(w)
=\frac{(wx;x)_i\,(wx^ip;p)_{k-1}}
{(wp;p)_k\,(wp^kx;x)_{i-1}}.}
\tag{9}
\]

Its residue at $w=p^{-k}$ is

\[
\boxed{
\mathfrak r_{i,k}
:=-p^{-k}
\frac{(p^{-k}x;x)_i\,(x^ip^{1-k};p)_{k-1}}
{(p^{1-k};p)_{k-1}\,(x;x)_{i-1}}.}
\tag{10}
\]

Empty products in (9)–(10) equal one. This fixes the residue orientation and normalization.

At $z=z_{i,k}$, the east factors of (2) become $d_{i,\alpha}(p,x)$, the usual physical rank-$i$ multiplier. For a south cell $(b,j)\in\beta$, its factor becomes

\[
\frac{1-p^{j-1-k}x^{1-b}}{1-p^{j-k}x^{-b}}
=\frac xp\,
\frac{1-p^{k+1-j}x^{b-1}}{1-p^{k-j}x^b}.
\tag{11}
\]

After transposition of $\beta$, the last ratio is the rank-$k$ multiplier with swapped Macdonald parameters. Since the rectangle variable is $w=zx^{N-i}$, the complete pole formula is

\[
\boxed{
\operatorname*{Res}_{z=z_{i,k}}d_{z;N,\lambda}
=x^{i-N}\mathfrak r_{i,k}\,
d_{i,\alpha}(p,x)
\left(\frac xp\right)^{|\beta|}
d_{k,\beta'}(x,p).}
\tag{12}
\]

The swapped factor in (12) is an exact finite product. No simultaneous positive metric or estimate at swapped parameters is assumed.

Define the complete coupled corner current

\[
\boxed{
\mathscr S_{N;i,k}
=\sum_{\substack{\ell(\alpha)\le i\\
\beta_1\le k,\ \ell(\beta)\le N-i}}
d_{i,\alpha}(p,x)
\left(\frac xp\right)^{|\beta|}
d_{k,\beta'}(x,p)
a_{(k+\alpha_1,\ldots,k+\alpha_i,\beta)}.}
\tag{13}
\]

Normal meromorphic convergence proves absolute convergence of this residue sum at fixed $N,i,k$. The source coefficient in (13) is kept whole and couples the two partitions. Equations (7)–(13) give

\[
\operatorname*{Res}_{z=z_{i,k}}\mathcal T_N(z)
=x^{i-N}\mathfrak r_{i,k}\mathscr S_{N;i,k}.
\tag{14}
\]

Thus no isolated rectangle is substituted for a complete contact. Every corner, east continuation, and allowed south continuation is included.

## Complete mixed-rank norm

The whole residue weight, including both shapes, has a known super-Macdonald interpretation. Write $\mathcal N_i(\alpha;p,x)$ for the unnormalized finite-variable Macdonald norm and $b_\lambda$ for the inverse stable norm. For the shape (8), [Atai–Hallnäs–Langmann, Theorem 3.1, equation (48)](https://arxiv.org/pdf/2103.07400#page=12) gives

\[
\mathcal N_{i,k}^{\rm super}(\lambda;p,x)
=\left(\frac xp\right)^{|\beta|}
\frac{b_\alpha(p,x)b_{\beta'}(x,p)}{b_\lambda(p,x)}
\mathcal N_i(\alpha;p,x)\mathcal N_k(\beta';x,p).
\]

Since $d_{i,\alpha}=b_\alpha\mathcal N_i(\alpha)/\mathcal N_i(0)$, the exact coupled weight in (13) is

\[
d_{i,\alpha}(p,x)\left(\frac xp\right)^{|\beta|}d_{k,\beta'}(x,p)
=\frac{b_\lambda(p,x)\mathcal N_{i,k}^{\rm super}(\lambda;p,x)}
{\mathcal N_i(0;p,x)\mathcal N_k(0;x,p)}.
\]

This identifies a complete mixed-rank norm rather than two independent source traces. The original finite-rank condition remains the additional restriction $\beta'_1\le N-i$; it is not part of the unrestricted super-Macdonald hook condition. The source $a_\lambda$ and this restriction must both remain in any super-Cauchy resummation of (13).

The paper explicitly extends its orthogonality and norm formulas to complex parameters using the bilinear inverse-variable pairing in [Section 5, equation (73)](https://arxiv.org/pdf/2103.07400#page=22). It does not provide Hermitian positivity at the physical complex phases. Its contour realization also uses separated species radii; replacing them by coincident circles can add a contact term.

## Endpoint and complete ordered residue sum

The endpoint can be justified without continuing to longer shapes. Assume eventually $r\ge r_0>P$, with fixed $r_0$. Put $R=r/P>1$. For fixed $N$, choose $\tau_N\in[0,1]$ such that

\[
\operatorname{dist}\left(\tau_N-h\frac{\log r}{\log P},\mathbb Z\right)
\ge\frac1{4N},\qquad 0\le h<N.
\tag{15}
\]

Such a choice exists: the excluded $N$ arcs on $\mathbb R/\mathbb Z$ have total length at most $1/2$. Set $\rho_M=P^{-M-\tau_N}$ and use the circles $|z|=\rho_M$.

There is a uniform bound on these circles,

\[
\boxed{
|d_{z;N,\lambda}|
\le\exp[O_{P,r_0}(N\log(N+1))]\,R^{|\lambda|}.}
\tag{16}
\]

Here the constant is independent of $M$, the partition degree, and every phase. To prove it, write one row as a product of factors $(1-(x/p)w)/(1-w)$, where successive $|w|$ differ by $P$. After dividing each factor by $R$, its modulus is at most

\[
\frac{R^{-1}+|w|}{|1-|w||}.
\]

For $|w|$ sufficiently small, with threshold depending only on $r_0/P>1$, this is at most one. For $|w|\ge2$, the product is bounded by a constant depending only on $P$, since the sum of $|w|^{-1}$ is geometric. The remaining annulus contains only $O_{P,r_0}(1)$ factors per row. Condition (15) bounds their denominators below by $c_P/N$, so their product is at most a fixed power of $C_PN$. Multiplying the $N$ row bounds proves (16).

The required degree majorant is also convergent:

\[
\sum_{\ell(\lambda)\le N}R^{|\lambda|}|a_\lambda|<\infty,
\qquad Ra\le a/P<1.
\tag{17}
\]

For an explicit justification, each positive and negative physical letter of $RV$ is bounded by the positive alphabet with power sums $8(Ra)^m/(1-b^m)$. The Schur comparison of the complete-row proof, now using $F_\lambda(P,1)$, gives the finite constant

\[
\mathcal C_R
=16\sum_{\substack{m\ge1\\m\ \mathrm{odd}}}
\frac{(Ra)^m}{m(1-b^m)(1-P^m)^2}<\infty.
\]

The uncanceled pure-$x$ hook factors number at most $N$, and every positive-$p$ hook product is bounded below by $(P;P)_\infty$ per row. Therefore

\[
\sum_{\ell(\lambda)\le N}R^{|\lambda|}|a_\lambda|
\le(1-r)^{-N}(P;P)_\infty^{-2N}
e^{\mathcal C_RN^2}.
\tag{18}
\]

This estimate is used only to justify the exact assembly, not as a pressure certificate.

For each fixed shape, $d_{z;N,\lambda}\to(x/p)^{|\lambda|}$ as $z\to\infty$. Equations (16)–(18) permit dominated convergence on the circles above. The actual endpoint is

\[
\boxed{
\mathcal T_N^{\infty}
=\sum_{\ell(\lambda)\le N}
\left(\frac xp\right)^{|\lambda|}a_\lambda
=\operatorname{Tr}\left(\Pi_NT_{(x/p)H}\right),}
\tag{19}
\]

where $\Pi_N$ is the stable Macdonald length projection. It retains the finite-length source compression. It is not the unrestricted stable product and is not the unweighted $\mathcal A(0)$ trace.

The residue theorem now gives the complete signed identity

\[
\boxed{
\mathcal T_N(1)
=\mathcal T_N^{\infty}
-\lim_{M\to\infty}
\sum_{\substack{1\le i\le N,\ k\ge1\\|z_{i,k}|<\rho_M}}
\frac{x^{i-N}\mathfrak r_{i,k}}
{x^{i-N}p^{-k}-1}\,\mathscr S_{N;i,k}.}
\tag{20}
\]

Indeed the outer contour integral of $\mathcal T_N(z)/(z-1)$ tends to (19). The pole order in (20) is prescribed by the indicated circles. No absolute convergence of the outer sum over all contacts is claimed or required. Replacing it by independent absolute contact bounds would be an additional operation.

Equations (13), (19), and (20), multiplied by the unchanged SU prefactor in (2), constitute a complete finite-rank residue assembly. Every source degree and every rank layer has already been summed within its specified current. The remaining task is its signed large-rank estimate.

## Complete column contact and the return term

The bottom contact $i=N$ has no south partition. Its complete source current is

\[
\mathscr S_{N;N,k}
=\sum_{\ell(\mu)\le N}d_{N,\mu}\,
a_{\mu+(k^N)}.
\tag{21}
\]

The finite-variable identity
$P_{\mu+(k^N)}(Z)=(\det Z)^kP_\mu(Z)$
does not make (21) a scalar multiple of the original trace. The exact return term can be displayed.

Let $b_\mu=\langle P_\mu,P_\mu\rangle_{\rm Mac}^{-1}$ and let $\langle\cdot\rangle_{N,\mathrm{ref}}$ be the normalized finite Macdonald reference functional. Its norm relation is

\[
\langle P_\mu(Z)P_\mu(Z^{-1})\rangle_{N,\mathrm{ref}}
=d_{N,\mu}/b_\mu.
\]

This finite norm is unchanged by a full determinant shift. Write

\[
\Pi_A(X,Y)
=\exp\left(\sum_{m\ge1}\frac{A_m}{m}p_m(X)p_m(Y)\right)
=\sum_\mu b_\mu P_\mu(X)P_\mu(Y).
\tag{22}
\]

When $Y$ has $N$ variables, only $\ell(\mu)\le N$ occurs. The stable Macdonald section of multiplication by $e_N^k$ is

\[
\Pi_N\left[e_N(X)^k\Pi_A(X,Y)\right]
=\sum_{\ell(\mu)\le N}
b_\mu P_{\mu+(k^N)}(X)P_\mu(Y).
\tag{23}
\]

Applying the physical substitution before the final finite-variable evaluation gives the exact Ward relation

\[
\boxed{\mathscr S_{N;N,k}=\mathscr W_{N,k}-\mathscr C_{N,k},}
\tag{24}
\]
\[
\mathscr W_{N,k}
=\left\langle(\det Z)^{-k}e_N[HZ]^k
\Pi_A(HZ,Z^{-1})\right\rangle_{N,\mathrm{ref}},
\]
\[
\mathscr C_{N,k}
=\left\langle(\det Z)^{-k}
\left[T_H(1-\Pi_N)
\{e_N(X)^k\Pi_A(X,Z^{-1})\}\right]_{X=Z}
\right\rangle_{N,\mathrm{ref}}.
\tag{25}
\]

The first term has an explicit determinant insertion in the complete source kernel. The second is the contribution that leaves the finite-length section before the physical substitution and can return afterward. Equations (23)–(25) first hold coefficientwise in an auxiliary source marker. The absolutely convergent left side of (21) and the explicit first term provide their completed physical continuation; no separately convergent unrestricted long-shape expansion is assumed for $\mathscr C$.

The correction is not identically zero. For $N=k=1$, replace $H_m$ temporarily by $z^mH_m$. The coefficient of $z^2$ in $\mathscr C_{1,1}$ is

\[
\boxed{[z^2]\mathscr C_{1,1}
=\frac{1-x^2}{2(1-px)}(H_1^2-H_2).}
\tag{26}
\]

This follows from the two degree-two Macdonald diagonal coefficients

\[
a_{(2)}=\alpha H_1^2+\beta H_2,\qquad
a_{(1,1)}=\beta H_1^2+\alpha H_2,
\]
\[
\alpha=\frac{(1-x)(1+p)}{2(1-px)},\qquad
\beta=\frac{(1+x)(1-p)}{2(1-px)},\qquad\alpha+\beta=1.
\tag{27}
\]

Thus a factor $(\eta/P)^{kN}$ cannot be extracted from (21) merely from its minimum degree and the finite-variable determinant identity.

The return term also need not cancel after completing the contact sum. For $N=1$, only $k=1,2$ contacts contribute to source degree two. Write $t_k=\mathfrak r_{1,k}/(1-p^{-k})$, the contact coefficient with the sign used in (20). The degree-two partial fraction identity gives

\[
t_1b_{(1)}+t_2=b_{(2)}-(x/p)^2,
\qquad b_{(j)}=\frac{(x;p)_j}{(p;p)_j}.
\]

Using (26) and $[z^2]\mathscr C_{1,2}=\beta(H_1^2-H_2)$, the sum of every return term at that degree is

\[
\beta(H_1^2-H_2)\left[b_{(2)}-(x/p)^2\right],
\]

which is generically nonzero at the physical source. Thus replacing all completed column currents by their determinant-insertion terms while keeping the correct finite-length endpoint already changes the answer at degree two. This exact diagnostic does not exclude a more elaborate collective cancellation with an additional endpoint correction.

The coupled east/south source in (13) also has no general termwise product factorization. For example, $H_1=0$ is compatible with the physical radii: choose phases of $u,v$ so $u+v=uv(1+x/p)$. Then $H_2=-2uv/(1+q)\ne0$. Away from the exceptional zero factors in (27), both $a_{(2)}$ and $a_{(1,1)}$ are nonzero, whereas $a_{(1)}=0$. The $2\times2$ source array with labels $(1+\alpha,\beta)$, $\alpha,\beta\in\{0,1\}$ therefore cannot have rank one: its minor $a_{(1)}a_{(2,1)}-a_{(2)}a_{(1,1)}$ is nonzero. This rules out that termwise Cauchy separation, not a more collective signed identity.

## Correct Hall–Littlewood packet contour

Use the vertex $\xi(z)$ and operators $\mathcal A^{(k)}$ of the earlier [vertex note](signed-row-vertex.md). Their convention is the one in [Nazarov–Sklyanin, equations (1.25)–(1.26)](https://arxiv.org/pdf/1212.2960#page=8). Let

\[
\Delta_x(Z)=\prod_{i\ne j}\frac{1-z_i/z_j}{1-xz_i/z_j},
\]
\[
\mathcal B_k
=\frac1{k!(1-x)^k}
\operatorname{CT}_Z\left[\Delta_x(Z)
:\xi(z_1)\cdots\xi(z_k):\right],\qquad \mathcal B_0=1.
\tag{28}
\]

The colons place all creation operators before all annihilation operators. Expanding the two normal factors in the Hall–Littlewood Cauchy basis and using the finite $k$-variable norm gives the exact identity

\[
\mathcal B_k
=\sum_{\ell(\lambda)\le k}
\frac{p^{-|\lambda|}Q_\lambda P_\lambda^*}
{(x;x)_{k-\ell(\lambda)}}.
\tag{29}
\]

Inverting this finite convolution by the Euler product yields

\[
\boxed{
\mathcal A^{(k)}
=\sum_{j=0}^k
\frac{(-1)^jx^{j(j-1)/2}}{(x;x)_j}\,
\mathcal B_{k-j}.}
\tag{30}
\]

This identity keeps the exact Hall–Littlewood symmetrizer and its subtraction of shorter lengths.

For an ordered pair $w=z_j/z_i$, the bare vertex commutator factor is

\[
\mathscr L(w)
=\frac{(1-w)(1-xw/p)}{(1-w/p)(1-xw)}.
\]

The complete pair factor when (28) is expressed using an ordered vertex product is

\[
\boxed{
\frac{\Delta_{x,\mathrm{pair}}(w)}{\mathscr L(w)}
=\frac{(1-w^{-1})(1-w/p)}
{(1-x/w)(1-xw/p)}.}
\tag{31}
\]

Its zero at $w=p$ cancels the pole of the bare vertex OPE. The apparent pole at $w=p/x$ cancels the corresponding OPE zero. After the entire normal product is assembled, the pair denominator is just that of $\Delta_x$, with the scalar contacts $w=x,x^{-1}$. A bare $p$-string residue cannot be retained as a contact of one complete packet while discarding its symmetrizer.

## All-size thermal packet and the remaining inverse

Define the exact physical thermal ratio

\[
\Theta_m=\frac{H_m}{1-H_m}
=\frac{u^m+v^m-(uv)^m-q^m}{(1-u^m)(1-v^m)},
\qquad W_m=(p^{-m}-1)\Theta_m,
\]
\[
Z_H=\prod_{m\ge1}(1-H_m)^{-1}.
\tag{32}
\]

At (3), both $Z_H$ and the complete series defining $W$ are well controlled: $|W_m|=O_{a,P}((a/P)^m)$. Normal ordering and the oscillator trace therefore give, on common unit circles for every fixed $k$,

\[
\boxed{
\frac{\operatorname{Tr}(\mathcal B_kT_H)}{Z_H}
=\mathcal Z_k(W)
:=\frac1{k!(1-x)^k}\operatorname{CT}_Z
\Delta_x(Z)
\exp\left[
\sum_{m\ge1}\frac{(1-x^m)W_m}{m}
p_m(Z)p_m(Z^{-1})\right].}
\tag{33}
\]

Every source mode is present. For each fixed rank the integral is absolutely convergent in the strict chamber. Combining (30) and (33) evaluates the complete packet trace as the finite signed expression

\[
\boxed{
\frac{\operatorname{Tr}(\mathcal A^{(k)}T_H)}{Z_H}
=\sum_{j=0}^k
\frac{(-1)^jx^{j(j-1)/2}}{(x;x)_j}
\mathcal Z_{k-j}(W).}
\tag{34}
\]

Thus the direct common-circle construction itself does not stop at six insertions for a complete packet. The right side of (33) is a full auxiliary Hall–Littlewood rank current with source $x^m+(1-x^m)W_m$, not an independently small factor. The alternating combination in (34) must remain assembled.

For products of complete packets, the symmetrizer (28) applies inside each packet. OPE factors between different packets remain. In particular, (31) does not authorize deleting cross-packet contacts in a product or an inverse. The finite-$N$ Noumi inverse described by the operator companion retains these interactions; contracting its source-twisted kernel returns the original finite-rank Macdonald integral.

## Remaining pressure

The new results are the complete rank-first contact assembly (20), the coupled residue factorization (13), the explicit source return term (25), and the all-size symmetrized packet formula (34). They remove the need for an unsupported long-shape Taylor continuation or an isolated bare-vertex contact approximation.

They do not evaluate the signed sum in (20). Its endpoint retains $\Pi_N$, its corner currents retain the coupled physical $a_\lambda$, and its column recursion retains the return term. The auxiliary currents in (34) likewise have no established small-pressure estimate. Separate source eigenvalue bounds, minimum source degree, and the bound on the unweighted $\mathcal A(0)$ trace do not supply those missing estimates.

The original SU factor and every original charge remain in (2). A full signed bound on its complete bracket below the certified allowance would still decide the stated small-charge test; no such bound or counterexample follows here. No tighter row or hook cutoff, numerical rank sampling, independent review, shared-report edit, or commit was used.
