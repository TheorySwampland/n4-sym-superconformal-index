# Exact-wall divisor occupation

Batch 61. The complete 200-site residue recursion has a sharper Taylor budget once its physical zeros are retained together with its poles. Its terminal occupation must also contain extensive populations of both signs. These are restrictions on the full signed recurrence, not estimates for a selected residue family. The divisor form is strongly indefinite, so these restrictions do not give a pressure bound or a nonvanishing theorem.

The input is the complete wall interaction and lifted kernel-polynomial representation in [the signed period recursion](exact-wall-signed-period-recursion-60.md). Keep

\[
 G=\{\pm p^a:0\le a<100\},\qquad R=p^{100},\qquad q=-p^{50},
 \qquad b=-p^2.
 \tag{1}
\]

All site labels are taken modulo \(R\). The final root remains \(g_N=1\), and the original nested representatives and Cartan normalization are unchanged.

## Divisor

Let \(v(g)=\operatorname{ord}_{z=g}W(z)\), with zeros positive and poles negative. Directly from the complete theta quotient,

\[
\begin{aligned}
 v_+(a):=v(p^a)
 &=4-3A(a)+\delta_{a,0},\\
 v_-(a):=v(-p^a)
 &=-3A(a-50)+\delta_{a,50},\\
 A(a)&=\mathbf 1_{\{0,\ldots,33,67,\ldots,99\}}(a).
\end{aligned}
\tag{2}
\]

Indeed \(\theta(z;p)^4\) gives four zeros at each positive site. The second numerator gives four more at \(1\) and four at \(-p^{50}\). The denominator gives order six at those two sites and order three at the remaining sites in the two indicated 67-site intervals. Thus \(v_+(0)=2\), \(v_+=1\) on the other 66 sites of \(A\), and \(v_+=4\) on its 33-site complement. The negative sites have order \(-3\) at \(17\le a\le83\), except for order \(-2\) at \(a=50\), and order zero elsewhere. In particular,

\[
 \sum_a v_+(a)=200,
 \qquad \sum_a v_-(a)=-200,
 \qquad v_-(a+50)=v_+(a)-4.
 \tag{3}
\]

No factor of \(W\) has been separated from the original period.

## Occupation form

Let \(n_{+,a}\) and \(n_{-,a}\) count all \(N\) original labels at \(p^a\) and \(-p^a\), including the fixed root. Fold the two sites in each \(q\)-orbit together:

\[
 u_a=n_{+,a}+n_{-,a+50},\qquad
 N_\pm=\sum_a n_{\pm,a},\qquad
 D=N_+-N_-,\qquad \sum_a u_a=N.
 \tag{4}
\]

Write \(B(a)=1-A(a)=\mathbf1_{\{34,\ldots,66\}}(a)\). The total homogeneous divisor degree of the full physical pair product at this site assignment is

\[
 V(n)=\sum_{i<j}v(g_i/g_j)
 =\frac12\left[
 -N^2+2D^2+\sum_a u_a^2
 +3\sum_{a,b}B(a-b)u_au_b-2N
 \right].
 \tag{5}
\]

Both double sums here are ordered sums. To verify (5), two labels of the same sign contribute \(v_+(a-b)\) in the folded coordinates, while two of opposite signs contribute \(v_+(a-b)-4\). Hence the ordered quadratic form before removing its diagonal is

\[
 \sum_{a,b}u_au_bv_+(a-b)-8N_+N_-
 =-N^2+2D^2+\sum_a u_a^2+3\sum_{a,b}B(a-b)u_au_b.
 \tag{6}
\]

The removed diagonal is \(Nv(1)=2N\). The distribution of the sign difference among individual \(q\)-orbits drops out; only its global sum \(D\) remains.

## Sharp occupation inequality

Consider the graph on \(\mathbb Z/100\mathbb Z\) whose edges have difference in \(\{34,\ldots,66\}\). Every independent set is contained in an arc of 34 consecutive vertices. For a proof, translate one occupied vertex to zero. All other occupied vertices are then among \(1,\ldots,33\) and \(-1,\ldots,-33\). If both sides occur, their largest positive distances \(a\) and \(b\) satisfy \(a+b\le33\): otherwise their sum lies between 34 and 66 and they form an edge. Thus the entire independent set fits in an arc of length 33. Conversely such an arc is independent. The independence number is exactly 34.

For nonnegative real occupations define

\[
 Q(u)=\sum_a u_a^2+3\sum_{a,b}B(a-b)u_au_b.
 \tag{7}
\]

If adjacent vertices carry positive masses \(s,t\), hold their sum and all other masses fixed. As one mass varies, the part of \(Q\) involving the pair is \(s^2+t^2+6st\), plus a linear function. Its second derivative at fixed \(s+t\) is \(-8\). Its minimum is therefore at an endpoint, where one of these two occupied vertices disappears. Repeating this operation leaves an independent support without increasing \(Q\). On such a support, Cauchy's inequality gives

