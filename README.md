# Sharp stabilizer purity for two qutrits

**Research draft v4 · 14 December 2026 · Open for expert review**

[Read the proof](Two-Qutrit-Proof-v4.pdf) · [Read the audit](Two-Qutrit-Audit-Report.pdf) · [Download the verification kit](Two-Qutrit-Audit-Kit.zip?raw=true) · [Read the follow-up note](Two-Qutrit-Follow-Up.pdf)

A qutrit is a quantum system with three basis states. Nine complex numbers describe the pure state of a pair of qutrits. Can any choice of those numbers produce more quantum magic than the best known example? Here the measure of magic is the order-two stabilizer Rényi entropy.

This draft proposes a computer-assisted proof that the example is optimal. It also describes every pure state that attains the same value.

## Proposed result

The draft gives the following extrema of stabilizer purity $P$ and stabilizer Rényi entropy $M_2$ over normalized pure states of two qutrits.

$$
\min P=\frac{17}{81},\qquad \max M_2=\ln\left(\frac{81}{17}\right).
$$

The proposed equality classification gives **233,280 rays in one symmetry orbit**. Two normalized vectors that differ only by an overall phase represent the same ray.

[Knipfer, Roman, Matcheva and Matchev](https://arxiv.org/abs/2607.07197) previously reported the extremal value. The focus here is a global certificate and an equality classification in state space. The number of rays counts a different object from the peaks in Schmidt coordinates discussed in that paper. No priority claim is made.

## Reading guide

| Question | Where to look |
| --- | --- |
| What is the proposed bound, and which state attains it? | Proof, pp. 1–2 |
| How can a finite calculation cover all complex amplitudes? | Proof, pp. 3–8 |
| Why does the proposed list exhaust equality? | Proof, p. 9 |
| Why does degree 18 fail for this family of certificates? | Proof, p. 10 |
| What was reproduced, and what needed correction? | Audit, pp. 1–3 |

The proof uses symmetry to reduce the normalized calculation to 378 independent directions. Five positive semidefinite matrices give a degree-20 sum-of-squares certificate. The separate degree-18 obstruction applies to the specific family of norm-power homogenizations defined on page 10.

## Reproduce the computation

Download the repository with **Code → Download ZIP** and extract it. In the directory containing [verify.sh](verify.sh), run the following on 64-bit Linux with Python 3, NumPy, SciPy, GNU C++17 with OpenMP and standard GNU utilities. The extracted directory must be writable.

```sh
sh verify.sh
```

The script checks [SHA256SUMS](SHA256SUMS), verifies both embedded manifests, compares both PDFs with the archived copies and runs the original v4 verifier in a temporary directory. It needs no network access or optimization solver once its dependencies are installed. A successful full run exits with status zero and includes both lines below.

```text
PASS degree 20, global bound and equality checks
PASS degree 18 separation, all weights covered
```

- `sh verify.sh --main-only` skips the separate degree-18 calculation.
- `sh verify.sh --records` checks the files and recorded results without repeating the proof computation.
- To inspect the source, extract `Two-Qutrit-Audit-Kit.zip`. Inside the kit, extract `archive/Two-Qutrit-Certificate-v4.zip` for the original `verify.py`, arithmetic notes, editable manuscript, C++ code, data and reference log.
- To repeat the separate audit, follow the kit's README. It distinguishes the original sources from the amended checks and includes the changes, controls and logs.

## Follow-up note

[A repeated error test with two qutrits](Two-Qutrit-Follow-Up.pdf) (4 pages, draft 1) applies the example state to a test in which the same shift or phase error strikes two identically prepared copies. A private random choice among ten explicit states misses every one of the 80 errors with probability exactly 1/90. That rate follows from a direct calculation. Its optimality, and the need for at least ten states, depend on the v4 bound and equality classification proposed above.

```sh
python3 check_two_qutrit_test.py
```

[check_two_qutrit_test.py](check_two_qutrit_test.py) needs Python 3.9 or later and only the standard library. It checks all 800 squared overlaps in exact arithmetic. It does not test the global bound.

## Review status and provenance

ChatGPT generated the draft and certificate code in a user-directed investigation. Claude supplied a separate AI audit. ChatGPT then reran the verifier and the audit stages. The original verifier reproduced its reference log exactly. Two numerical diagnostics in the audit returned undefined values at a zero amplitude. Both passed after a correction. The audit report also documents fixes to signed arithmetic and rounding. The original v4 certificate is preserved unchanged.

The audit rerun completed across two sessions. Both implementations share the candidate certificate and mathematical reduction. An expert review of the symmetry argument, rank bounds, rounding estimates and equality classification would be especially valuable. This draft awaits human peer review. No Lean formalization is included.

For a proposed correction, please open a GitHub issue with the page or file, the disputed step, and a calculation or reproducible example where possible.

The five-level counts on pages 4–6 of the audit concern a separate problem. This repository makes no claim to solve the [two-ququint problem](https://lefttosolve.com/physics/p/two-ququint-maximal-stabilizer-entropy/).

## License

Code, including the programs inside the verification kit: [MIT](LICENSE-MIT). Certificate data and logs: CC BY 4.0. See [LICENSE](LICENSE) for scope. The manuscripts are not covered by these licenses.
