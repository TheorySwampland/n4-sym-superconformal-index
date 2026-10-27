# Pinched coefficient bound for the complete physical source

Date: 2026-10-27. Batch 62. Pinching the finite-head operator of [batch 61](scalar-full-source-finite-rank-trace-61.md) preserves its exact scalar trace and gives a bound for the complete original coefficient array. Put
\[
c_*=\frac{2\pi}{\sqrt3},
\qquad r_*=\sqrt{10}-3,
\qquad
s_{N,K}=\min\{N,\lfloor K/2\rfloor\}.
\]
For \(K\ge1\) and \(R\ge1\), the full signed physical source satisfies
\[
\boxed{
\|\mathcal D_K\mathsf O_{N,K}\|_{R,\le K;\mathrm{op}}
\le
eC_*(K+1)(R^2/r_*)^K
\exp[c_*s_{N,K}\sqrt K],
}
\tag{1}
\]
where \(C_*\) is the finite universal constant in (18) below. All original scalar powers, all source orders, the original relation \(q=xuv/p\), and the SU subtraction are retained. At \(R_N=e^{\kappa/N^2}\), \(K=O(N^2)\), the logarithm has a finite quadratic bound without a \(K\log K\) loss. It is not a subquadratic bound for the complete source.

There is a stronger statement for a growing auxiliary window. Keep original transverse degree \(H\le K=O(N^2)\), but retain boundary terms of weighted mode degree \(D\le L=o(N^2)\). Their complete contribution, including the SU factor and the original signed composition assembly, has coefficient norm \(e^{o(N^2)}\). Thus only macroscopic boundary degree can carry quadratic pressure in this representation.

The proof uses an exact particle–hole identity, an all-mode sector bound, and coefficient majorants after the physical substitution. A degree-two example also shows why a rank-independent bound on the unpinched common-head representative is the wrong intermediate target.

The [coefficient-window application](scalar-full-source-window-upper-62.md) uses the complete bound with the original charge window and scalar normalization.

## Physical operator and pinching

Use the complete residual letter and original grading
\[
g=(1-x)h,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p,
\qquad H=b+c+d.
\tag{2}
\]
Every monomial of \(h_m\), its \(m\)-th Adams substitution, has \(H\ge m\).

The operators from batch 61 are
\[
\mathsf A_m=d\Gamma(S^m),\qquad
\delta_m(T)=[T,\mathsf A_m],\qquad
\mathsf C_\nu=
\left(\prod_m\delta_m^{\nu_m}\right)
\left(\prod_m(\mathsf A_m^*)^{\nu_m}\right),
\qquad
z_\nu=\prod_m m^{\nu_m}\nu_m!.
\tag{3}
\]
Here \(S\) is the infinite unilateral shift. Write
\(D(\nu)=\sum_m m\nu_m\). The exact head compression \(\mathsf C_\nu^{[K]}\), formed after the infinite commutators, preserves diagonal trace data when \(D(\nu)\le K\). The original physical operator is
\[
\mathsf O_{N,K}
=
\left[
\operatorname{PE}[-g]\,
\sum_{D(\nu)\le K}
\frac{\prod_mh_m^{\nu_m}}{z_\nu}
\mathsf C_\nu^{[K]}
\right]_{H\le K}.
\tag{4}
\]
It acts on the direct sum of head sectors with at most \(N\) occupied levels.

Let \(\mathcal D_K\) be pinching in the occupation basis:
\[
\mathcal D_K(T)
=\sum_{\substack{S_0\subseteq\{0,\ldots,K-1\}\\|S_0|\le N}}
|S_0\rangle\langle S_0|T|S_0\rangle\langle S_0|.
\tag{5}
\]
This preserves every canonical thermal trace used in the [complete assembly transfer](scalar-dense-assembly-finite-head-transfer-61.md). It is applied coefficientwise, before a norm is taken. For an operator series \(F\), define
\[
\|F\|_{R,\le K;\mathrm{op}}
=
\sum_{\substack{a,b,c,d\\0\le b+c+d\le K}}
R^a\,
\bigl\|[x^au^bv^cp^d]F\bigr\|_{\mathrm{op}}.
\tag{6}
\]
All coefficients are grouped in the original variables before this norm. On a pinched operator the matrix norm is the maximum absolute diagonal entry.

