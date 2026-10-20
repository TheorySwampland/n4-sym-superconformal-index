# Double scalar trace-face obstruction

Date: 2026-10-20. Two simple Cauchy poles with the same one-sided prescription can have an unbounded jointly integrated boundary value on a compact real trace section, even when each shift separately satisfies the rectangular endpoint margin used for one marked root. An entire constant amplitude already gives a logarithmic divergence. A related two-edge chain gives logarithmic divergence with one confluent derivative and inverse-regulator divergence with two. These are explicit model obstructions to a general boundary theorem based only on individual edge margins; they do not prove that an uncancelled instance occurs in the complete physical current at any specified deficit.

The one-marked-root theorem and its endpoint condition are in [squashed-boundary-light.md](squashed-boundary-light.md), equations (14)–(24). The common real trace convention is in [double-scalar-common-mean.md](double-scalar-common-mean.md), equation (4). Neither existing fixed-block statement asserts the multi-pole estimate ruled out here.

## Two-pole trace example

Let

$$
\mathcal P=\{(x,a,b)\in[-1,1]^3:x+a+b=0\},
\qquad
u=x-a-\frac32,
\qquad
v=x-b-\frac32.
\tag{1}
$$

For $\delta>0$, define the delta-normalized trace integral

$$
I_\delta
=\int_{[-1,1]^3}
\frac{\delta_0(x+a+b)}{(u-i\delta)(v-i\delta)}\,dx\,da\,db
=\int_{-1}^1\int_{\max(-1,-1-x)}^{\min(1,1-x)}
\frac{da\,dx}
{(x-a-\frac32-i\delta)(2x+a-\frac32-i\delta)}.
\tag{2}
$$

Here $\delta_0$ denotes the real Dirac delta, distinct from the positive regulator $\delta$. The amplitude is the entire function $1$. Both edge denominators use the same prescription, and both shifts $3/2$ have distance $1/2$ from the nearest element of $\{0,-2,2\}$. Thus they each obey the individual endpoint condition for the interval $[-1,1]$.

Nevertheless,

$$
I_\delta=-\frac{2\pi i}{3}\log\frac1\delta+O(1)
\qquad (\delta\downarrow0).
\tag{3}
$$

The implied bound is independent of $\delta$. In particular, no norm bound uniform in the one-sided regulator exists for this functional, even with a constant holomorphic amplitude and fixed individual endpoint margins.

The induced Hausdorff measure is not $dx\,da$: under $(x,a)\mapsto(x,a,-x-a)$, the Gram determinant is $3$. Consequently

$$
d\mathcal H^2_{\mathcal P}=\sqrt3\,dx\,da,
\qquad
\int_{\mathcal P}\frac{d\mathcal H^2}{(u-i\delta)(v-i\delta)}
=-\frac{2\pi i}{\sqrt3}\log\frac1\delta+O(1).
\tag{4}
$$

Equations (3) and (4) therefore distinguish the two trace normalizations explicitly.

## Exact calculation

Set $s=1-x$ and $t=a+1/2$. The two denominators become

$$
u-i\delta=-s-t-i\delta,
\qquad
v-i\delta=-2s+t-i\delta.
\tag{5}
$$

For $0\le s\le1$, the $t$ interval is $[-1/2,s+1/2]$. For $1\le s\le2$, it is $[s-3/2,3/2]$. The partial fraction identity is

$$
\frac1{(-s-t-i\delta)(-2s+t-i\delta)}
=-\frac1{3s+2i\delta}
\left(\frac1{t-2s-i\delta}-\frac1{t+s+i\delta}\right).
\tag{6}
$$

Fix $0<\eta<1/4$. For $0\le s\le\eta$, integration in $t$ and use of the principal logarithm give

$$
\begin{aligned}
N(s,\delta)
&=\left[\log(t-2s-i\delta)-\log(t+s+i\delta)\right]_{-1/2}^{s+1/2},\\
N(s,0^+)
&=2\log\frac{1/2-s}{1/2+2s}+2\pi i,\\
N(s,\delta)&=2\pi i+O(s+\delta).
\end{aligned}
\tag{7}
$$

Every logarithm argument at these integration endpoints stays a fixed distance from zero. The error in (7), divided by $3s+2i\delta$, is uniformly bounded. Thus the contribution of this interval is

$$
-2\pi i\int_0^\eta\frac{ds}{3s+2i\delta}+O(1)
=-\frac{2\pi i}{3}\log\frac1\delta+O(1).
\tag{8}
$$

For $\eta\le s\le2$, the factor $(3s+2i\delta)^{-1}$ is uniformly bounded. All remaining endpoint logarithms have affine arguments in $s$ with nonzero slope whenever they vanish. Their absolute integrals are uniformly bounded, including the individual endpoint contacts at $s=1/2$. This proves (3) for the full hexagon, without a cutoff amplitude or any omitted face contribution.

The simultaneous real pole intersection is unique:

$$
(x,a,b)=(1,-1/2,-1/2).
\tag{9}
$$

It lies on the face $x=1$. The two induced $t$ poles in (5) approach that point from opposite sides, so the transverse $t$ integral produces the effective pole $(3s+2i\delta)^{-1}$ at the endpoint $s=0$.

