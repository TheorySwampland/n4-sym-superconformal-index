# Full signed trace near a cubic scalar root

Date: 2026-10-28. Status: new analytic upper bound, not independently reviewed. The original entropy proposition remains unresolved.

The complete signed index has zero added-one quadratic pressure at a regulated cubic scalar root on an independent complex neighborhood of every Schur center \(u=v=p=t\), \(0<t<1\). The bound retains every source mode and allows an arbitrary selection of Newton-rank layers, including macroscopic layers. On a scalar arc of fixed width \(\delta\) about either cubic root, its upper pressure is at most \(A\delta\). On an explicit subdomain, a complete source tail of order at least \(\varepsilon N^2\) is exponentially suppressed on a sufficiently small **fixed** arc, with the arc chosen after \(\varepsilon\) and before the rank limit.

This result bounds the assembled integral by an exactly integrated real-scalar reference. It does not assume that a nonreal Hall–Littlewood operator is positive, and it is not a statement only about the highest scalar pole residue. A separate [Hall–Littlewood note](cubic-hl.md) records the exact cubic root collapse and why fixed root jets do not by themselves control macroscopic rank.

## Setup

The [entry](../ENTRY.md), [input authority](../input/README.md), and [original problem](../input/81-n4-sym-index-dressed-entropy.md) were read in full. Use the complete source notation of [extensive-trace.md](extensive-trace.md):

\[
 n=N^2,\qquad q=xuv/p,\qquad
 f_m(w)=x^m+w(1-x^m)h_m,
\]
\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
 \qquad G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m}.
 \tag{1}
\]

The marker \(w\) occurs once per regular-source insertion; it is not Adams-substituted. At gauge rank \(j\),

\[
 I_j(w)=(1-x)e^{-wG}\int_{U(j)}
      \exp\left(\sum_{m\ge1}\frac{f_m(w)}m
                         |\operatorname{Tr}U^m|^2\right)dU.
 \tag{2}
\]

The physical \(SU(N)\) index is \(I_N(1)\). For finite Newton inversion it is convenient to define, also at algebraic rank zero,

\[
 P_j(w)=(x;x)_j e^{-wG}\int_{U(j)}
      \exp\left(\sum_{m\ge1}\frac{f_m(w)}m
                         |\operatorname{Tr}U^m|^2\right)dU,
 \qquad P_0=e^{-wG}.
 \tag{3}
\]

For \(j\ge1\), this is \(P_j=D_jI_j\), where \(D_j=\prod_{k=2}^j(1-x^k)\).

Fix \(\tau>0\), let \(\zeta=e^{2\pi i/3}\) or its conjugate, and put

\[
 r=e^{-\tau/n},\qquad x=\zeta r e^{i\theta}.
 \tag{4}
\]

Assume that an independent physical transverse domain and constants \(w_0>1\), \(T<1\), and \(0<\kappa<\sqrt3/2\) obey

\[
 \boxed{\quad |w h_m(x,u,v,p)|\le\kappa T^{m-1}
 \quad(m\ge1,\ |w|\le w_0).\quad}
 \tag{5}
\]

It is enough that (5) hold on the scalar arc under consideration. Two explicit physical domains satisfying it are given below.

## Scalar comparison

Set

\[
 c=\frac{1-\kappa}{2},\qquad
 \kappa_1=\frac{\kappa+\sqrt3/2}{2},\qquad
 \mu=1-\frac{2\kappa_1}{\sqrt3}>0,
\]
\[
 d=\frac{\mu}{1+\kappa},\qquad
 A=\frac{2\kappa}{d(1-T)},\qquad
 s=r^c.
 \tag{6}
\]

For all sufficiently large \(N\),

\[
 s\ge\max\left\{T,\frac{\kappa}{1-c},
                         \frac{\kappa}{\kappa_1}\right\}.
 \tag{7}
\]

Every number on the right is strictly less than one. The following comparison holds for every mode, with no truncation:

\[
 \boxed{
 \operatorname{Re}f_m(w)
 \le s^m+\frac{2\kappa}{d}\,m|\theta|T^{m-1}.}
 \tag{8}
\]

