# Finite-tree rectangularity audit for calibrated event contracts

2026-12-11 | Working research note, v0.3.1
Manuscript author order: Tai Tin King; Lam Chun Tung Patrick. Affiliation: K25.
Status: ESTABLISHED_NOT_FORMALIZED (analytic deduction); not a novelty or executable-arbitrage claim.

## Model

Let a finite rooted information tree have terminal leaves Omega, with singleton terminal states; nonterminal nodes v partition into children c. Let m_v(q) be the sum of terminal masses below v. Assume all discounted settlement payoffs use a common numeraire and a common candidate law. Let Q = {q >= 0, sum q = 1, Aq <= b} be a nonempty polytope of admissible laws. Equalities are represented by opposite inequalities. Node conditional quote bands l <= E_q[h|v] <= u are encoded by rows (l 1_v - h 1_v)·q <= 0 and (h 1_v - u 1_v)·q <= 0, imposed only for laws with m_v(q)>0; null nodes carry no conditional quote restriction. Any constraints on actual observed-node positivity must be separately specified. Discounted trading-gain constraints, if justified, are also linear rows. No martingale constraint is imposed on nontradable event outcomes.

## Proposition R-01: finite conditional projection and rectangular hull

Call v reachable if some q in Q has m_v(q)>0. Let K_v = { (m_c(q)/m_v(q))_c : q in Q, m_v(q)>0 } at each reachable nonterminal v. Let V be the finite vertex set of Q. Then

K_v = conv { (m_c(r)/m_v(r))_c : r in V, m_v(r)>0 }.

Proof: if q = sum_i alpha_i r_i, its kernel is the convex combination of positive-reach vertex kernels with weights beta_i = alpha_i m_v(r_i)/m_v(q). Conversely any beta mixture is realized by vertex weights alpha_i proportional to beta_i/m_v(r_i) over positive-reach vertices. Thus K_v is a compact polytope. This argument also handles boundary laws with zero node reach by omitting their zero contribution.

Define R as all terminal laws obtained by independently choosing one kernel in each K_v and multiplying along paths. Then Q is contained in R. R is compact as a continuous image of a finite product of compact sets. It is convex: mixing two laws induces at each positively reached node a mixture of their kernels weighted by their node masses; since K_v is convex, the resulting kernel is in K_v. At a node null under both laws choose any permitted kernel. Unreachable nodes can be pruned: every admissible kernel at a reachable parent assigns zero to an unreachable child. Every K_v is preserved under rectangularization, since its kernel can be selected independently of the path to v. R is the smallest set containing Q that is closed under independently recombining its reachable one-step kernels, in this explicit sense.

For any real terminal payoff h, define D(leaf)=h(leaf), and recursively D(v)=max_{k in K_v} sum_c k_c D(c). Then D(root) = max_{r in R} r·h. Induction proves the upper bound for any selection; choose a maximizing kernel at each reachable node independently to attain it. Minima follow by negation. These are full-history kernels, not merely kernels indexed by current state labels.

## Proposition R-02: calibrated quote-row audit

For each row a_j·q <= b_j defining Q, compute d_j = D_j(root) using payoff a_j. The following are equivalent:

(i) Every original calibration row passes: d_j <= b_j for all j.
(ii) R=Q.
(iii) For every real terminal payoff h, root recursive upper valuation D_h(root) equals the original globally calibrated upper valuation max_{q in Q} q·h.

Proof: (i) implies every law in R satisfies all rows, normalization and nonnegativity; R subset Q, while Q subset R, hence equality. Equality gives (iii) by R-01. For (iii) implies (i), take h=a_j; its original upper value is at most b_j. Equivalently, a failed row is itself a separating payoff, with a maximizing pasted law r in R violating that row. This is a finite H-representation audit for the stated tree and law class. Equality for one payoff does not imply rectangularity. A positive violation of a calibration row is not by itself a trading-profit certificate.

