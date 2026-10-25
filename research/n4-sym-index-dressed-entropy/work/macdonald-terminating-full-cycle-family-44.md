# Full-cycle source subtraction on the terminating slice

Date: 2026-10-25. Batch 44, starting from baseline \(\texttt{3ee47cb}\). On \(u=p^{a+1}\), the complete physical residue of every primitive full-cycle wall \(t^Nq^S=1\) is holomorphic at the antipodal scalar wall. Theta quasi-periodicity turns its quotient into the same Laurent monomial for every cyclic allocation. The original filter and every finite marked insertion are retained.

Consequently every such complete source family belongs to the normal-regular sector. An explicit subtraction of all its source branches leaves every normal coefficient needed by the scalar residue unchanged. Taylor subtraction also gives a locally finite formal sum over all primitive \(S\), and this sum has a normally convergent meromorphic realization at fixed rank in the open source unit disk near the target wall. No uniform rank-dependent coefficient estimate is inferred.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The physical input is the completed, incidence-calibrated [full-cycle residue formula, equation (4)](antipodal-source-cycle-family-36.md). The argument extends the [single-shift subtraction](macdonald-terminating-regular-source-pole-43.md); it does not recompute isolated gauge pinches. No numerical computation is used.

## Complete residue

Write

\[
b=a+1,\qquad A=a(a+1),\qquad
u=p^b,\qquad t=-p^{-a}s,\qquad h=1-s^2,
\qquad q=tp^az=-sz,
\tag{1}
\]

with \(a\ge1\), \(0<|p|<1\), and the branch \(s\to1\). Fix \(N\ge1\), \(S\ge1\), and \(\gcd(N,S)=1\). Let \(F_N\) be any finite symmetric common-rotation-invariant Laurent polynomial in the gauge variables. In particular it may be the complete original filter multiplied by any finite collection of marks.

For an ordered weak allocation

\[
\alpha=(n_1,\ldots,n_N),\qquad n_i\ge0,\qquad
\sum_i n_i=S,
\]

define

\[
K_i=\sum_{j<i}n_j,\qquad
x_i=t^{i-1}q^{K_i},\qquad x_{N+1}=t^Nq^S=1.
\tag{2}
\]

The last equality is imposed on the full-cycle divisor. With

\[
E_{0,n}(x)=\prod_{k=1}^{n}\theta(q^{-k}x;p),
\]

the completed physical formula reads

\[
\left.(1-t^Nq^S)\mathcal I_N^U[F_N]\right|_{t^Nq^S=1}
=\frac1N\sum_{\alpha}F_N(x_1,\ldots,x_N)
\prod_{i,j=1}^{N}
\frac{E_{0,n_i}(u x_{i+1}/x_j)}
{E_{0,n_i}(x_{i+1}/x_j)}.
\tag{3}
\]

The factor \(1/N\), all cyclic allocations, and their physical incidence are part of this input. Equation (3) is a meromorphic identity obtained at generic points of the divisor. Its use below does not require a clean two-divisor intersection at \(h=0\).

Specializing \(u=p^{a+1}\) does not cause a new mixed-cycle divisor to coincide with this entire full-cycle divisor. To see this explicitly, the general critical-cycle relation is
\[
t^{L-c}u^{B-c}p^{j+c}q^{k+c}=1,
\qquad L+B+c\le N,
\qquad L,B,c,j,k\ge0,
\]
where \(L,B,c\) count the three scalar colors. On \(u=p^{a+1}\) and \(t^Nq^S=1\), generic \(p,t\) and \(\gcd(N,S)=1\) force
\[
S\mid(k+c),\qquad
L-c=\frac{N(k+c)}S,\qquad
(a+1)B-ac+j=0.
\]
If \(c\ge1\), then \(d=(k+c)/S\ge1\), so \(L=Nd+c\) and \(L+B+c\ge N+2c>N\), a contradiction. Thus \(c=0\), and the last equation forces \(B=j=0\). A nonempty cycle then has \(d\ge1\); the rank bound leaves only \(d=1\), \(L=N\), and \(k=S\), precisely the original full cycle. This excludes a new divisor merging under the \(u\)-specialization and justifies substituting it into the completed residue (3). Additional divisors can still meet it at special scalar-wall points, as distinguished below.

## Allocation-independent monomial

Theta quasi-periodicity gives

\[
\frac{\theta(p^b x;p)}{\theta(x;p)}
=(-x)^{-b}p^{-A/2}.
\tag{4}
\]

Consequently, for every \(n\ge0\),

\[
\boxed{
\frac{E_{0,n}(p^b x)}{E_{0,n}(x)}
=(-1)^{bn}p^{-An/2}
q^{b n(n+1)/2}x^{-bn}.
}
\tag{5}
\]