At \(\theta=0\), the second term vanishes exactly.

To prove this, write \(a_m=\kappa T^{m-1}\) and \(v=r^m\). From (7),

\[
 a_m\le\frac{\kappa}{s}\,v^c,
 \qquad \frac{\kappa}{s}\le\min(1-c,\kappa_1).
 \tag{9}
\]

If \(3\mid m\), then

\[
 \frac{v^c-v}{1-v}
 =v^c\frac{1-v^{1-c}}{1-v}
 \ge(1-c)v^c\ge a_m.
 \tag{10}
\]

The first inequality is the tangent-line inequality for the concave function \(v^{1-c}\). At the exact cubic phase this gives \(v+(1-v)a_m\le v^c=s^m\). At phase displacement \(\theta\), use

\[
 \operatorname{Re}(ve^{im\theta})\le v,\qquad
 |1-ve^{im\theta}|\le1-v+vm|\theta|.
\]

Thus the excess above \(s^m\) is at most \(a_m m|\theta|\), which is covered by (8).

If \(3\nmid m\), the scalar phase at \(\theta=0\) is \(\zeta\) or \(\bar\zeta\). The elementary inequality

\[
 \sqrt{1+v+v^2}\le\frac2{\sqrt3}\left(1+\frac v2\right)
 \quad(0\le v\le1)
 \tag{11}
\]

follows by squaring; the difference is \((1-v)(1+2v)/3\). Since \(v^{1-c}\ge v\), equations (9)–(11) yield

\[
 \frac{-v/2+a_m\sqrt{1+v+v^2}}{v^c}
 \le-\frac v2+\frac{2\kappa_1}{\sqrt3}
                    \left(1+\frac v2\right)
 \le1-\mu.
 \tag{12}
\]

This is a uniform margin for all nonzero cubic residue classes. A phase change \(m\theta\) increases the left side by at most \((1+\kappa)m|\theta|\): indeed \(|z-z_0|\le vm|\theta|\) for \(z=\zeta^mve^{im\theta}\), and \(a_m\le\kappa\). If \(m|\theta|\le d\), the margin in (12) absorbs the change. Otherwise the coarse estimate

\[
 \operatorname{Re}f_m(w)\le v+2a_m
 \le v^c+\frac{2a_m}{d}m|\theta|
 \tag{13}
\]

proves (8). This last step controls arbitrarily high modes near other scalar resonances without replacing the signed source by a finite-mode head.

## Complete integral and rank selection

The real-scalar reference is exactly

\[
 \int_{U(j)}\exp\left(\sum_{m\ge1}\frac{s^m}{m}
                         |\operatorname{Tr}U^m|^2\right)dU
 =\frac1{(s;s)_j}.
 \tag{14}
\]