## Exact particle–hole relation

For a head of length \(L\ge D(\nu)\), define
\[
r_\nu(S_0)
=
\left\langle S_0\left|
\frac{\mathsf C_\nu^{[L]}}{z_\nu}
\right|S_0\right\rangle,
\qquad
S_0^c=\{0,\ldots,L-1\}\setminus S_0.
\]
Introduce independent variables \(\beta_m\) and
\[
B(z)=\sum_{m\ge1}\beta_mz^m,\qquad
T_B=S_L^*
+\sum_{j=0}^{L-1}
[z^{j+1}](1-e^{-B(z)})\,|j\rangle\langle0|.
\tag{7}
\]
This matrix compresses the infinite conjugate
\(e^{-B(S)}S^*e^{B(S)}\). It is not the similarity transformation formed from an already truncated shift. Its companion characteristic identity is
\[
\det(1-zT_B)
=\operatorname{trunc}_{\le L}e^{-B(z)},
\qquad
\operatorname{Tr}(T_B^m)=m\beta_m\quad(1\le m\le L).
\tag{8}
\]
The second equality follows by taking the logarithm and comparing coefficients.

Conjugating the lowering factors in (3) gives the exact diagonal formula
\[
r_\nu(S_0)
=
\prod_m m^{-\nu_m}[\beta^\nu]\,
\left\langle S_0\left|
\prod_m d\Gamma(T_B^m)^{\nu_m}
\right|S_0\right\rangle.
\tag{9}
\]
The coefficient extraction cancels the \(\nu_m!\) from the commuting derivations. All terms of the required weighted degree remain inside the head.

Finite exterior complement sends \(d\Gamma(M)\) to
\(\operatorname{Tr}(M)I-d\Gamma(M^{\mathsf T})\). Therefore (9) and (8) give the many-hole formula
\[
\begin{aligned}
r_\nu(S_0)
={}&
\prod_m m^{-\nu_m}[\beta^\nu]\,
\left\langle S_0^c\left|
\prod_m
\left(m\beta_m I-d\Gamma((T_B^m)^{\mathsf T})\right)^{\nu_m}
\right|S_0^c\right\rangle,\\
\boxed{\quad
r_\nu(S_0)
&=\sum_{\alpha\le\nu}
(-1)^{|\alpha|}
\binom{\nu}{\alpha}\,r_\alpha(S_0^c).
\quad}
\end{aligned}
\tag{10}
\]
The matrices involved commute, so transposition does not change the diagonal product needed here.

Equivalently, for the plus boundary generating series
\(R_{S_0}(h)=\sum_\nu r_\nu(S_0)\prod_mh_m^{\nu_m}\),
\[
\boxed{
R_{S_0}(h)
=
\prod_m(1-h_m)^{-1}
R_{S_0^c}\!\left(\frac{h_m}{h_m-1}\right).
}
\tag{11}
\]
These are formal weighted-degree identities through \(D\le L\). The transformation is an involution. It exchanges the particle and hole sectors; it does not reduce both sectors recursively. The SU factor in (4) has not been transformed or discarded.

## Uniform sector estimate

On an \(r\)-particle sector, \(\|\mathsf A_m\|\le r\). With \(J=|\alpha|\), the elementary commutator estimate gives
\[
\|\mathsf C_\alpha\|\le(2r^2)^J,
\qquad
|r_\alpha(S_0)|
\le
\prod_m
\frac{(2r^2/m)^{\alpha_m}}{\alpha_m!}.
\tag{12}
\]
For \(t\ge0\) and an integer \(j\ge0\),
\[
\sum_{a=0}^j\binom ja\frac{t^a}{a!}
\le\sum_{a\ge0}\frac{(jt)^a}{(a!)^2}
\le e^{2\sqrt{jt}}.
\tag{13}
\]
The last inequality follows by retaining only equal-index terms in
\(e^{\sqrt{jt}}e^{\sqrt{jt}}\).

