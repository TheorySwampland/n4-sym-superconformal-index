# Signed finite-density current

Date: 2026-10-28. Ninth analytic batch. Status: an evaluated complete signed root polynomial and exponentially thin normalized amplitude, exact canonical residual-length resummation, and a physical obstruction to a coarse-source rank reduction. **The benchmark coefficient current is not evaluated, and no new original-index equality density is established.** New derivations await independent review.

The eighth batch controlled one actual exterior family with \(\sum_a(\ell_a\bmod5)\le N/5\). This continuation keeps the remaining lengths signed and sums their quotient lengths before any estimate. The result is a canonical determinant with a surviving four-species head and Hardy projection. A different complete summation evaluates the normalized current with no whole five-multiple string at the scalar root, including its full packet-count polynomial. These root values do not control the macroscopic normal jets required by scalar coefficient extraction.

A stronger limitation can be proved directly for physical indices. Two legal fugacity families have exactly the same \(d\)-th powers at every rank, while their original signed grand-canonical pressures differ by a positive constant. One family is an inherited high-density onset with a pointwise full-index amplitude; the other has zero added-one pressure by a complete-source Schur estimate. Thus a reduction to a lower-rank index depending only on the coarse fugacities cannot have a universally subquadratic cost. This is not a new-density entropy result and does not exclude a comparison retaining the nonresonant boundary source.

## Input and convention

The complete [entry](../ENTRY.md) and current eight-batch [report](../output/report.md) were reread. The original signed \(SU(N)\) index and four independent fugacities \((x,u,v,p)\), with \(q=xuv/p\), remain fixed. All old-unit inputs below were read at commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No cache estimate is required for the new pressure-separation proof.

The [eighth finite-density note](moderate-density-index.md) and its two companions remain inputs rather than claims about the full index. In particular, neither the exact packet manifold, the nonzero formal Gaussian margin, nor a source norm for a completed orbit assigns the whole contour to that orbit. No larger discardable fraction is used here.

## Complete Schur pressure at a slow scalar radius

The following estimate is uniform in gauge rank and does not require the small-transverse-radius assumption of the eighth quarter-root theorem.

Fix \(0<t<1\), allow arbitrary phases, and set

\[
|x|=r=e^{-\delta}<1,\qquad |p|=t,\qquad
u=v=p,\qquad q=xp.
\tag{1}
\]

For \(X=x^m\), \(P=p^m\), the complete physical source is

\[
f_m=1-\frac{(1-X)(1-P)}{1-XP}
=\frac{X+P-2XP}{1-XP}.
\tag{2}
\]

The exact elementary identity

\[
\operatorname{Re}\frac{(1-X)(1-P)}{1-XP}
=\frac{(1-|X|^2)|1-P|^2+(1-|P|^2)|1-X|^2}
{2|1-XP|^2}
\tag{3}
\]

implies, with \(c_t=(1-t)^2/[2(1+t)^2]>0\),

\[
\operatorname{Re}f_m\le1-c_t(1-r^m).
\tag{4}
\]

Also

\[
f_m-X=\frac{P(1-X)^2}{1-XP},\qquad
|f_m|\le r^m+\frac4{1-t}t^m.
\tag{5}
\]

Let \(a_m=\max(\operatorname{Re}f_m,0)\). These activities lie in \([0,1)\), with \(1-a_m\ge c_t(1-r^m)\). For every integer rank \(M\ge2\), retaining the full SU subtraction gives

\[
\begin{split}
|I_M(x,p,p,p)|
&\le \exp\left(\sum_{m\ge1}\frac{|f_m|}{m}\right)
\int_{U(M)}\exp\sum_{m\ge1}\frac{a_m}{m}
|\operatorname{Tr}U^m|^2\,dU\\
&\le \exp\left(\sum_{m\ge1}\frac{|f_m|}{m}\right)
\prod_{m\ge1}(1-a_m)^{-1}.
\end{split}
\tag{6}
\]

The last inequality follows from the complete power-sum expansion and finite-rank symmetric-group orthogonality. It bounds the original integral after taking its modulus; no Gaussian cutoff or source-mode truncation occurs. The equivalence of the normalized U and SU integrals uses central-phase invariance, and the scalar exponential in (6) is exactly the retained SU correction bound.

