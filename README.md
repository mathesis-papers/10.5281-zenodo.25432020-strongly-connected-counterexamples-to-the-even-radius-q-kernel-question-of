# Strongly connected counterexamples to the even-radius q-kernel question of Penev, Stein and Trujillo-Negrete

**Authors:** Haobo Ma, Wenlin Zhang

The question after Theorem 1.6 in Penev, Stein and Trujillo-Negrete, arXiv:2608.00825v1, Section 1, p. 3, has a negative answer for every even q >= 4. For each even q >= 2 and 0 < alpha < 1 we construct strongly connected bipartite digraphs of order n and directed girth greater than alpha times n in which the minimum q-kernel size exceeds both n/(q+1) and Spiro's cycle-length bound by a linear term. Forward arcs between paths and later hubs give an exact count.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25432021](https://doi.org/10.5281/zenodo.25432021)
- Concept DOI: [https://doi.org/10.5281/zenodo.25432020](https://doi.org/10.5281/zenodo.25432020)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [penev-stein-trujillo-negrete-even-q-kernel](https://mathesis-omega-research.apps.chrono-ai.fun/papers/penev-stein-trujillo-negrete-even-q-kernel?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Strongly connected counterexamples to the even-radius q-kernel question of Penev, Stein and Trujillo-Negrete. Mathesis, version 2. https://doi.org/10.5281/zenodo.25432021

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Graph/Domination/PenevEvenQKernelRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Graph/Domination/PenevEvenQKernelRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Graph/Domination/PenevEvenQKernelRefutation.lean) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Graph/Domination/PenevEvenQKernelRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