Use (12) in the exact binomial sum (10), with \(r=|S_0^c|\), and apply (13) mode by mode. The same estimate applies directly with \(r=|S_0|\), since each individual term of (12) is bounded by the left side of (13). Cauchy–Schwarz gives
\[
\sum_m\sqrt{\frac{\nu_m}{m}}
\le
\sqrt{D(\nu)}
\left(\sum_{m\ge1}\frac1{m^2}\right)^{1/2}.
\]
Consequently
\[
\boxed{
|r_\nu(S_0)|
\le
\exp\!\left[
\frac{2\pi}{\sqrt3}
\min(|S_0|,|S_0^c|)\sqrt{D(\nu)}
\right].
}
\tag{14}
\]
This holds for arbitrary mode multiplicities and arbitrary occupation sets. It is not restricted to a fixed number of source insertions. On the sectors used in (4), it implies
\[
\left\|
\mathcal D_K\left(\frac{\mathsf C_\nu^{[K]}}{z_\nu}\right)
\right\|_{\mathrm{op}}
\le
\exp[c_*s_{N,K}\sqrt K],
\qquad D(\nu)\le K.
\tag{15}
\]

## Complete original coefficient array

The unsigned original-letter majorant is
\[
\overline h(s)
=\frac{4s+2s^2}{(1-s)^2}
=\sum_{j\ge1}(6j-2)s^j.
\tag{16}
\]
At scalar weight \(R\ge1\) and transverse weight \(t>0\), imposing \(q=xuv/p\) before grouping gives
\[
\|h_m\|_{R,t}\le \overline h((Rt)^m).
\]
The scalar power contributed by a \(q\)-factor is included in this inequality. Moreover
\[
\|\operatorname{PE}[-g]\|_{R,t}
\le
\exp\sum_{m\ge1}
\frac{(1+R^m)\overline h((Rt)^m)}m
\le
\exp\left[
2\sum_{m\ge1}\frac{\overline h((R^2t)^m)}m
\right].
\tag{17}
\]
Both signs of every original source letter are included through their absolute coefficient majorant.

Combine (15)–(17) and sum every mode multiindex. Set \(s=R^2t\). The remaining scalar majorant is
\[
\begin{aligned}
\mathcal M(s)
&=
\exp\left[
2\sum_{m\ge1}\frac{\overline h(s^m)}m
\right]
\prod_{m\ge1}\frac1{1-\overline h(s^m)},\\
C_*
&=
\exp\left[
2\sum_{m\ge1}\frac{\overline h(r_*^m)}m
\right]
\prod_{m\ge2}\frac1{1-\overline h(r_*^m)}
<\infty.
\end{aligned}
\tag{18}
\]
The finite constant is explicit and independent of \(N,K,R\). Since
\[
1-\overline h(s)
=\frac{(1-s/r_*)(1+r_*s)}{(1-s)^2},
\]
one has
\[
\mathcal M(s)\le \frac{C_*}{1-s/r_*},
\qquad 0\le s<r_*.
\tag{19}
\]
Apply the transverse-prefix bound with
\(t=(r_*/R^2)K/(K+1)\). Then \(t^{-K}\mathcal M(R^2t)\) is at most
\(eC_*(K+1)(R^2/r_*)^K\), proving (1).

This argument estimates the original scalar coefficient norm, not a positive-scalar evaluation. The operator coefficients \(r_\nu(S_0)\) are numerical; all scalar powers occur in the exact physical source factors bounded in (16)–(17).

At the original exterior radius,
\[
\boxed{
\log\|\mathcal D_K\mathsf O_{N,K}\|_{R_N,\le K;\mathrm{op}}
\le
K\log(3+\sqrt{10})
+c_*s_{N,K}\sqrt K
+\frac{2\kappa K}{N^2}
+\log(K+1)+1+\log C_*.
}
\tag{20}
\]
The scalar trace transfer of batch 61 can be applied after pinching. It adds only
\(\kappa K/N+N\log(2K+1)\) at rank \(N\). Hence (20) gives a complete dense-assembly quadratic envelope when \(K=O(N^2)\), with every original source retained. It does not show that the coefficient pressure is smaller than that envelope.