The logarithm of the product in (6) is bounded by

\[
\sum_m\frac{a_m}{1-a_m}
\le \frac1{c_t}\sum_{m\ge1}
\frac{r^m+4t^m/(1-t)}{1-r^m}
=O_t\!\left(\delta^{-1}[1+\log(1/\delta)]\right).
\tag{7}
\]

For completeness, splitting the first sum at \(m=\lceil1/\delta\rceil\) gives the harmonic factor in (7). For the second, use

\[
\frac1{1-e^{-m\delta}}\le1+\frac1{m\delta}.
\]

The SU prefactor in (6) costs at most

\[
-\log(1-r)+\frac4{1-t}[-\log(1-t)].
\tag{8}
\]

Therefore, on the explicit legal radius

\[
\delta_N=\frac1{\log(N+e)},
\tag{9}
\]

the complete physical Schur family has

\[
\boxed{
\frac1{N^2}\log\bigl(1+|I_{M_N}(x_N,p,p,p)|\bigr)
\longrightarrow0
}
\tag{10}
\]

for every sequence of integer gauge ranks \(M_N\ge2\). The upper bound is uniform in \(M_N\), in both phases, and in all source modes. The added one supplies the lower bound zero; (10) does not assert eventual nonvanishing or a limit for \(N^{-2}\log|I_{M_N}|\).

This direct bound is sufficient here. The exact Schur-index Fermi-gas evaluation of [Bourdier–Drukker–Felix](https://arxiv.org/abs/1507.08659) is not used to infer an asymptotic of the unrestricted four-charge index.

## Identical coarse source and different physical pressure

Choose a fixed sufficiently large even integer \(s\), within the inherited pointwise source-amplitude theorem. Put

\[
d=3s-1,\qquad
\beta_s=\frac{\pi}{\sqrt{(s+1)(3s-1)}},\qquad
k=\frac{3s-2}{2},
\]
\[
\zeta=\exp\left[-\frac{2\pi i(s-1)}d\right],\qquad
p_s=e^{-\beta_s+i\pi/d},\qquad
x_N=\zeta e^{-\delta_N}.
\tag{11}
\]

The root \(\zeta\) is primitive of odd order \(d\), and \(2k+1=d\). Consider the two complete original-index families

\[
\begin{array}{c|ccccc}
&x&u&v&p&q\\ \hline
\mathcal A_N&x_N&\zeta^kp_s&\zeta^kp_s&p_s&e^{-\delta_N}p_s\\
\mathcal S_N&x_N&p_s&p_s&p_s&x_Np_s.
\end{array}
\tag{12}
\]

Both obey \(pq=xuv\), all five fugacities are strict, and the rank remains the original \(N\). The first is the physical onset path, with only the first scalar decay moved inward. The second lies on (1).

For every integer \(N\), their entire coarse fugacity tuples coincide exactly:

\[
(x^d,u^d,v^d,p^d,q^d)
=\left(e^{-d\delta_N},P_s,P_s,P_s,e^{-d\delta_N}P_s\right),
\qquad P_s=p_s^d=-e^{-d\beta_s}.
\tag{13}
\]

In particular, every physical mode whose index is divisible by \(d\) is identical between the two families. This is an exact statement at the finite regulator, not an equality of frozen-root jets or only their limits.

The source-amplitude input for \(\mathcal A_N\) is specifically the pinned [pointwise full-index theorem](../../n4-sym-index-dressed-entropy/work/source-amplitude.md), equation (18):

\[
\frac{I_N}{N\exp[(N^2-1)\mathcal F]}
=1+O_D(e^{-\gamma/\beta_s})+O_{\beta_s}(e^{-c_{\beta_s}N}).
\tag{14}
\]

Choose the fixed even \(s\) large enough that the first error is smaller than \(1/2\). Its actual scalar-rank condition

\[
C\log\frac{CN}{1-|x_N|}\le c\frac{ND^2}{\beta_s^2}
\tag{15}
\]

holds for all sufficiently large ranks on (9). The other decays stay in the stated fixed compact tube. The full point \(\mathcal A_N\) lies in its dominant physical phase box, and the analytic cubic action tends to its endpoint value. Consequently the theorem supplies the actual pointwise limit

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|I_N(\mathcal A_N)|
=\mathscr P_s,
\qquad
\mathscr P_s=
\frac{\pi(s-1)^2(s+1)}{2\sqrt{(s+1)(3s-1)}}>0.
}
\tag{16}
\]

