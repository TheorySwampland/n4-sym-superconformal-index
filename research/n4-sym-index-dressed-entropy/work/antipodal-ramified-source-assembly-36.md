# Ramified source-pole assembly in the bounded charge grading

Date: 2026-10-23. Batch 36. The clean full-cycle source divisors \(t^Nq^s=1\) admit an exact assembly over all their second-nome branches. A root-of-unity projection restores the integer first-nome grading before coefficients are extracted. At depth \(a=1\), the family \(s=N+1\) already has positive quadratic-rank coefficient entropy at **zero transverse degree**, with all remaining original charges bounded by \(O(N^2)\). The complete Macdonald-face highest aggregate has zero such entropy. Its remainder after subtracting this canonical family must therefore cancel the family's contribution in the same highest coefficient.

This is an obstruction to bounding the source polar families and their remainder separately by subquadratic coefficient norms. It does not show positive entropy for the complete aggregate. It strengthens the fixed-nome source-radius obstruction to an exact statement in the inherited integer charge grading.

## Complete clean source family

Let \(N=2m\), fix the integer depth \(a\ge1\), and write

\[
t_0=-p^{-a},\qquad h=1-p^{2a}t^2,\qquad
\mathcal A_N^U(p,u,q)=[h^{-m}]I_N^U.
\tag{1}
\]

The [complete source-cycle theorem](antipodal-source-cycle-family-36.md) proves the following clean intersection formula. If

\[
\gcd(aN,s)=1,
\tag{2}
\]

then \(s\) is odd, and the divisor \(1-t^Nq^s=0\) meets the antipodal divisor without an additional shorter-cycle divisor at a generic source value. On its positive branch
\(q_*=p^{aN/s}\), its mixed leading coefficient is

\[
\boxed{
C_{N,s}(u;p)
=\frac{s^{m-1}}{2^m m!}\,
u^{m[aN+(a+1)s-1]}
\left[
\frac{\theta(u^2;p^{2/s})}
{(p^{2/s};p^{2/s})_\infty^2}
\right]^m.
}
\tag{3}
\]

That theorem sums every cyclic allocation of the \(s\) nome shifts, fixes the physical incidence, and retains the original filter. Formula (3) is its unfiltered specialization; it is not a single chosen cycle allocation.

Introduce

\[
w=p^{1/s},\qquad \xi^s=1,\qquad
q_\xi=(\xi w)^{aN},\qquad P_\xi=(\xi w)^2.
\tag{4}
\]

Because of (2), the \(q_\xi\) are precisely the \(s\) distinct roots of
\(q^s=p^{aN}\). Meromorphic continuation of (3) gives the mixed coefficient \(C_\xi\) on each branch by replacing \(p^{2/s}\) with \(P_\xi\).
Near \(q=q_\xi\),

\[
1-q^sp^{-aN}
=s(1-q/q_\xi)+O((1-q/q_\xi)^2).
\tag{5}
\]

The canonical polar part including every branch of this source family is therefore

\[
\boxed{
\mathscr R_{N,s}(p,u,q)
=\frac1s\sum_{\xi^s=1}
\frac{C_\xi(p,u)}{1-q/q_\xi}.
}
\tag{6}
\]

It has the correct residue at every branch. Its difference from the complete highest aggregate is holomorphic at those generic source poles. For each fixed \(N,s\), (6) is a finite subtraction; no global Mittag-Leffler convergence is assumed.

## Integer grading from the branch projection

Retain

\[
u=p^a v,\qquad
q=\frac{tuz}{p},\qquad
q\big|_{h=0}=-\frac{vz}{p}.
\tag{7}
\]

Set

\[
\alpha_{N,s}=\frac{a^2N^2+aNs}{2},
\qquad
\beta_{N,s}=m[aN+(1-a)s-1],
\qquad
\gamma_{N,s}=
\frac{(-1)^{asm}s^{m-1}}{2^m m!}.
\tag{8}
\]

Theta quasi-periodicity transforms the positive-branch numerator into

\[
C_{N,s}(p^av;p)
=\gamma_{N,s}\,
p^{\alpha_{N,s}}v^{\beta_{N,s}}\,
\mathcal H_m(w,v),
\tag{9}
\]

where

\[
\mathcal H_m(w,v)=
\frac1{(w^2;w^2)_\infty^{3m}}
\sum_{\boldsymbol n\in\mathbb Z^m}
(-1)^{\sum_i n_i}
w^{E(\boldsymbol n)}v^{2\sum_i n_i},
\qquad
E(\boldsymbol n)=\sum_i n_i(n_i-1).
\tag{10}
\]