For rational data an exact witness can be assembled from positive-reach rational vertex kernels. A node kernel maximization can be represented as an LP: maximize sum_c z_c m_c(x) subject to x>=0, s>=1, Ax<=bs, sum_i x_i=s, and m_v(x)=1. The substitution x=q/m_v(q), s=1/m_v(q) is reversible via q=x/s. The objective is bounded because the child masses at v sum to one; an optimum is attained in the finite LP. Audit reachability separately via max_Q m_v. Do not claim exact rational certification from floating-point solver output alone.

## R-03: fixed-marginal two-event counterexample, including epsilon support

Let A resolve at the first date and B at the second. In order 00,01,10,11 the fixed-marginal family is q_x=(x,1/2-x,1/2-x,x), x in [0,1/2]. The root kernel is (1/2,1/2). Both A-branches have B=1 conditional range [0,1]. Independent local maximization yields rectangular-hull P_R(B) in [0,1], while every original q_x prices B exactly 1/2. The upper and lower gaps are both 1/2. This proves that a robust upper envelope is not a single coherent probability model and that fixed marginals alone do not imply rectangularity.

For the epsilon-full-support subfamily q_i>=epsilon, 0<epsilon<=1/4, x lies in [epsilon,1/2-epsilon]. Both A-branches have B=1 conditional range [2epsilon,1-2epsilon]. Independent local maximization yields P_R(B) in [2epsilon,1-2epsilon], while Q still prices B at 1/2. At epsilon=1/20, the rectangular hull interval is [1/10,9/10], giving a gap 2/5 in either direction. The pasted upper law (epsilon,1/2-epsilon,epsilon,1/2-epsilon) satisfies the atomwise epsilon floor and A marginal but violates the original B equality unless epsilon=1/4. For the strictly positive open class, these endpoint values are suprema/infima, not attained maxima/minima.

## Computation and evidence

The exact-rational test file tests the fixed-marginal example, null-node pruning, recursive dynamic programming on all 3^8 ternary payoffs in a three-level binary tree, a locally quoted rectangular example, and the node-mass reweighting identity. GitHub unit-test, Lean, and manuscript workflows all passed on commit 94e611b3ae45af60386fed45418b95654be83a5d. The Lean workflow only confirms the existing project build; no new theorem about R-01/R-02 is included in the Lean audit. The unit tests are computational evidence, not a proof of the general propositions.

## Literature positioning

Rectangularity and recursive valuation themselves are established: Epstein and Schneider, Recursive multiple-priors (2003), https://doi.org/10.1016/S0022-0531(03)00097-8; Iyengar, Robust Dynamic Programming (2005), https://doi.org/10.1287/moor.1040.0129; Shapiro, Rectangular Sets of Probability Measures (2016), https://doi.org/10.1287/opre.2015.1466. The proposed application is a finite calibration-row audit and certificate for event-contract markets, not a claim of novel general rectangularity theory. Compare static logical consistency in Shi and Zhai, https://arxiv.org/abs/2610.23517, and dependence identification / AMM design in Rana et al., https://arxiv.org/abs/2603.22596. This initial comparison is based on bibliographic and abstract-level inspection, not a completed full-paper novelty review.

## Next verification gate

Implement a generic finite-tree conditional-kernel LP and rational witness checker for every row; validate against independently enumerated small polytopes, including rational multiway trees. First formalize the two-event R-03 certificate and finite conditional-projection reweighting identity in Lean; then prove kernel-mixture preservation, recursive valuation, and the finite row-audit equivalence with explicit assumptions. Use the pinned toolchain and add audited theorem declarations only after successful builds. Integrate into the LaTeX manuscript only after scientific review. Keep claim registry and theorem inventory synchronized; do not merge or submit.

AI-use log: this note, proof exploration, test drafting and GitHub implementation were assisted by OpenAI ChatGPT (GPT-6.2). Prior project work reports Codex assistance with software, tests and Lean. This run did not execute Codex Cloud or add Lean declarations. The final manuscript must disclose substantive AI assistance, exclude AI from authorship, and assign responsibility to the human authors; independent human review is outstanding.