## Geometric condition

On a trace section $x+a+b=T$, replace the shifts in (1) by $c$ and $d$. The simultaneous pole equations are

$$
x-a=c,
\qquad x-b=d,
\qquad
(x,a,b)
=\left(\frac{T+c+d}{3},\frac{T-2c+d}{3},\frac{T+c-2d}{3}\right).
\tag{10}
$$

For a common interval $[A,B]$, the possible face contacts therefore depend on the three linear combinations in (10), not just on the individual distances of $c,d$ from $0,\pm(B-A)$. In the example, $T=0$ and $c+d=3B$.

Writing $n_u=(1,-1,0)$, $n_v=(1,0,-1)$, $\tau=(1,1,1)$ and $e_x=(1,0,0)$ gives

$$
n_u+n_v=3e_x-\tau.
\tag{11}
$$

Thus, modulo the real trace normal, a positive sum of the two pole normals is the normal to the contacting face. This is the geometric resonance behind (8). Same-sidedness of the separate edge coordinates does not exclude it.

A multi-pole extension needs a condition or a cancellation mechanism that handles such simultaneous face contacts. Possible inputs include uniform separation of the relevant component sums from all induced face values, a numerator zero at the contacting intersection, or an exact sum with additional inherited face currents that cancels the divergent term. The calculation itself supplies none of those inputs for the physical current.

## Chain and confluence example

There is also an obstruction before imposing a trace. Fix $0<c<1$, let $(x,a,b)\in[0,1]^3$, and put

$$
u=x-a-c,
\qquad v=a-b+c,
\qquad
J_{mn}(\delta)=\int_{[0,1]^3}\frac{dx\,da\,db}{(u-i\delta)^m(v-i\delta)^n}.
\tag{12}
$$

Both individual edge shifts, $c$ and $-c$, have a positive endpoint margin from $\{0,-1,1\}$. Their directed path sum is zero. With $y=a+c$, direct integration of the two squared poles gives

$$
\begin{aligned}
J_{22}(\delta)
&=\int_c^{1+c}
\left|\frac1{y-1+i\delta}-\frac1{y+i\delta}\right|^2\,dy\\
&=\frac{\pi}{\delta}+O(1).
\end{aligned}
\tag{13}
$$

Indeed, the square of the first term integrates to $\pi/\delta+O(1)$, the second term is uniformly bounded because $y\ge c$, and the signed cross term has a bounded logarithmic primitive. The contact occurs at $x=b=1$, $a=1-c$. The induced poles in the central variable $a$ approach from opposite sides, despite the common edge prescription.

Already one squared edge gives

$$
\begin{aligned}
J_{21}(\delta)
&=\int_c^{1+c}
\left(\frac1{y-1+i\delta}-\frac1{y+i\delta}\right)
\left(\log(y-i\delta)-\log(y-1-i\delta)\right)\,dy\\
&=-2\pi i\log\frac1\delta+O(1).
\end{aligned}
\tag{14}
$$

For the last equality, all terms except

$$
-\int_{c-1}^{c}\frac{\log(s-i\delta)}{s+i\delta}\,ds
\tag{15}
$$

are uniformly bounded. In (15), use

$$
\log(s-i\delta)=\log(s+i\delta)-2i\arg(s+i\delta).
\tag{16}
$$

The first term has the bounded primitive $\tfrac12\log^2(s+i\delta)$ at the fixed nonzero endpoints. On the negative interval, replacing $\arg(s+i\delta)$ by $\pi$ away from $|s|\le\delta$ makes an integrable error bounded uniformly in $\delta$; the remaining integral is $2\pi i\log\delta+O(1)$. The positive interval and $|s|\le\delta$ contribute $O(1)$. This proves (14).

This chain is a model with an incoming and an outgoing edge at the central vertex. It is not a star in which every edge is oriented from a core coordinate to a marked coordinate. Conversely, the trace example (1) is such a star and needs no higher pole order. The distinction matters when matching either example to an exact current.

## Scope

These examples rule out a blanket claim that individual endpoint margins and same-sided Cauchy prescriptions suffice for all compact multi-marked trace functionals and their confluent derivatives. They do not contradict the one-marked fixed-deficit result, which has only one singular raw moment and a separate real-trace analysis.

In particular, the first example has only one core variable and two marks. Extra analytic core variables can smooth its trace pushforward by convolution. An integrable high-FI estimate for the entire joint functional can therefore succeed at large rank even though this three-variable fixed-trace restriction diverges. The conditional graph estimate in [double-scalar-cauchy-graph.md](double-scalar-cauchy-graph.md) makes the surviving analytic-direction count explicit. Neither the present example nor its nonintegrable local trace tail is a physical growing-rank counterexample.

No physical realization at deficit three, or at any other specified deficit, is established here. In particular, a small return displacement relative to a wide compact core can avoid the specific resonance (10) at fixed deficit. A growing-deficit proof must identify the actual graph, the trace after retained endpoint curtains, the possible component displacement sums, and any determinant or grouped-current zero before using this model obstruction to decide its fate.