Equation (10) is the Jacobi triple product used in [the single-wall charge bound](antipodal-mixed-source-charge-bound-35.md). Each \(E(\boldsymbol n)\) is an even nonnegative integer. All terms at a fixed \(v\)-degree have the same sign.

In the \(\xi\)-branch, replace \(w\) in (10) by \(\xi w\). Expanding (6) at \(q=0\), the root-of-unity average gives

\[
\frac1s\sum_{\xi^s=1}\xi^{E-aND}
=
\begin{cases}
1,&E\equiv aND\pmod s,\\
0,&\text{otherwise}.
\end{cases}
\tag{11}
\]

Thus every fractional power cancels in the assembled \(q^D\) coefficient:

\[
[q^D]\mathscr R_{N,s}
=\gamma_{N,s}\,
v^{\beta_{N,s}}
\sum_{\substack{E\ge0\\E\equiv aND\ ({\rm mod}\ s)}}
p^{\alpha_{N,s}+(E-aND)/s}
[w^E]\mathcal H_m(w,v).
\tag{12}
\]

After the physical substitution in (7), a coefficient of \(p^jv^bz^D\) requires exactly

\[
\boxed{
E=s(j+D-\alpha_{N,s})+aND,
\qquad
S=\frac{b-\beta_{N,s}-D}{2}\in\mathbb Z.
}
\tag{13}
\]

If \(E\) is a nonnegative even integer, its absolute value is

\[
\boxed{
\left|[p^jv^bz^D]\widehat{\mathscr R}_{N,s}\right|
=|\gamma_{N,s}|
\sum_{\substack{\boldsymbol n\in\mathbb Z^m\\\sum_i n_i=S}}
p_{3m}\!\left(\frac{E-E(\boldsymbol n)}2\right),
}
\tag{14}
\]

where \(p_K(r)=[x^r](x;x)_\infty^{-K}\), with negative indices interpreted as zero. Otherwise the coefficient vanishes. All summands in (14) have one sign before taking the absolute value; the branch assembly does not introduce an uncontrolled cancellation.

These expansions use the initial geometric \(q\)-series and the unique theta Laurent series. After (7), they are formal series in \(z\) with integer Laurent degrees in \(p,v\). At fixed charge only finitely many theta vectors occur. This is the inherited charge completion, rather than coefficient extraction in the ramified variable \(w\) without assembling its branches.

## Which clean levels can meet a bounded box

Equation (13) also gives a finite grading cutoff. If

\[
j\le L N^2,\qquad 0\le D\le\eta N^2,
\]

then

\[
E\le
s(L+\eta-a^2/2)N^2
-\frac a2Ns^2+a\eta N^3.
\tag{15}
\]

The requirement \(E\ge0\) implies \(s\le C_{a,L,\eta}N\). Thus, in the unfiltered bounded box, only a linear number of these clean source levels can contribute. This does not make their coefficients small: levels proportional to \(N\) have a fractional theta nome whose partition degree is proportional to \(N^3\).

A polynomial filter of degree \(K_N\) can shift the first-nome degree by \(O_a(NK_N)\), as in the complete source-cycle theorem. Such a shift must be retained before applying (15); the unfiltered linear cutoff is not asserted unchanged for filters of quadratic degree.

## Positive entropy already at zero source degree

There is an explicit all-even-rank sequence, requiring no number-theoretic subsequence. Take

\[
a=1,\qquad s_N=N+1.
\tag{16}
\]

Then \(\gcd(N,N+1)=1\), and

\[
\alpha_{N,s_N}=N^2+\frac N2,
\qquad
\beta_{N,s_N}=\frac{N(N-1)}2.
\tag{17}
\]

Fix \(\delta>0\), choose integers \(\ell_N\ge0\) with
\(2\ell_N/N^2\to\delta\), and take the bounded coefficient labels

\[
D_N=0,\qquad
b_N=\beta_{N,s_N},\qquad
j_N=\alpha_{N,s_N}+2\ell_N.
\tag{18}
\]

Equation (13) gives \(S=0\) and

\[
E_N=2s_N\ell_N\sim\delta N^3.
\tag{19}
\]

The theta vector \(\boldsymbol n=0\) contributes
\(p_{3m}(s_N\ell_N)\). Since all terms have one sign,

