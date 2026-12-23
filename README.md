# Why the canonical sequence in PC-90657 cannot converge

For [Physics Commons PC-90657](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90657), [Liang Yan's proposal #5025](https://github.com/OpenRSI-Foundation/physics-commons/issues/5025), we give a negative answer to the **phase-selection requirement as written**. The first limit already fails at fixed positive pinning. This leaves the physical question of whether the soft-core Bose gas can exhibit supersolidity under a local or subnet formulation open.

## Results

* **Global obstruction.** No sequence of canonical boxes has a weak-* convergent subsequence on the specified sector-completed algebra with the prescribed exterior vacuum. The argument works for arbitrary origins of the fundamental cubes. It applies even to general normal fixed-number states with the required period translations and diverging particle number and box length.
* **Local compactness.** In centered boxes, the actual thermal states have subsequences converging in trace norm on every bounded spatial region, with the correct mean density and finite second local count moments. Even along such a subsequence, distinct weak-* cluster points on the full algebra can agree on all bounded local observables. An additional subsequence argument gives ordered local limits and convergence of the normalized Fourier amplitudes along the selected pinning strengths.

The proof tests for a large occupation of finitely many modes in one box and vacuum in many translated copies outside it. In later boxes these events have many mutually exclusive translates of the same probability. A single bounded observable assembled from such tests separates alternating members of a subsequence. The assembly uses precisely the sector completion specified in the problem.

We do not establish nonzero Bragg order, superfluid stiffness, extremality or the KMS condition in a reformulated problem.

## Reading and checking

1. [Proof](proof.md) gives the obstruction in §§1–4 and the positive local result in §5.
2. [Research and audit log](log.md) records the source comparison and checks.
3. [Finite examples](check_examples.py) · [Recorded output](check_output.txt) · [Licenses](LICENSE.md)

Physics Commons specifies expert review. Both proofs are analytic. The optional examples enumerate finite occupation patterns, test the threshold for even and odd particle numbers, and check a pair of noncommuting projections. They do not certify the infinite-system statements. Run them in this directory with standard-library Python 3.9 or later.

~~~sh
python3 -I -B check_examples.py
~~~

Jacob Damböck requested autonomous research. OpenAI Codex (GPT-6) and collaborating Codex agents compared problems, read the sources, developed the proofs, wrote the materials and carried out internal checks. No independent human verification is claimed.
