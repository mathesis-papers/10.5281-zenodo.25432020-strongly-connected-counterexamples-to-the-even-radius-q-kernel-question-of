Strongly connected counterexamples to the even-radius q-kernel question
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0
https://creativecommons.org/licenses/by/4.0/

Build from this directory with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is inline.

Finite checks with Python 3.9 or later, standard library only
    python3 verify.py > verification.json
Expected SHA-256 of the UTF-8 output with LF line endings
4b09f302b8e2583ee3d1c449b6a4652f580217218844ae3605ea02fdd17e3149

Breadth-first distances check all three predecessor sets, parity,
connectivity, girth and the attaining set in Theorem 1 for q in {2,4,6},
r in {2,3,4}, m in {1,2,3}, s in {0,1,r}, plus (4,11,2,11).
For the 16 cases of order at most 35 the search also excludes smaller
kernels. For Proposition 4 the tests use even q from 2 through 12 and
m from 1 through 5. They check the out-branching, parity, predecessor
sets, disjoint demands and attaining sets. The 29-vertex case uses the
31 arcs in the linked Lean source and excludes kernels of size at most six.

The exact search selects an uncovered target and branches over all
compatible centers reaching it. Every extension must use one of them.
It forbids neighbors in either direction and prunes when the maximum
additional coverage per center times the remaining budget is too small.
The node limit raises an error on exhaustion. The general results have
written proofs. The Lean source linked in Section 4 establishes the
negative answer using the radius-four lower bound.