No coefficient-window lower bound is being converted into a pointwise lower bound: (14) is the input that controls the pointwise complex amplitude and its complete contour. Its inherited sufficiently-large-\(s\) restriction is essential.

By (10), the other original family satisfies

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\bigl(1+|I_N(\mathcal S_N)|\bigr)=0.
}
\tag{17}
\]

The argument for (17) works for the actual fixed \(|p_s|<1\), even though it can be close to one. No bound restricted to transverse radius \(1/4\) is imported. Its constants depend on \(s\), which is fixed before the rank limit.

Finally, the common tuple in (13) is itself a strict physical Schur tuple. Applying (6)–(10) with scalar decay \(d\delta_N\) and fixed transverse radius \(|P_s|\) shows that its index, at **any** chosen sequence of ranks, has zero added-one rate relative to \(N^2\).

Thus no bound of the form

\[
1+|I_N(\mathcal A_N)|
\le e^{o(N^2)}
\bigl(1+|I_{M_N}(x_N^d,u_N^d,v_N^d,p_s^d)|\bigr)
\tag{18}
\]

can hold on this physical family. The same conclusion applies to a subquadratic number of such coarse-rank terms with subquadratic coefficients. Any valid comparison must retain an additional contribution with positive quadratic pressure.

This is a counterexample to a coarse-only comparison, not to the problem's entropy equality. It uses the inherited high-density region solely as a certified pointwise witness. It does not evaluate \(s=2\), identify a new intensive density, or rule out a comparison that retains the full nonresonant orbital or Hardy boundary source. In particular, the regulated full operator \(T^d\) is not determined solely by the tuple (13); its nonresonant terms need not agree between the two families.

## Canonical residual-length resummation

The [residual companion](../tmp/finite-density-residual-resummation.md) starts from the exact global string current, performs finite-mode Gaussian linearization, and retains one marker \(a\) per residual slot. The canonical rank variable is \(v\). With the one-body exponential multiplier \(V=e^{\Phi}\), transfer \(T=M_VD_x\), and negative Hardy projection \(P_-\), its length polynomial is

\[
A_a(v)=\sum_{\ell=1}^{N}(-v)^\ell a^{\ell\bmod5}T^\ell P_-.
\tag{19}
\]

The determinant is read only through degree \(N\) in \(v\), and the Gaussian average is taken after that canonical extraction. This reproduces every original composition, its sign, the complete source, and the SU scalar. The marker has no physical Adams substitution.

Writing the quotient-length sum as a formal power series gives the exact finite-degree identity

\[
I+A_a
=P_+
+(I+v^5a^5T^5)(I+vaT)^{-1}
(I+v^5T^5)^{-1}P_-.
\tag{20}
\]

Every inverse in (20) is interpreted canonically through degree \(N\). At \(a=1\) this is the full signed current; at \(a=0\) it selects complete five-multiple lengths. The coefficient with residual degree \(N\) receives only lengths \(1,2,3,4\). It remains an exact four-species determinant and contains the singleton term. Resumming quotient lengths therefore does not turn this macroscopic head into a lower-rank coarse index.

At the frozen root, the uncompressed transfer obeys \(T^5=I\), because the complete five-step source sum vanishes before averaging. Its Hardy projection does not commute with that transfer. The companion computes the surviving projection defect and shows why freezing the bulk relation is not a canonical evaluation.

Nor may the inverses in (20) be treated automatically as convergent exterior Fredholm resolvents. The companion gives a legal physical conditional Gaussian field for which the untruncated length series has zero activity radius. Along lengths \(5j\), its one-string trace grows as a modified Bessel function of an argument proportional to \(|x|^{\ell/2}\). This is a failure of the untruncated grand-rank representation, not a lower bound on the Gaussian-averaged index. The finite canonical identity (19) remains valid.