## Growing boundary window

There is an additional bound that separates the difficult part more sharply. Fix \(1\le L\le K\), retain only \(D(\nu)\le L\) in the boundary series, and keep all original source coefficients through \(H\le K\):
\[
\mathsf O_{N;K,L}
=
\left[
\operatorname{PE}[-g]\,
\sum_{D(\nu)\le L}
\frac{\prod_mh_m^{\nu_m}}{z_\nu}
\mathsf C_\nu^{[L]}
\right]_{H\le K}.
\tag{21}
\]
The head now has length \(L\), even though the original physical source degree can be as large as \(K\). This is an auxiliary decomposition of the exact boundary series, not a replacement of the original charge.

For \(0<\eta\le1\), take \(t=e^{-\eta}/R_N\). Then
\[
\|h_m\|_{R_N,t}
\le\overline h(e^{-m\eta})
\le\frac6{m^2\eta^2}.
\tag{22}
\]
For each retained \(\nu\), \(J=|\nu|\le D(\nu)\le L\). The number of such multiindices is at most
\((L+1)e^{\pi\sqrt{2L/3}}\). Combining (14) and (22), and extracting the original \(H\le K\) prefix, gives
\[
\begin{aligned}
\log\left\|
\sum_{D(\nu)\le L}
\frac{\prod_mh_m^{\nu_m}}{z_\nu}
\mathcal D_L\mathsf C_\nu^{[L]}
\right\|_{R_N,\le K;\mathrm{op}}
\le{}&
c_*N\sqrt L
+L\log6+2L\log(1/\eta)+\eta K\\
&+\frac{\kappa K}{N^2}
+\pi\sqrt{2L/3}+\log(L+1).
\end{aligned}
\tag{23}
\]
Choose \(\eta=\min\{1,2L/(K+1)\}\). The middle three terms are bounded by
\(C L\log(e(K+1)/L)\).

The SU factor is estimated separately, rather than at this same \(\eta\). Its coefficient majorant has plethystic exponent \(2\overline h\), and
\[
\sum_{m\ge1}\frac{\overline h(e^{-m\eta})}{m}
\le\frac{6\zeta(3)}{\eta^2}.
\]
Optimizing its own prefix bound gives
\[
\log\|\operatorname{PE}[-g]\|_{R_N,\le K}
\le C(K+1)^{2/3}+\frac{2\kappa K}{N^2}.
\tag{24}
\]
Submultiplicativity in the quotient by \(H>K\) combines (23) and (24).

Finally apply the exact canonical trace to the length-\(L\) head. Its original scalar coefficient transfer costs at most
\[
R_N^{NL}\sum_{j=0}^{\min(N,L)}2^j\binom Lj
\le
\exp\!\left[
\frac{\kappa L}{N}+N\log(2L+1)
\right].
\tag{25}
\]
Let \(P_{N;K,L}\) denote this continued contribution. The construction starts on the original interior scalar cycle, so this is the completed signed composition assembly for (21), not a single exterior summand. Equations (23)–(25) prove
\[
\boxed{
\begin{aligned}
\log\|P_{N;K,L}\|_{R_N,\le K}
\le{}&
c_*N\sqrt L
+C L\log\frac{e(K+1)}L
+C(K+1)^{2/3}
+N\log(2L+1)\\
&+\frac{\kappa L}{N}
+\frac{3\kappa K}{N^2}
+C\sqrt L+C\log(L+1).
\end{aligned}
}
\tag{26}
\]
In particular,
\[
\boxed{
K=O(N^2),\qquad L=o(N^2)
\quad\Longrightarrow\quad
\log\|P_{N;K,L}\|_{R_N,\le K}=o(N^2).
}
\tag{27}
\]
All descendants in \(h\) and all SU orders remain in (21). The argument allows \(L\to\infty\) at any subquadratic rate. The complementary range \(D(\nu)\asymp N^2\) remains capable of carrying quadratic pressure.

## One-hole formula