This follows directly by the Schur Cauchy identity and Haar orthogonality: the integral is \(\sum_{\ell(\lambda)\le j}s^{|\lambda|}\). The Hall–Littlewood conventions and original finite-rank trace identity are also recorded in [Huang, Sections 2.2–2.3](https://arxiv.org/html/2610.18452v1#S2.SS2); positivity of a nonreal Hall–Littlewood form is not used here.

Equations (5) and (8) give

\[
 |wG|\le 2\kappa\sum_{m\ge1}\frac{T^{m-1}}m=:G_*,
 \qquad
 \sum_{m\ge1}\frac{(\operatorname{Re}f_m-s^m)_+}{m}
 \le A|\theta|.
 \tag{15}
\]

Because \(|\operatorname{Tr}U^m|^2\le j^2\), (2)–(3) and the exact integration (14) prove

\[
 |I_j(w)|\le\frac{2e^{G_*+Aj^2|\theta|}}{(s;s)_j},
 \qquad
 |P_j(w)|\le\frac{2^j e^{G_*+Aj^2|\theta|}}{(s;s)_j}.
 \tag{16}
\]

The second formula includes \(j=0\). Uniformly for \(j\le N\),

\[
 (s;s)_j^{-1}
 \le\frac{(n/(c\tau))^j}{j!}
          \exp\left(\frac{c\tau j(j+1)}{2n}\right)
 =\exp\{O_{c,\tau}(N\log(N+1))\}.
 \tag{17}
\]

This is an upper bound on the actual complete signed integral. In particular, at the exact regulated cubic root it has zero added-one pressure.

The bound also survives arbitrary Newton-rank selections. Use the exact finite inversion from [nonreal-trace.md, equations (2) and (9)](nonreal-trace.md):

\[
 B_\ell(w)=\sum_{j=0}^{\ell}
 \frac{(-1)^{\ell-j}x^{(\ell-j)(\ell-j-1)/2}P_j(w)}
      {(x;x)_j(x;x)_{\ell-j}},
\]
\[
 P_{N,\Lambda}(w)=\sum_{\ell\in\Lambda_N}
            \frac{(x;x)_N}{(x;x)_{N-\ell}}B_\ell(w),
 \qquad I_{N,\Lambda}=P_{N,\Lambda}/D_N,
 \tag{18}
\]

where \(\Lambda_N\subseteq\{0,\ldots,N\}\) is arbitrary. These are complete rank layers, not termwise pieces of a residue.

On the physical scalar circle,

\[
 |1-x^k|\ge1-r^k,\qquad
 |(x;x)_N/(x;x)_{N-\ell}|\le2^\ell.
 \tag{19}
\]

Each inverse denominator in (18) has at most \(N\) factors and costs \(\exp\{O_\tau(N\log(N+1))\}\), by the same argument as (17). The two finite sums and the factor \(D_N^{-1}\) have the same subquadratic cost. Therefore

\[
 \boxed{
 \sup_{\substack{|\theta|\le\delta,\ |w|\le w_0\\
                  \text{physical transverse domain},\ \Lambda_N}}
 |I_{N,\Lambda}(\zeta e^{-\tau/N^2+i\theta};w)|
 \le\exp\{A\delta N^2+O(N\log(N+1))\}.}
 \tag{20}
\]

All constants are uniform through every integer rank. The estimate permits, for example, \(\Lambda_N=\{\lceil aN\rceil,\ldots,\lfloor bN\rfloor\}\), without discarding either endpoint fraction.

Two direct consequences are

\[
 \sup_{\text{domain},\,\Lambda_N}
 \frac1{N^2}\log\bigl(1+
       |I_{N,\Lambda}(\zeta e^{-\tau/N^2};1)|\bigr)\longrightarrow0,
 \tag{21}
\]

and, for every sequence \(\delta_N\downarrow0\), the same limit holds uniformly on \(|\theta|\le\delta_N\). No relation between \(N\delta_N\) and one is needed. For a raw logarithm the result is only an upper rate; no complex-domain nonvanishing is asserted.

## Extensive source on a fixed arc

Since (18) is a finite linear combination of complete integral functions, it is entire in the marker \(w\) on every strict physical torus. Cauchy's formula and a geometric sum imply, with \(R=\lceil\varepsilon N^2\rceil\),

\[
 |I_{N,\Lambda}^{\ge R}(x;1)|
 \le\frac{w_0^{-R}}{1-w_0^{-1}}
       \sup_{|w|=w_0}|I_{N,\Lambda}(x;w)|.
 \tag{22}
\]

Thus the complete source tail obeys

\[
 \boxed{
 \limsup_N\frac1{N^2}\log
 \sup_{\substack{|\theta|\le\delta,\ \text{domain}\\\Lambda_N}}
 |I_{N,\Lambda}^{\ge\lceil\varepsilon N^2\rceil}
            (\zeta e^{-\tau/N^2+i\theta};1)|
 \le A\delta-\varepsilon\log w_0.}
 \tag{23}
\]

For every fixed \(\varepsilon>0\), choosing

\[
 0<\delta_\varepsilon\le
           \frac{\varepsilon\log w_0}{2A}
 \tag{24}
\]

gives an upper rate at most \(-\varepsilon\log w_0/2<0\). This arc has positive width independent of \(N\). The entire original source, its singlet factor, and arbitrary macroscopic rank layers remain present throughout the estimate.

## Physical transverse domain

### Entire transverse phase torus

If

\[
 \max\{|u|,|v|,|p|,|uv/p|\}\le t<1,\qquad p\ne0,
 \tag{25}
\]

then for every \(|x|\le1\),

\[
 |h_m|\le\frac{6t^m}{(1-t^m)^2}
 \le\frac{6t}{(1-t)^2}t^{m-1}.
 \tag{26}
\]

For example,

\[
 t=T=\frac1{16},\qquad w_0=\frac32,\qquad \kappa=\frac23
 \tag{27}
\]

satisfy (5), since \(w_0\,6t/(1-t)^2=16/25<2/3\). This includes all phases on the original physical transverse torus \(|u|=|v|=|p|=1/16\), and an open independent transverse region. Both cubic roots are covered with the same constants.

### Neighborhood of a Schur center

A larger-domain version is available around \(u=v=p=t\). Take

\[
 0<t<\frac{\sqrt3}{4-\sqrt3},\qquad
 a_0=\frac{2t}{1+t}<\frac{\sqrt3}{2},\qquad
 T_0=\frac{t(1+t)}{1+t^2},\qquad T_1=\frac{1+t}{2}.
 \tag{28}
\]

Choose \(w_0>1\) and \(\kappa\) with \(w_0a_0<\kappa<\sqrt3/2\), and choose \(\max(T_0,T_1)<T<1\). At the center, for every \(|x|\le1\),

\[
 h_m^{(0)}=\frac{(1-x^m)t^m}{1-x^mt^m},\qquad
 |h_m^{(0)}|\le\frac{2t^m}{1+t^m}\le a_0T_0^{m-1}.
 \tag{29}
\]

The first inequality follows from the maximum modulus principle applied to \((1-z)/(1-t^mz)\); its circle maximum occurs at \(z=-1\). The second follows by bounding successive ratios by \(T_0\).

Now choose

\[
 0<\eta\le\min\left\{
 \frac t2,\frac{T_1-t}{8},
 \frac{(\kappa/w_0-a_0)(1-T_1)^4(1-T_1/T)^2}{20}
 \right\},
\]
\[
 |u-t|,\ |v-t|,\ |p-t|<\eta.
 \tag{30}
\]

These are three independent complex disks. As in the elementary perturbation estimate in [extensive-trace.md](extensive-trace.md), \(|uv/p-t|\le7\eta\), all transverse moduli are at most \(T_1\), and uniformly for every \(|x|\le1\),

\[
 |h_m-h_m^{(0)}|
 \le\frac{20m\eta T_1^{m-1}}{(1-T_1)^4}.
 \tag{31}
\]

The bound \(m(T_1/T)^{m-1}\le(1-T_1/T)^{-2}\) and (30) now imply (5). The full comparison therefore holds on an independent complex neighborhood, including points with \(u\ne p\); it is not confined to the exact Schur specialization.

### Unmarked trace at every Schur center

The upper restriction on \(t\) in (28) is needed for a marker disk about zero of radius greater than one. For the physical unmarked index \(w=1\), the full-integral and arbitrary-rank bounds extend to an independent complex neighborhood of every center \(u=v=p=t\), \(0<t<1\).

Here is a direct version with explicit constants. Set

\[
 T_1=\frac{1+t}{2},\qquad T_1<T<1,\qquad
 C=\frac{20}{(1-T_1)^4(1-T_1/T)^2},\qquad
 c=\frac{1-t}{4},
 \tag{32}
\]
\[
 0<\eta\le\min\left\{\frac t2,\frac{T_1-t}{8},
                         \frac{1-t}{8C}\right\},\qquad
 |u-t|,\ |v-t|,\ |p-t|<\eta.
 \tag{33}
\]

Equations (29) and (31) imply, uniformly for \(|x|\le1\),

\[
 |h_m-h_m^{(0)}|\le C\eta T^{m-1},\qquad
 |h_m|\le K T^{m-1},\qquad K=2t+C\eta.
 \tag{34}
\]

For all sufficiently large \(N\), \(s=r^c\) satisfies

\[
 s\ge\max\left\{T,\frac{t+C\eta}{1-c},t+2C\eta\right\}<1.
 \tag{35}
\]

In (35), the inequality \(<1\) refers to the fixed maximum on the right; it follows from (33). Write \(a=t^m\), \(z=x^m\), and let \(F_0(z,a)\) be the full letter at the center. The exact identities

\[
 F_0(z,a)=\frac{z+a-2za}{1-za}
        =a+\frac{(1-a)^2z}{1-az}
 \tag{36}
\]

give two useful bounds. First, if \(\operatorname{Re}z\le0\), then \(\operatorname{Re}F_0\le a\), because

\[
 \operatorname{Re}\frac z{1-az}
       =\frac{\operatorname{Re}z-a|z|^2}{|1-az|^2}\le0.
\]

Second, for every \(|z|=v<1\), the real part is maximized at \(z=v\), so

\[
 \operatorname{Re}F_0(z,a)
 \le v+\frac{(1-v)^2a}{1-av}\le v+(1-v)a.
 \tag{37}
\]

The maximum follows either from the real circle image of the Möbius function in (36), or by differentiating its real part with respect to \(\cos\arg z\).

If \(3\mid m\), use (37) and

\[
 |1-r^me^{im\theta}|\le1-r^m+r^m m|\theta|.
\]

The perturbation from the center then gives

\[
 \operatorname{Re}f_m(1)
 \le r^m+(1-r^m)\{t^m+C\eta T^{m-1}\}
                     +C\eta m|\theta|T^{m-1}
 \le s^m+C\eta m|\theta|T^{m-1},
 \tag{38}
\]

where (10) and (35) prove the last step. If \(3\nmid m\) and \(m|\theta|\le\pi/6\), then \(\operatorname{Re}x^m\le0\), so (34)–(36) give

\[
 \operatorname{Re}f_m(1)
 \le t^m+2C\eta T^{m-1}\le s^m.
 \tag{39}
\]

For the remaining modes, the coarse estimate is

\[
 \operatorname{Re}f_m(1)\le r^m+2KT^{m-1}
 \le s^m+\frac{12K}{\pi}m|\theta|T^{m-1}.
 \tag{40}
\]

Thus (8), (20), and (21) hold for the unmarked index throughout (33), with

\[
 A\ \text{replaced by}\quad
 A_t=\frac{\max(C\eta,12K/\pi)}{1-T}.
 \tag{41}
\]

This gives zero added-one pressure at the exact cubic regulator, and on every shrinking cubic arc, for every fixed \(0<t<1\) with independent complex transverse perturbations. It also keeps arbitrary rank selections. The marker-tail conclusion (23) is not asserted on this larger domain. At the exact unperturbed Schur center, (37) alone supplies the scalar comparison at every scalar phase, so the full circle has subquadratic added-one pressure there.

## Scope and gap

Equations (20)–(24) are full signed-integral bounds with macroscopic rank retained. They require no large-rank saddle expansion, no root residue truncation, no positive metric for a complex Hall–Littlewood parameter, and no finite-rank numerical search. They establish a fixed-width suppression statement for a complete extensive source tail near a genuinely nonreal scalar root.

This is not yet an entropy-preserving deletion from the original coefficient extraction. On the entire-phase torus (27), a prefix \(0\le a,H\le C_0N^2\) pays the Cauchy weight \(\exp\{C_0\log(16)N^2+O(1)\}\). Thus the restricted coefficient contribution is bounded only by the rate

\[
 C_0\log16+A\delta-\varepsilon\log(3/2).
 \tag{42}
\]

At small source fraction \(\varepsilon\), this need not be negative. The independent disks (30) control only a transverse phase patch and cannot replace an entire origin-centered extraction torus. Neither bound supplies a nonzero lower bound on the signed trace, and neither identifies the four-charge localized norm with the gravitational entropy.

The useful remaining target is to lower the Cauchy cost or obtain signed control on the complementary physical transverse phase region. The exact cubic root algebra in the companion note organizes finite root jets, but macroscopic Newton length first enters at root derivative order proportional to \(N\). A uniform resummation of those derivatives would be additional information beyond the present comparison theorem.