## Balanced string contour

The [balanced-current companion](../tmp/finite-density-signed-complement.md) moves the center of each exterior string of length \(\ell_a\) from radius one to radius \(|x|^{-(\ell_a-1)/2}\). This is a legitimate deformation in the source annulus. Along the interpolation, every weighted scalar denominator stays away from zero because its radial exponent moves from \(\ell_a>0\) to \((\ell_a+\ell_b)/2>0\).

This balancing removes the unbalanced contact amplification found in the eighth batch. Complete five-multiple strings have contracting scalar contact ratios, while their full analytic gamma remainder has subquadratic total cost on \(|x|=e^{c/N}\). The improvement concerns the actual assigned contour and retains its contact terms.

It does not make those packets scalar factors inside the residual signed integral. The companion computes the nonzero Fourier coefficients of the contact kernel and the interaction induced by integrating a packet against residual eigenvalues. The Fourier range grows with rank; fixed-mode smallness cannot justify removing the complete induced source. A modulus contraction also cannot be pulled through a complex residual gauge integral whose cancellation is not bounded below.

## Evaluated root polynomial

There is nevertheless one complete signed evaluation after the actual closed-string sum. Define

\[
D_n(x)=\frac{(x;x)_n}{1-x},\qquad
P_n(x)=D_n(x)I_n^{\mathrm{ac}}(x),
\tag{21}
\]

using the algebraic convention \(D_0=(1-x)^{-1}\), \(P_0=e^{-G}\). For \(n\ge1\), these agree with the original scalar normalization; in particular \(P_1=1\).

Let \(H_n\) be the same normalized exact global current with **every** string of length divisible by five omitted, and every other string length and source mode retained. Let \(Q_N(w)\) instead mark a composition by

\[
w^{K(\boldsymbol\ell)},\qquad
K(\boldsymbol\ell)=\sum_{a:\,5\mid\ell_a}\ell_a/5.
\tag{22}
\]

This marker counts the total length of whole five-multiple strings. It is different from the residual-slot marker in (19). Thus \(Q_N(0)=H_N\), \(Q_N(1)=P_N\).

For \(N=5M+r\), \(0\le r<5\), the full-source root identity is

\[
\boxed{
Q_N(w;\zeta,u,v,p)
=(5w-4)^M P_r(\zeta,u,v,p).
}
\tag{23}
\]

In particular,

\[
H_N(\zeta)=(-4)^M P_r(\zeta),\qquad
Q_N(4/5;\zeta)=0\quad(M>0).
\tag{24}
\]

These are evaluated signed amplitudes for the complete marked current, with all independent transverse variables retained. The marker zero in (24) belongs to the marked current; it is not an original-index zero.

The companion proves the identity by summing every whole five-multiple composition first. Write \(X=x^5\). Its exact free scalar normalization at total length \(5K\) is

\[
Z_K(x)=x^{-\binom{5K}{2}}
\frac{X^{\binom K2}}{(X;X)_K}.
\tag{25}
\]

After balancing, all such compositions have a common phase and a positive normalized center measure. Their complete conditional source and contact amplitude against any residual composition equals

\[
1+O_t\!\left(N^2\delta\log(1/\delta)\right),
\qquad x=\zeta e^\delta,
\tag{26}
\]

as \(\delta\downarrow0\). At fixed rank the error passes through the residual signed integral after scalar normalization. A permutation-cycle estimate bounds its normalized absolute scalar integral by a power of \(\log(1/\delta)\); each resonant cycle consumes at least five slots, so its possible \(\delta^{-1}\) pole is canceled by the corresponding zero of \(D_n\). The complete regular source is bounded on the fixed strict transverse chamber.

The exact normalized closed-block multiplier has the limit

\[
\lim_{x\to\zeta}\frac{D_N(x)Z_K(x)}{D_{N-5K}(x)}
=5^K\binom MK.
\tag{27}
\]