The companion representation gives a closed check on the sector bound without assuming that individual coefficients have magnitude at most one. If \(S_0\) is the full head with level \(j\) removed, (9) becomes
\[
r_\nu(S_0)
=
\prod_m m^{-\nu_m}[\beta^\nu]\,
\left[
\prod_m(m\beta_mI-T_B^m)^{\nu_m}
\right]_{jj}.
\tag{28}
\]
Through degree \(L\), its one-particle resolvent is
\[
\sum_{r\ge0}(T_B^r)_{jj}z^r
=
e^{B(z)}
\operatorname{trunc}_{\le j}e^{-B(z)}
\pmod{z^{L+1}}.
\tag{29}
\]
Bounding the two exponential coefficient arrays gives the same all-order estimate
\[
|r_\nu(S_0)|
\le
\prod_m\sum_{a=0}^{\nu_m}
\binom{\nu_m}{a}\frac{(2/m)^a}{a!}
\le e^{c_*\sqrt{D(\nu)}}.
\tag{30}
\]
For \(\nu_1=D\) and the hole \(j=1\), the exact answer is
\[
r_{(1^D)}(S_0)
=
\sum_{a=0}^D(-1)^a\binom Da\frac{1-a}{a!}
=L_D^{(1)}(1).
\tag{31}
\]
Thus the degree-five value is \(-151/120\). The many-hole formula is (10), an exterior-power matrix element; it is not a determinant of independently averaged one-hole entries.

## Why the unpinched common head is misleading

The obstruction is present in an actual physical source coefficient. Write
\(E_{ij}=c_i^\dagger c_j\), \(n_i=E_{ii}\), and
\[
\mathsf T_K=\sum_{j=2}^{K-2}E_{j,j+1}.
\]
Direct CAR algebra, with the infinite commutators formed first, gives
\[
\boxed{
\frac{\mathsf C_{(1^2)}^{[K]}}2
=\frac12(n_0-n_1)+n_0n_1-E_{10}\mathsf T_K,
\qquad
\frac{\mathsf C_{(2)}^{[K]}}2=\frac12(n_0+n_1).
}
\tag{32}
\]
For example, set \(Q=[\mathsf A_1^*,\mathsf A_1]=n_0\) and
\([\!Q,\mathsf A_1]=-E_{10}\). Then
\(\mathsf C_{(1^2)}=2Q^2+\mathsf A_1^*[\!Q,\mathsf A_1]+[\!Q,\mathsf A_1]\mathsf A_1^*\), which yields (32).

On the original two-scalar face \(h=u\), the SU factor is exactly
\((1-u)/(1-xu)\). Including both partitions of mode degree two and this SU factor gives
\[
[u^2]\mathsf O_{N,K}
=xn_0+n_0n_1+(x^2-x)I-E_{10}\mathsf T_K.
\]
In particular,
\[
\boxed{
[x^0u^2]\mathsf O_{N,K}
=n_0n_1-E_{10}\mathsf T_K,
\qquad
\mathcal D_K([x^0u^2]\mathsf O_{N,K})=n_0n_1.
}
\tag{33}
\]
This is a coefficient of the exact physical source, rather than a freely chosen insertion.

For an \(n\)-particle sector with \(n\ge2\) and \(K\ge3n-2\), the unpinched coefficient in (33) has norm at least \((n-1)/2\). Put one particle at level zero, leave level one empty, and put the other \(n-1\) particles in the first sine eigenvectors of the path adjacency operator on levels \(2,\ldots,K-1\). Their expectation of \(\mathsf T_K\) is
\[
\sum_{j=1}^{n-1}\cos\frac{\pi j}{K-1}
\ge\frac{n-1}{2}.
\tag{34}
\]
The term \(E_{10}\mathsf T_K\) sends this state to the orthogonal sector with level one occupied, while \(n_0n_1\) vanishes on the input. This proves the claimed norm lower bound. Its pinched coefficient has norm one.

Therefore a bound \(C^D\) independent of rank cannot hold for every fixed-degree coefficient of this unpinched common-head representative. The growing off-diagonal term has no thermal diagonal return. Pinching removes it exactly, as required by the physical trace. The bounds (1), (20), and (26) use that trace-preserving representative; they do not infer a small norm for the discarded off-diagonal operator or for the macroscopic boundary-degree range.