Let \(L_\alpha=\sum_{i=1}^{N}i n_i\). Applying (5) to all factors of (3) gives the sign \((-1)^{bNS}\), the first-nome factor \(p^{-ANS/2}\), and the remaining monomial

\[
q^{\frac{bN}{2}\sum_i n_i(n_i+1)}
\left(\prod_{i=1}^{N}x_{i+1}^{-bNn_i}\right)
\left(\prod_{j=1}^{N}x_j^{bS}\right).
\tag{6}
\]

The elementary identities

\[
\sum_i n_iK_{i+1}=\frac{S^2+\sum_i n_i^2}{2},
\qquad
\sum_jK_j=NS-L_\alpha
\]

turn (6) into

\[
t^{\frac{bNS(N-1)}2-bNL_\alpha}
q^{\frac{bNS(S+1)}2-bSL_\alpha}.
\]

The allocation-dependent factor is exactly
\((t^Nq^S)^{-bL_\alpha}=1\). Hence every allocation has the same quotient

\[
\boxed{
M_{N,S}(t,q;p)
=(-1)^{bNS}p^{-ANS/2}
t^{bNS(N-1)/2}q^{bNS(S+1)/2}.
}
\tag{7}
\]

Every exponent in (7) is integral. In particular, \(A\) is even. Define the finite allocation average

\[
W_{N,S}[F_N](t,q)
=\frac1N\sum_{n_1+\cdots+n_N=S}
F_N\bigl(1,tq^{K_2},\ldots,t^{N-1}q^{K_N}\bigr).
\tag{8}
\]

The complete physical residue is therefore

\[
\boxed{
R_{N,S,F}(t,q;p)
:=\left.(1-t^Nq^S)\mathcal I_N^U[F_N]\right|_{t^Nq^S=1}
=M_{N,S}(t,q;p)W_{N,S}[F_N](t,q).
}
\tag{9}
\]

This is a finite Laurent expression in nonzero \(p,t,q\). All theta zeros have canceled before the scalar-wall limit is taken. There is no additional condition \(\gcd(aN,S)=1\): only the primitivity \(\gcd(N,S)=1\) required by (3) is used.

On the divisor, a useful branch-independent squared identity is

\[
\boxed{
M_{N,S}^{\,2}=p^{-ANS}t^{-bN(N+S)}.
}
\tag{10}
\]

For even rank \(N=2m\), primitivity makes \(S\) odd. Equation (7) then has the simpler, branch-independent form

\[
\boxed{
M_{2m,S}
=(-1)^{bm}p^{2Am^2}s^{-bm(2m+S)}.
}
\tag{11}
\]

In particular its value at \(h=0\) is independent of \(S\). For the unfiltered insertion,

\[
\boxed{
W_{N,S}[1]
=\frac1N\binom{N+S-1}{S}
=\frac1{N+S}\binom{N+S}{N}.
}
\tag{12}
\]

Equations (9) and (12) give a closed monomial residue with its complete allocation multiplicity. Setting \(S=1\) recovers the preceding single-shift formula.

## All source branches

In the physical source coordinate, the divisor is

\[
1-t^{N+S}p^{aS}z^S=0.
\]

Put

\[
\boxed{
Z_{N,S}(h,p)
:=p^{-aS}t^{-(N+S)}
=(-1)^{N+S}p^{aN}s^{-(N+S)}.
}
\tag{13}
\]

Choose all \(S\) local holomorphic roots \(\zeta_\nu(h,p)\) of \(Z_{N,S}\). Thus \(\zeta_\nu\) are the moving source poles, and

\[
q_\nu=tp^a\zeta_\nu=-s\zeta_\nu,
\qquad q_\nu^S=t^{-N}.
\tag{14}
\]

Every \(q_\nu\), \(t\), and their inverses are holomorphic in \(h\) near zero. It follows from (9) that every branch residue

\[
R_\nu(h,p):=R_{N,S,F}(t,q_\nu;p)
\tag{15}
\]

is holomorphic there. This statement holds at source branches that also meet shorter-cycle divisors. The formula computes the complete generic full-cycle residue and then continues it; it does not interchange two intersecting residue operations.

The canonical sum of the complete simple-source polar parts is

\[
\boxed{
\mathcal Q_{N,S,F}(h,p,z)
=\frac1S\sum_{\nu=0}^{S-1}
\frac{R_\nu(h,p)}{1-z/\zeta_\nu(h,p)}.
}
\tag{16}
\]

The factor \(1/S\) is necessary because
\[
1-z^S/Z_{N,S}
=S(1-z/\zeta_\nu)+O((z-\zeta_\nu)^2).
\]
Subtracting (16) removes the generic full-cycle pole on every branch. Its source series has coefficients