\[
 \boxed{Q(u)\ge \frac{N^2}{34}.}
 \tag{8}
\]

Equality for positive real total mass requires a uniform distribution on 34 consecutive vertices. The same mass-merging proof works for integer occupations, since both endpoints are integers. If

\[
 N=34m+r,\qquad 0\le r<34,\qquad
 F_{34}(N)=(34-r)m^2+r(m+1)^2,
 \tag{9}
\]

then the exact integer bound is

\[
 \boxed{Q(u)\ge F_{34}(N),\qquad
 V(n)\ge -\frac{N^2-F_{34}(N)}2+D^2-N.}
 \tag{10}
\]

The occupation bound is attained by assigning \(m\) or \(m+1\) labels to 34 consecutive folded sites. Their two signs can be allocated in any way having the specified admissible \(N_+,N_-\). A translated supporting arc can include the fixed positive root whenever \(N_+\ge1\). Thus (10) is a sharp divisor bound; it does not assert that the corresponding iterated residue is nonzero.

## Complete residue consequence

The lifted form of every terminal path is an \((N-1)\)-variable iterated logarithmic residue of the original physical pair product times a polynomial in undifferentiated kernels, of total kernel degree at most \(N-1\). Set \(z_i=g_i e^{t_i}\), with \(t_N=0\). Every physical factor has the form

\[
 W\bigl((g_i/g_j)e^{t_i-t_j}\bigr)
 =(t_i-t_j)^{v(g_i/g_j)}H_{g_i/g_j}(t_i-t_j),
 \qquad H_g(0)\ne0.
 \tag{11}
\]

The functions \(H_g\) are analytic locally. A kernel has at most one simple pole, and only at its anchor site. For a lifted kernel monomial let \(K\) be its total local pole degree. Then \(0\le K\le N-1\). After all the physical zero and pole powers and kernel pole powers are extracted, the homogeneous prefactor has degree \(V(n)-K\). An iterated logarithmic residue selects total degree \(-(N-1)\), even when the nested Laurent expansion contains ratios of local linear forms. Consequently the required total regular Taylor degree is exactly

\[
 J=K-V(n)-(N-1)
 \tag{12}
\]

if this is nonnegative; otherwise that monomial contributes zero. This scaling argument is applied before expanding derivative residues, so it retains all their cancellations. It implies the full-state selection rule

\[
 \boxed{V(n)\le0}
 \tag{13}
\]

for any nonzero terminal contribution, and the improved uniform regular Taylor budget

\[
 \boxed{
 J\le -V(n)
 \le \frac{N^2-F_{34}(N)}2-D^2+N
 \le \frac{33}{68}N^2-D^2+N.
 }
 \tag{14}
\]

Taking the integer part of the last expression is understood. This refines the previous sufficient budget \(3\binom N2\) by extracting the known zeros as well as the poles before applying the lifted-degree argument. It concerns the Taylor data of the resulting analytic \(H_g\). If tables are instead stored with only poles removed, at most four additional orders recover these data, because \(\max_g v(g)=4\). It is not a bound on the number of operations or intermediate derivatives in an expanded recursion. The torsion-point tables of the analytic \(H_g\) and regularized kernels through (14) suffice for every terminal path; paths and their inherited representative shifts still have to be summed with their actual signs.

Combining (10) and (13) gives

\[
 D^2\le \frac{N^2-F_{34}(N)}2+N,
 \qquad
 \min(N_+,N_-)
 \ge\frac12\left[N-\sqrt{\frac{N^2-F_{34}(N)}2+N}\right].
 \tag{15}
\]

In particular every contributing large-rank occupation has

\[
 \liminf\frac{\min(N_+,N_-)}N
 \ge\frac{1-\sqrt{33/68}}2
 =0.1516847269\ldots.
 \tag{16}
\]

The statement applies to any sequence of nonzero terminal paths. It excludes a vanishing population of either sign without estimating individual path magnitudes. If a path has no kernel pole at its terminal assignment, (12) strengthens its selection rule to \(V(n)\le-(N-1)\).

## Fourier structure

The divisor form also shows why a positive quadratic norm does not follow. On the character \(\chi_{m,\sigma}(\eta p^a)=\sigma^{(1-\eta)/2}e^{2\pi ima/100}\), with \(m=0,\ldots,99\) and \(\sigma=\pm1\), its convolution eigenvalue is

\[
 \lambda_{m,\sigma}
 =400\mathbf1_{m=0}
 +\bigl[1+\sigma(-1)^m\bigr]\bigl(1-3d_m\bigr),
 \quad
 d_0=67,
 \quad
 d_m=\frac{\sin(67\pi m/100)}{\sin(\pi m/100)}\quad(m\ne0).
 \tag{17}
\]

At \(m=0\), the uniform eigenvalue is zero and the sign-character eigenvalue is 400. For every nonzero \(m\), one sector vanishes and the other has eigenvalue \(2(1-3d_m)\). Its sign can be read exactly. For \(m=3k\), \(1\le k\le33\), and \(m=3k+1\), \(0\le k\le32\), respectively,

