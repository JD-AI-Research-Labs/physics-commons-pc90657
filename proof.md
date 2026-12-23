# No convergent thermodynamic sequence on the completed algebra of PC-90657

## 1. Statement

[PC-90657](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90657) requires a **sequence** of periodic boxes, a vacuum extension outside each fundamental cube, and pointwise convergence of the canonical states on the **bounded sector completion** $\mathcal A_{\rm gi}$. These conventions appear in the [accepted proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/5025) and the [clarification of the algebra](https://github.com/OpenRSI-Foundation/physics-commons/issues/5025#issuecomment-7977283149).

**Theorem 1.** Let $\ell>0$, $L_j/\ell\in\mathbb N$, $L_j\to\infty$ and $N_j\to\infty$. Let $\omega_j$ be any normal $N_j$-particle states on the cubic tori, invariant under simultaneous translations by $\ell\mathbb Z^3$. Embed each by the prescribed vacuum extension. No subsequence converges weak-* on $\mathcal A_{\rm gi}$.

In fact, from any such sequence we can select a subsequence and construct a single positive contraction $X\in\mathcal A_{\rm gi}$ for which the reindexed states satisfy

$$
\omega_{2k-1}(X)\ge 3/8,\qquad \omega_{2k}(X)<1/16 .
\tag{1}
$$

For the proposed Hamiltonian the periodized interaction is bounded at fixed $L$ by summability of the inverse-sixth-power tail. For fixed $N,L$ the potential is a bounded perturbation of the torus kinetic operator, so the positive-temperature canonical state is normal. The kinetic term and pair interaction are translation invariant. The pinning field has $\ell\mathbb Z^3$ among its periods. Thus the canonical state has exactly the invariance required here, even at fixed $\eta>0$. Positive limiting density ensures $N_j\to\infty$.

Consequently the **first** weak-* limit demanded in the problem is impossible at every positive parameter point. The further requirements cannot be satisfied together as written. The obstruction is independent of the physics of the possible ordered phases. Section 5 shows how well the very same Gibbs states can behave locally.

## 2. Two facts about the algebra

Write $\mathcal F=\bigoplus_{r\ge0}\mathcal F_r$ for the Bose Fock space over $L^2(\mathbb R^3)$. Let $\mathcal A_0$ be the particle-number-preserving part of the resolvent algebra before the sector completion. We use two properties of [D. Buchholz, *The resolvent algebra of non-relativistic Bose fields*, §3, pp. 9 and 15–16](https://arxiv.org/pdf/1709.08107v7#page=15).

1. If $E$ is a finite-dimensional complex subspace of smooth compactly supported one-particle functions and $P_E$ its orthogonal projection, put $n(E)=d\Gamma(P_E)$. Its individual occupation projections belong to $\mathcal A_0$. Indeed on the Fock factor over $E$ these are finite-rank projections in the compact ideal of the finite-mode resolvent algebra, tensored with the identity on the complementary factor. They preserve total particle number. This gives both $\mathbf 1_{\{0\}}(n(E))$ and $\mathbf 1_{[q,\infty)}(n(E))$ for each positive integer $q$, the latter by taking the complement of a finite sum.
2. A uniformly bounded sequence from $\mathcal A_0$ whose restrictions to $\bigoplus_{r=0}^p\mathcal F_r$ eventually stabilize for every $p$ defines an element of $\mathcal A_{\rm gi}$. Its restriction to each such sum is the stabilized operator. This follows directly from the bounded completion, or the characterization at the end of §3 in the cited paper.

The second property lets us assemble tests on arbitrarily large length scales. We never assume that an arbitrary function of the **total** particle number belongs to this algebra.

## 3. An event seen in one box and rare in all later boxes

We construct a subsequence, still indexed by $j=1,2,\ldots$, and projections $D_j\in\mathcal A_0$. Set $q_j=\lceil N_j/2\rceil$ and $K_j=2^{j+4}$. The required properties are

$$
\begin{aligned}
 & q_j>N_i\quad (i<j),\qquad D_j|_{\mathcal F_r}=0\quad(r<q_j),\\
 & \omega_j(D_j)\ge3/4,\qquad
   \omega_k(D_j)\le\frac{1}{K_j+1}\quad(k>j).
\end{aligned}
\tag{2}
$$

**Geometry.** Write $Q_j$ for the fundamental cube and $B_j$ for its interior after removing a layer of width $\ell$ on every face. For centered expanding cubes one may simply choose a subsequence so large that, for every earlier $j$, the new cube contains the $2K_j+1$ sets

$$
B_j+s d_j,\qquad s=0,\ldots,2K_j,\qquad d_j=L_j e_1 ,
\tag{3}
$$

where $e_1$ is the first coordinate vector. Their closures are mutually disjoint. The shift $d_j$ is in $\ell\mathbb Z^3$.

Here are details allowing even varying choices of origin. A fundamental cube for $L_j\mathbb Z^3$ has side $L_j$ and is axis aligned up to permuting and reversing axes. Indeed its interior must be disjoint from each translate by $L_j e_i$. In cube coordinates each $e_i$ must therefore have a component of magnitude at least one, forcing alignment. Pass to a subsequence along which all six coordinate endpoints converge in the extended real line. If in any direction the lower endpoint tends to $+\infty$ or the upper one to $-\infty$, choose pairwise disjoint cubes and use the simpler construction below. Otherwise the interiors limit in each coordinate to a line or half-line, since the lengths tend to infinity. Every compact subset of the resulting open product lies in all sufficiently late cubes. After discarding an initial segment, $\overline B_j$ lies in that product, by the width-$\ell$ trimming at any finite limiting face. Choose the sign of $d_j=\pm L_j e_1$ toward an unbounded end of the first factor. All the finitely many sets in (3), including their closures, are then in the open product. Recursively choose each next cube to contain all earlier arrays, enforcing $q_k>N_j$ for every earlier $j$ as well. The particle-number condition is possible since $N_k\to\infty$, and we impose it also when selecting disjoint cubes.

**A large occupation.** The cube $Q_j$ tiles into $(L_j/\ell)^3$ cells of side $\ell$. All cells have equal expected particle count by periodic translation invariance. Consequently the expected number in $B_j$ is $N_j(1-2\ell/L_j)^3$. Discard small boxes at the outset so this exceeds $7N_j/8$. Choose a finite-dimensional $E_j\subset C_c^\infty(B_j)$ with

$$
\omega_j(n(E_j))>7N_j/8 .
$$

Indeed choose increasing finite-dimensional subspaces of $C_c^\infty(B_j)$ with dense union in $L^2(B_j)$. Their projections converge strongly to the projection onto $L^2(B_j)$. On a fixed particle sector the corresponding counts converge strongly with norm at most $N_j$, so normal expectations converge. These counts are evaluated in the finite state, without needing any unbounded observable in $\mathcal A_{\rm gi}$.

Let $E_{j,s}$ be the translate of $E_j$ by $s d_j$. Denote the event of occupation at least $q_j$ in $E_{j,s}$ by $P_{j,s}$ and the event of zero occupation by $Z_{j,s}$, both spectral projections. On the $N_j$-sector,

$$
n(E_j)\le (N_j/2)(1-P_{j,0})+N_j P_{j,0}.
$$

Thus $\omega_j(P_{j,0})>3/4$.

**Empty copies.** In the case (3) define

$$
D_j=P_{j,0}\prod_{s=1}^{K_j} Z_{j,s}.
$$

The factors commute by disjoint supports. All the shifted modes are outside $Q_j$ and hence in the vacuum of state $j$. This gives the lower bound in (2), and the occupation threshold gives its sector vanishing.

In any selected later cube $Q_k$, consider the $K_j+1$ projections

$$
D_{j,h}=P_{j,h}\prod_{s=1}^{K_j}Z_{j,h+s},
\qquad h=0,\ldots,K_j.
$$

All are translates of $D_j=D_{j,0}$ by lattice periods **inside the later torus**, since (3) fits in its fundamental cube. In particular no modes wrap around the boundary during these shifts of the tested supports. Their expectations coincide. If $h<h'$, the event $D_{j,h}$ requires vacuum precisely in a factor where $D_{j,h'}$ requires at least one particle. They are therefore pairwise orthogonal. Their sum is bounded by the identity, proving the upper bound in (2).

In the disjoint-cube case take $D_j=P_{j,0}$ alone, with no translated modes. It has zero expectation in every other selected box by the vacuum extension. This completes the construction in all cases.

## 4. One observable for the whole sequence

The $D_j$ at different scales need not commute. For each integer $b\ge1$ put

$$
S_b=\sum_{\substack{1\le j\le b\\j\ {\rm odd}}}D_j,
\qquad X_b=1-(1+S_b)^{-1}.
$$

By continuous functional calculus $X_b$ is a positive contraction in $\mathcal A_0$. Its restrictions to every finite sum of particle sectors eventually stabilize, since $q_j\to\infty$ and all the summands preserve particle number. Section 2 gives the single positive contraction $X\in\mathcal A_{\rm gi}$ defined by those restrictions.

For odd $j$ and $b\ge j$, inversion reverses positive definite operator order, so

$$
X_b\ge 1-(1+D_j)^{-1}=\tfrac12 D_j.
$$

For even $j$, on its $N_j$-particle sector we have $X_b\le S_b$ and all summands with index greater than $j$ vanish. Taking sufficiently large $b$ for each state now gives

$$
\omega_j(X)\ge3/8\quad (j\ {\rm odd}),\qquad
\omega_j(X)\le \sum_{i<j}\frac1{K_i+1}
<\sum_{i\ge1}2^{-i-4}=\frac1{16}\quad(j\ {\rm even}).
$$

This proves (1). The construction can start from any proposed convergent subsequence. Its further subsequence would have to converge on every fixed observable, including this $X$, a contradiction.

**Scope.** Weak-* compactness still gives cluster points via subnets. It does not supply a common convergent subsequence on this algebra. See also the discussion immediately preceding [Buchholz, *Resolvent algebras and limit states of interacting canonical ensembles*, Theorem 2.3](https://arxiv.org/pdf/2607.10283v3#page=9), which distinguishes cluster points from convergence of the sequence. That work treats confined systems and we do not invoke its equilibrium theorem for the periodic boxes.

## 5. Local compactness for the actual Gibbs states

**Theorem 2.** For the Hamiltonian of PC-90657 at zero twist, use centered fundamental cubes, fix $T>0$ and take $N/L^3\to n>0$. At each fixed $\eta>0$ there is a subsequence along which the local Fock density matrices on **all bounded measurable spatial regions** converge in trace norm to consistent normal states. The limit has expected count $n\ell^3$ in every fixed cell of side $\ell$ parallel to the coordinate axes and finite second count moments on bounded sets. The bounds below are uniform for $\eta$ in bounded positive intervals.

**Extensive energy estimate.** Write $K$ for the total kinetic energy and $V$ for the nonnegative pair energy. Let $\Gamma$ be the finite canonical density matrix, $S$ its entropy, $\beta=1/T$ and $F$ its free energy. At fixed $N,L$ the entropy and energy are finite by bounded perturbation of the torus kinetic operator, whose heat trace is finite at every positive inverse temperature. The constant product trial state gives

$$
F\le\frac{N(N-1)}{2L^3}\int_{\mathbb R^3}v(x)\,dx+\eta N\|W\|_\infty .
$$

The potential is integrable and periodization gives this exact pair expectation. The Gibbs variational principle for $K/2$ gives $TS\le\langle K\rangle/2 + T\log Z^0_{N,L}(\beta/2)$, where $Z^0$ is the ideal Bose partition function. For fugacity $1/2$ the grand partition product gives

$$
\begin{aligned}
\log Z^0_{N,L}(\beta/2)
&\le N\log 2-\sum_{p\in\mathbb Z^3}
 \log\left(1-\tfrac12e^{-a|p|^2/L^2}\right)\\
&\le N\log 2+\left(1+L\sqrt{\pi/a}\right)^3,\qquad
a=\frac{\beta(2\pi\hbar)^2}{4m}.
\end{aligned}
$$

Here $-\log(1-u)\le 2u$ for $0\le u\le1/2$, and the Gaussian lattice sum is bounded by integral comparison in each coordinate. Using $F=\langle H\rangle-TS$ gives

$$
\tfrac12\langle K\rangle+\langle V\rangle
\le F+\eta N\|W\|_\infty+T\log Z^0_{N,L}(\beta/2)
\le C L^3 .
\tag{4}
$$

**Cell estimates.** Tile the torus by cells of side $\ell$. The kinetic form is the sum of the gradient integrals over those cells in each particle coordinate, with the factor $\hbar^2/(2m)$. Each local form has the same expectation by the lattice symmetry, hence bounded expectation by (4). It is the Neumann kinetic form on the cell applied to the restricted particle coordinates. This assertion uses restriction of $H^1$ functions, with no derivative of a sharp spatial cutoff.

For the count $N_C$ in a cell $C$,

$$
 V\ge \frac{v_*}{2}\sum_C N_C(N_C-1),\qquad
 v_*=\frac{V_0}{1+(\sqrt{3}\ell/R)^6}>0 .
$$

Indeed two particles in a common cell have representatives separated by at most $\sqrt{3}\ell$, and all terms of the periodization are nonnegative. By (4) and symmetry, each cell has bounded second factorial moment. Its mean is $N\ell^3/L^3$. The tiling may start at any chosen origin on the torus, since the cells are still translates by lattice periods. For a fixed finite union of cells, the squared count is at most the number of cells times the sum of their squared counts.

**Local trace compactness.** For an increasing exhaustion by cubes $B=(-b\ell,b\ell)^3$, $b\in\mathbb N$, use the local reduced state $\Gamma^B$ on $\mathcal F(L^2(B))$ given by Fock factorization and partial trace. Each $B$ is eventually inside the centered boxes. The preceding bounds imply

$$
\operatorname{Tr}\Gamma^B\,d\Gamma(1-\ell^2\Delta_B^{\rm Neu})\le C_B .
\tag{5}
$$

To see the kinetic term directly, split the $N$-body integral according to which coordinates are in $B$. Each component is a wave function of the inside and outside variables. The sum of the squared gradients in the inside variables is the restricted Neumann form and equals its expectation after tracing out the outside. Nonnegative mixed-state sums give the same identity. Partitioning the integrals into cells recovers the local bounds above.

The one-particle operator in (5) has compact resolvent and spectrum at least one. Its second quantization has finite-dimensional spectral subspaces below any finite cutoff $M$, since both the allowed modes and the particle number are then bounded. Let $P$ be this low-energy projection. The tail weight is at most $C_B/M$, and

$$
\|\Gamma^B-P\Gamma^B P\|_1\le
2\sqrt{\operatorname{Tr}((1-P)\Gamma^B)}
$$

by factoring through the square root of the state and applying Hilbert–Schmidt Cauchy–Schwarz. This proves trace-norm precompactness by finite-dimensional approximation. Diagonal extraction over $b$ and contractivity of partial trace give consistent trace-norm limits on every bounded region. Uniform second moments imply uniform integrability of each local count, so its first moment passes to the limit by truncation. The second-moment bound passes by lower semicontinuity. In particular the limiting cell mean is $n\ell^3$, giving spatially averaged density $n$.

Apply Theorem 1 to this locally convergent subsequence. Weak-* cluster points of the further odd and even subsequences exist on the full algebra and are distinct by (1). They agree on **every bounded local observable belonging to that algebra** by trace-norm convergence. Thus neither the local state nor its density determines the required global limit.

**Ordered local subsequences and Fourier amplitudes.** Start with a countable sequence of positive pinning strengths decreasing to zero. A single thermodynamic subsequence works locally at every one of these strengths by diagonal extraction. Estimate (5) and the uniform local second-moment bound pass to the resulting local states by lower semicontinuity. Since the bounds are uniform in these pinning strengths, the same compactness argument yields a further subsequence of strengths converging to zero along which all local density matrices converge in trace norm, still with cell mean $n\ell^3$.

For $G\in(2\pi/\ell)\mathbb Z^3$ and a fixed cell $C=[0,\ell)^3$, the finite-volume normalized Fourier amplitude equals
$$
\frac{1}{N}\left\langle\sum_{a=1}^N e^{-iG\cdot x_a}\right\rangle
=\frac{L^3}{N\ell^3}\left\langle\sum_{a=1}^N\mathbf 1_C(x_a)e^{-iG\cdot x_a}\right\rangle .
$$
Indeed $C$ lies inside the centered cube for all sufficiently large $L$, and each of its lattice translates in the torus contributes equally by periodicity. The absolute value of the local multiplication operator on the right is bounded by $N_C$, so truncation and the second-moment estimate give convergence in both successive local limits. This works for every such $G$ on the same extracted subsequences. For any other $G$ compatible with the torus the finite-volume amplitude is zero, since a period translation multiplies it by a phase different from one. These arguments give no nonzero Bragg coefficient at $G\ne0$.

A formulation using convergence on local observables or selection of weak-* cluster points would avoid the specific contradiction in Theorem 1. Proving equilibrium for an appropriate dynamics, extremality, crystalline order and superfluid response under such a reformulation remains open here.