\[
\boxed{
[z^D]\mathcal Q_{N,S,F}
=\frac1S\sum_\nu R_\nu\zeta_\nu^{-D},
\qquad D\ge0,
}
\tag{17}
\]

all holomorphic in \(h\).

The branch sum is an exact algebraic projection. For example, choose the finite Laurent representative from (9) and write
\[
R_{N,S,F}(t,q;p)=\sum_{r\in\mathbb Z}C_r(t,p)q^r.
\]
Then (17) becomes the finite sum

\[
\boxed{
[z^D]\mathcal Q_{N,S,F}
=(tp^a)^D\sum_{k\in\mathbb Z}
C_{D+Sk}(t,p)t^{-Nk}.
}
\tag{18}
\]

This uses only integer powers. Individual fractional powers used to label source roots do not define a new coefficient chamber. Formula (18) is independent of the choice of Laurent representative modulo \(q^S=t^{-N}\).

## Every required normal jet

Let \(m=\lfloor N/2\rfloor\). Since (17) is holomorphic in \(h\),

\[
\boxed{
[h^jz^D]\bigl(h^m\mathcal Q_{N,S,F}\bigr)=0,
\qquad 0\le j<m,\quad D\ge0.
}
\tag{19}
\]

Thus

\[
\operatorname{pr}_{<m}\!\left(h^m\mathcal I_N^U[F_N]\right)
=\operatorname{pr}_{<m}\!\left(
h^m(\mathcal I_N^U[F_N]-\mathcal Q_{N,S,F})
\right).
\tag{20}
\]

This is the whole normal jet needed by the scalar residue, not only the highest current. At first-scalar charge \(k\), the residue is

\[
-\frac{(-1)^kp^{ak}}2
[h^{m-1}](1-h)^{-k/2-1}
\left(h^m\mathcal I_N^U[F_N]\right).
\tag{21}
\]

The scalar factor in (21) is analytic at zero. Therefore subtraction of (16) leaves (21) unchanged for every \(k\), every transverse degree, and every finite marked insertion. No restriction on how these degrees grow with rank is needed for this exact vanishing statement.

## Subtraction of all primitive full-cycle families

The unsubtracted expressions (16) can contribute at source degrees below \(S\). Summing them over all \(S\) would therefore require an additional justification. Use the explicit Taylor subtraction

\[
\boxed{
\widetilde{\mathcal Q}_{N,S,F}
:=(1-T_{z,<S})\mathcal Q_{N,S,F}
=\frac{z^S}{Z_{N,S}}\mathcal Q_{N,S,F},
}
\tag{22}
\]

where \(T_{z,<S}\) keeps degrees \(0,\ldots,S-1\). The second equality follows term by term from the geometric series in (16), since every \(\zeta_\nu^S=Z_{N,S}\). The multiplier equals one on the source divisor, so (22) preserves every full-cycle residue. It begins at source degree \(S\) and is still holomorphic in \(h\), coefficientwise in \(z\).

Consequently

\[
\boxed{
\mathcal Q_{N,F}^{\mathrm{full}}
=\sum_{\substack{S\ge1\\\gcd(N,S)=1}}
\widetilde{\mathcal Q}_{N,S,F}
}
\tag{23}
\]

is a well-defined formal source series: at degree \(D\), only \(S\le D\) contribute. Equations (19)–(21) hold with (23) in place of a single family. Thus all primitive \(r=0\) full-cycle families admit a simultaneous subtraction that preserves the entire required scalar jet.

There is also an actual fixed-rank meromorphic realization. Fix \(N,p,F_N\) and any \(r<1\). On a sufficiently small \(h\)-neighborhood, the cycle-orbit values satisfy a bound uniform in \(S\) and the allocation: by (2) and (14),

\[
|x_i|=|t|^{i-1-NK_i/S},
\qquad -N\le i-1-NK_i/S\le N-1.
\tag{24}
\]

Every fixed finite Laurent polynomial \(F_N\) is therefore bounded on all these orbits, uniformly in \(S\). The number of allocations is \(O_N((S+1)^{N-1})\). Equation (10) gives

\[
\boxed{
|M_{N,S}|=|p|^{AN^2/2}|s|^{-bN(N+S)/2}.
}
\tag{25}
\]

Also

\[
|\zeta_\nu|=|p|^{aN/S}|s|^{-(N+S)/S},
\qquad
\left|\frac{z^S}{Z_{N,S}}\right|
=|p|^{-aN}|s|^{N+S}|z|^S.
\tag{26}
\]

Choose the \(h\)-neighborhood small enough that

\[
r\sup|s|<1,
\qquad
r\sup|s|^{1-bN/2}<1.
\tag{27}
\]

For all sufficiently large \(S\), the denominators in (16) are then uniformly bounded away from zero on \(|z|\le r\). Combining (22) and (24)–(27) bounds the tail by