\[
 d_{3k}=\frac{1}{3-4\sin^2(\pi k/100)}>\frac13,
 \qquad
 d_{3k+1}=\frac{1}{3-4\sin^2(\pi(33-k)/100)}>\frac13.
 \tag{18}
\]

For \(m=3k+2\), \(0\le k\le32\), one has
\(d_m=-\sin(\pi(66-k)/100)/\sin(\pi(3k+2)/100)<0\).
Thus the exact inertia, in the order positive, negative, zero, is

\[
 \boxed{(34,66,100).}
 \tag{19}
\]

The 99 nonconstant null characters are exactly the characters anti-invariant under multiplication by \(q\) other than the sign character; the other null direction is the uniform occupation. This agrees with (5), where only \(u\) and the one global imbalance \(D\) remain.

Uniform occupation on all 200 sites has \(D=0\), \(Q=N^2\), and \(V=-N\) whenever the integral occupations are available. Such a state needs at most linear Taylor degree. In contrast, balanced occupations on 34 consecutive folded sites reach \(V=-33N^2/68-N\) when \(68\) divides \(N\). Thus the full allowed divisor geometry still permits quadratic regular Taylor orders. The selection rule alone neither restricts all states to the uniform null direction nor removes the large signed jets.

More generally, remove the largest uniform complete-group population:

\[
 m_0=\min_{g\in G}n_g,\qquad n_g=m_0+r_g,
 \qquad M=\sum_g r_g=N-200m_0.
 \tag{20}
\]

The convolution matrix annihilates the uniform vector by (3), and this removed population has equal signs. Therefore

\[
 V(n)=V(r)-200m_0,\qquad
 \boxed{J\le\frac{M^2-F_{34}(M)}2-D^2+N.}
 \tag{21}
\]

This isolates the quadratic Taylor cost in the residual occupation, while retaining all \(N-1\) integrations and their kernel degree. It does not integrate the removed blocks. Their transverse rational residues and the complete signed assembly still require an actual contraction estimate for any pressure conclusion.

## Maximal neutral suboccupation

Uniform complete-group peeling is not optimal when some individual sites are empty. Let \(\mathsf V\) denote the 200-site convolution matrix of (17). Its exact nullspace gives the following characterization of a nonnegative integer neutral occupation \(\nu\):

\[
 \boxed{
 \mathsf V\nu=0
 \quad\Longleftrightarrow\quad
 \nu_{+,a}+\nu_{-,a+50}=L\ \text{for every }a,
 \qquad \sum_a\nu_{+,a}=\sum_a\nu_{-,a}=50L
 }
 \tag{22}
\]

for a nonnegative integer \(L\). Indeed all nonconstant \(q\)-invariant Fourier modes and the sign character must vanish, and these are exactly the two displayed conditions. Its total mass is \(|\nu|=100L\).

There is an explicit finite test for whether such a neutral occupation fits below a given state \(n\). Write \(t_a=\nu_{+,a}\), so \(\nu_{-,a+50}=L-t_a\). Its capacity and balance constraints are

\[
 \max(0,L-n_{-,a+50})\le t_a\le\min(L,n_{+,a}),
 \qquad \sum_a t_a=50L.
 \tag{23}
\]

These integer intervals admit the required sum if and only if

\[
 \boxed{
 L\le\min_a u_a,\qquad
 \sum_a\min(L,n_{+,a})\ge50L,\qquad
 \sum_a\min(L,n_{-,a})\ge50L.
 }
 \tag{24}
\]

The first inequality makes each interval nonempty. The other two are exactly the upper-sum and lower-sum conditions. Start at every lower endpoint and distribute the remaining integer mass up to the upper endpoints to construct \(\nu\). The feasible values of \(L\) form an initial integer interval: the ratios \(\min(L,c)/L\) are nonincreasing for \(L>0\). Thus its largest value \(L_*\) can also be found by a finite monotone search through \(0\le L\le\lfloor N/100\rfloor\).

Set \(r=n-\nu\) using any maximal choice, and \(M=N-100L_*\). Since \(\mathsf V\nu=0\) and the removed population is balanced,

\[
 \boxed{
 V(n)=V(r)-100L_*,\qquad
 J\le\frac{M^2-F_{34}(M)}2-D^2+N.
 }
 \tag{25}
\]

This is the smallest residual mass obtainable by subtracting a nonnegative integer vector in the full divisor nullspace. For example, take one occupied site from each of the 100 \(q\)-orbits, with 50 positive and 50 negative choices. Every unchosen site is empty, yet the whole occupation is neutral and \(M=0\). Uniform complete-group peeling would remove nothing.

The [neutral occupation compression](exact-wall-neutral-occupation-compression-61.md) proves that the corresponding full orbit product is constant and removes this general neutral mass from the normalized analytic Taylor data. Equations (24)–(25) make that compression constructive for every terminal occupation. They still retain the original number of integrations, kernel marks, and homogeneous rational residue functional.