The generic Hall–Littlewood rank factor gives \(P_N(\zeta)=P_r(\zeta)\). At fixed transverse degree, its diagonal source coefficients are polynomial in \(x\) and the complete activities \(h_m\); the factor \((x;x)_N/(x;x)_{N-\ell}\) vanishes for \(\ell>r\) and equals the rank-\(r\) factor otherwise. Normal convergence in the strict transverse chamber then restores the full source. Combining this descent with (26)–(27) gives

\[
P_r(\zeta)=\sum_{K=0}^M5^K\binom MK H_{N-5K}(\zeta).
\tag{28}
\]

Binomial inversion proves \(H_N=(-4)^MP_r\), and restoring the marker gives (23).

Equation (23) evaluates cancellation inside an entire retained signed assembly. It has not been obtained by taking one residue or one gauge saddle. Its limitation is the order of information: it is a root value, while the complete scalar principal part uses normal jets through order \(\lfloor N/5\rfloor-1\). No bound on those macroscopic jets follows from (23), and their contribution to a quadratic-charge window remains open.

## Quantitative normalized collar

The complete marked evaluation also holds on an explicitly regulated exterior sequence. At the benchmark transverse radius, let

\[
\delta_N=e^{-130N^2},\qquad x_N=\zeta e^{\delta_N}.
\tag{29}
\]

For every fixed \(W<\infty\), uniformly in \(|w|\le W\) and all three independent transverse phases,

\[
\boxed{
Q_{5M+r}(w;x_N,u,v,p)
=(5w-4)^M P_r(\zeta,u,v,p)
+O_W\!\left(e^{-10N^2+O_W(N\log N)}\right).
}
\tag{30}
\]

This is a signed estimate after every closed and residual composition has been included. It is not a pointwise estimate of an unintegrated packet.

Two quantitative inputs in the companion justify passing the conditional amplitude through the residual signed current. First, its complete scalar-normalized total variation has bound

\[
\mathcal V_j(\delta)
\le\exp\left[34j^2+
O\bigl(N\log(N+1)+N\log\log(e/\delta)\bigr)\right],
\qquad j\le N.
\tag{31}
\]

The cycle-pole cancellation used for (28) gives its scalar factor. Its full regular-source constant is bounded by \(48\log2<34\). At (29), multiplying (31) by the actual error in (26) gives an exponentially small signed-integral error, without dividing by an unknown residual amplitude.

Second, the inherited scalar-polynomial/exterior-disk construction for the original normalized index gives

\[
|P_j(x,u,v,p)|
\le e^{120j^2+O(j\log(j+1))},\qquad |x|\le e^{c/j}.
\tag{32}
\]

Here the transverse variables are enlarged to radius \(2/3\) before their homogeneous Cauchy extraction. Its complete source constant is at most \(108\log3<120\); the common scaling factor is \((2/3)e^{\beta}>1\), and \(c\) is chosen below its logarithm. Thus (32) does not assume a small-temperature estimate or a restriction of the benchmark radius to \(1/4\). Cauchy's estimate bounds \(P_j(x_N)-P_j(\zeta)\) by \(e^{-130N^2+120j^2+O(N\log N)}\). The binomial transform (28) and its inverse have only \(e^{O_W(N)}\) norm. These facts prove (30).

The normalization is crucial to the scope. At (29), \(|D_N|^{-1}\) has logarithmic size of order \(N^3\), rather than \(o(N^2)\). Recovering a normal derivative of order proportional to \(N\) from this exponentially thin scale has the same cubic cost. Thus (30) cannot be inserted into the original four-charge coefficient filter as an entropy estimate. It evaluates a complete normalized signed current while leaving precisely the normal-jet range needed by the problem unresolved.

## Remaining finite-density problem

The complete benchmark signed current now has an exact quotient-length resummation, an admissible balanced-center contour, and the evaluated complete root polynomial (23). The macroscopic short-length head, its normal jets, and the full induced boundary interaction still lack the signed estimate required for coefficient extraction.

Equations (13)–(18) establish that simply replacing those terms by an evaluated coarse Schur index would lose genuine quadratic pressure on a physical family where the original amplitude is already known. They specify what a successful lower-rank relation must retain. At \((5,3,3,0)\), its retained contribution has not been evaluated, so the previous complete upper bound and absence of a benchmark lower bound are unchanged. No original-index equality region or counterexample is claimed.