\[
C_{N,p,F,r}(S+1)^{N-1}\lambda^S,
\qquad \lambda<1.
\tag{28}
\]

Thus the tail converges normally. The finitely many remaining terms are meromorphic, so (23) defines a meromorphic family on this neighborhood. At \(h=0\), the source-pole radii are \(|p|^{aN/S}\to1\), and only finitely many pole families meet a compact subdisk of \(|z|<1\). This supplies the promised meromorphic realization throughout the open source unit disk near the target scalar wall, understood locally in \(h\) for each compact source radius.

This convergence statement is at fixed rank with a fixed finite insertion. Its constants may depend strongly on the original filter degree and the mark count. It is not a uniform entropy-scale norm bound.

For illustration, in even rank the unfiltered residue is independent of the source branch. Equations (11)–(12) reduce (16) to

\[
\mathcal Q_{2m,S,1}
=\frac{(-1)^{bm}p^{2Am^2}s^{-bm(2m+S)}}
{1-z^S/Z_{2m,S}}
\frac1{2m+S}\binom{2m+S}{2m}.
\tag{29}
\]

At \(h=0\), every primitive \(S\) is odd and \(Z_{2m,S}=-p^{2am}\). Hence its Taylor-subtracted term is the explicit Lambert-series summand

\[
\left.\widetilde{\mathcal Q}_{2m,S,1}\right|_{h=0}
=(-1)^{bm}p^{2Am^2}
\frac1{2m+S}\binom{2m+S}{2m}
\frac{-p^{-2am}z^S}{1+p^{-2am}z^S}.
\tag{30}
\]

This regular-sector series can have genuine small source poles while contributing nothing to the required normal projection.

## Original filter and special-unitary division

For the original central or diffuse filter, retain exactly

\[
F_N(Z)=B_N\!\left(1-\frac{X_1(Z)}{N^2}\right)P_N(Z),
\qquad X_n(Z)=p_n(Z)p_n(Z^{-1}),
\tag{31}
\]

where \(P_N\) is any finite product or linear combination of marks. At each allocated orbit, the original statistic is

\[
X_1(x_\alpha)
=\left(\sum_{i=1}^{N}t^{i-1}q^{K_i}\right)
\left(\sum_{i=1}^{N}t^{1-i}q^{-K_i}\right).
\tag{32}
\]

Equations (8)–(9) retain (31)–(32) at their full prescribed degree and threshold. No favorable part of the filter or selected allocation is substituted. Every coefficient of a formal marked source is covered separately; summing an unbounded marked source with a uniform norm would require another estimate.

For \(SU(N)\), divide the complete auxiliary index by the complete physical abelian factor

\[
\mathcal A(h,p,z)=\mathcal I_1^U(t,p^{a+1},z;p).
\]

Its source-constant value is

\[
\mathcal A(h,p,0)=c_a(s)
=\frac{(p;p)_a}{\prod_{j=0}^{a}(1+sp^{-j})},
\]

which is finite and nonzero at \(h=0\). The complete abelian source has coefficients holomorphic there, so \(\mathcal A\) is a unit in the formal source ring with holomorphic normal coefficients. Therefore

\[
\mathcal Q_{N,S,F}/\mathcal A,
\qquad
\widetilde{\mathcal Q}_{N,S,F}/\mathcal A,
\qquad
\mathcal Q_{N,F}^{\mathrm{full}}/\mathcal A
\tag{33}
\]

are all holomorphic in \(h\), coefficientwise in the source. The complete normal-jet invariance (19)–(21) holds after this division. If a special-unitary marked convention uses \(X_n-1\), it remains a finite Laurent insertion and is already included in the argument. The full \(h,z\)-dependent abelian factor is retained throughout; an exterior abelian value on one pole is not used for normal coefficient extraction.

## Remaining boundary

The result removes every primitive \(t^Nq^S=1\), \(r=0\), full-cycle source family from the required scalar principal part on the terminating slice. It includes all source branches, all cyclic allocations, the original filter, arbitrary finite marks, and every normal coefficient through order \(m-1\) after clearing \(h^{-m}\).

It does not remove shorter cycles \(t^\ell q^S=1\), \(\ell<N\), whose residue retains a spectator gauge current. Nonprimitive pairs \((N,S)\) also require shorter-cycle analysis rather than application of the primitive input (3). Mixed first-nome shifts \(t^Np^Rq^S=1\), \(R>0\), introduce theta factors with nome \(q\), for which the cancellation (4) does not apply directly. The holomorphic remainder and the surviving mixed families still need a uniform bound. None of these remaining questions is settled by the fixed-rank convergence of (23), and the restriction \(u=p^{a+1}\) continues to leave the off-slice coefficient problem open.