\[
|\gamma_{N,s_N}|\,p_{3m}(s_N\ell_N)
\le
\left|[p^{j_N}v^{b_N}z^0]\widehat{\mathscr R}_{N,s_N}\right|
\le
|\gamma_{N,s_N}|(2\sqrt{E_N}+3)^m
p_{3m}(s_N\ell_N).
\tag{20}
\]

The factors outside the colored partition number have logarithm \(O(N\log N)\). The elementary colored-partition estimate proved in [the local source-pole rate](scalar-mixed-source-local-rate-36.md#colored-partition-asymptotic) gives

\[
\log p_{3m}(s_N\ell_N)
=\pi\sqrt{mE_N}+o(N^2).
\tag{21}
\]

For completeness, its lower bound distributes the partition degree equally among the \(3m\) colors and applies the ordinary Hardy–Ramanujan estimate; its upper bound follows from a one-variable coefficient bound on \((x;x)_\infty^{-3m}\). Both errors are \(O(N\log N)\) in the present scaling.

Consequently,

\[
\boxed{
\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1{N^2}
\log
\left|[p^{j_N}v^{b_N}z^0]
\widehat{\mathscr R}_{N,N+1}\right|
=\pi\sqrt{\frac{\delta}{2}}>0.
}
\tag{22}
\]

The labels in (18) are bounded in the original coordinates as well. Since \(u=pv\) at depth one, the corresponding original first-nome degree is

\[
j_N-b_N
=\frac{N^2}{2}+N+2\ell_N=O(N^2),
\tag{23}
\]

and the original second-scalar degree is \(b_N=O(N^2)\). A scalar Laurent weight \(t_0^{-k}=(-1)^kp^k\), \(k=O(N^2)\), only shifts (23) by \(O(N^2)\). The nonzero rising-factorial weight in extracting the highest scalar term has logarithm \(O(N\log N)\), so it does not change (22).

This positive rate is at \(z\)-degree zero. It is therefore not an effect that can be excluded by imposing a submacroscopic transverse-degree cutoff.

## Exact consequence for the remainder

Define the remainder after the finite canonical subtraction

\[
\mathscr E_N
=\mathcal A_N^U-\mathscr R_{N,N+1}.
\tag{24}
\]

The complete Macdonald highest coefficient \(\mathcal A_N^U|_{q=0}\) has coefficient mass \(e^{O(N\log N)}\) in every bounded original charge box, by [the aggregate factorization](macdonald-antipodal-aggregate-factorization-34.md) or [the complete principal-part theorem](macdonald-complete-antipodal-principal-part-35.md). At the labels (18), subtracting this subquadratic term from (22) proves

\[
\boxed{
\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1{N^2}
\log
\left|[p^{j_N}v^{b_N}z^0]\widehat{\mathscr E}_N\right|
=\pi\sqrt{\frac{\delta}{2}}.
}
\tag{25}
\]

Thus the remainder is not separately subquadratic under this canonical decomposition. Its coefficient cancels the polar family's coefficient to quadratic-rank accuracy already within the same highest scalar aggregate on the Macdonald face. No appeal to another scalar wall is needed for this conclusion.

Subtracting extra Taylor terms from each source polar part can move this contribution into a different holomorphic remainder. That is an admissible reorganization, but its signed cancellation must be estimated; it cannot justify an absolute sum of the original canonical parts. A full-source theorem may still follow from a different grouped representation.

## Filter and group scope

The complete source-cycle theorem retains each original filter at its actual cyclic alphabet. Apply that formula branchwise and denote the assembled currents by
\(\mathscr R_{N,s}^{c}\) and \(\mathscr R_{N,s}^{d}\).
Because the filters are complementary before integration,

\[
\mathscr R_{N,s}^{c}+\mathscr R_{N,s}^{d}
=\mathscr R_{N,s}.
\tag{26}
\]

The triangle inequality and (22) show that both filtered currents cannot have subquadratic absolute coefficient mass in the indicated bounded window. At least one must retain the positive rate along a subsequence. This does not identify which filter, and it does not remove their degree or threshold to claim a theorem for either one individually.

All statements here concern the auxiliary \(U(N)\) highest aggregate and complete \(U(N)\) source polar families. No isolated polar current is divided by an exterior abelian value to claim an \(SU(N)\) coefficient result.

The remaining positive-second-nome problem is a bound for the signed complete aggregate after the necessary family/remainder cancellation. The finite paired-source alphabet estimate controls the source correction before applying that physical current; its application still requires a bound for the completed current and its normal derivatives.
