# Sharp stabilizer purity for two qutrits

**Research draft v4 · 14 December 2026 · README updated 22 December 2026 · Open for expert review**

[Read the proof](Two-Qutrit-Proof-v4.pdf) · [Read the audit](Two-Qutrit-Audit-Report.pdf) · [Download the verification kit](Two-Qutrit-Audit-Kit.zip?raw=true) · [Read the follow-up note](Two-Qutrit-Follow-Up.pdf)

A qutrit is a quantum system with three basis states. Nine complex numbers describe the pure state of a pair of qutrits. Can any choice of those numbers produce more quantum magic than the best known example? Here the measure of magic is the order-two stabilizer Rényi entropy.

This draft proposes a computer-assisted proof that the example is optimal, together with a complete list of the pure states that match it.

## Proposed results

Here $P$ is the stabilizer purity, $M_\alpha$ is the stabilizer Rényi entropy of order $\alpha$, and states are normalized pure states of two qutrits.

**1. Every maximizer.** The states of maximal $M_2$ form **one symmetry orbit of 233,280 rays**. Two normalized vectors that differ only by an overall phase represent the same ray. (Proof, p. 9)

**2. The sharp bound.** (Proof, pp. 2–8)

$$
\min P=\frac{17}{81},\qquad \max M_2=\ln\left(\frac{81}{17}\right).
$$

**3. Degree 18 is not enough.** The bound is certified by a sum of squares of total degree 20. No certificate of degree 18 exists in the family of norm-power homogenizations defined on page 10, including the plain inequality $81P\ge 17$ multiplied by powers of the norm. (Proof, p. 10)

**4. Every order from two upward.** Given results 1 and 2, the same 233,280 rays are exactly the maximizers for every finite real order $\alpha\ge 2$. (Follow-up note, p. 4)

$$
\max M_\alpha=\frac{1}{1-\alpha}\ln\left(\frac{1+8\cdot 9^{1-\alpha}}{9}\right).
$$

## Related work and dates

| Work | Posted | Two-qutrit content |
| --- | --- | --- |
| [Knipfer, Roman, Matcheva and Matchev](https://arxiv.org/abs/2607.07197) | 8 July 2026 | Reported the extremal value and conjectured a formula for prime dimensions |
| [Xiang](https://github.com/jpbruneton/open_quantum_problems/issues/110) | 9 December 2026 | Proved the partial bound $P\ge 40613/200000$ |
| [Nasser](https://github.com/JadNasser1000/tree-labs-proofs/tree/main/two-qutrit-magic) | 14 December 2026, 13:32 UTC | Proof of $P\ge 17/81$ with an exact integer certificate and a Lean 4 proof that uses `native_decide`. Makes no claim about uniqueness of the maximizers |
| This repository | 14 December 2026, 15:40 UTC | Results 1–3 above. Result 4 followed at 16:13 UTC |
| [Correia](https://zenodo.org/records/25349492) | 17 December 2026 | Exact integer certificate for the bound, the same 233,280-ray classification, all real orders $\alpha\ge 2$, and a quantitative stability estimate |

**The bound.** Nasser's proof was posted about two hours before this one. This draft was developed independently of it, and no priority is claimed for the value or the bound.

**The classification.** To our knowledge, this repository is the earliest public classification of the two-qutrit maximizers. Corrections are welcome.

The PDFs here date from 14 December and cite neither Nasser nor Correia. We have not rerun the verifiers in those two works. The number of rays counts a different object from the peaks in Schmidt coordinates discussed by Knipfer and coauthors.

## Reading guide

| Question | Where to look |
| --- | --- |
| What is the proposed bound, and which state attains it? | Proof, pp. 1–2 |
| How can a finite calculation cover all complex amplitudes? | Proof, pp. 3–8 |
| Why does the proposed list exhaust equality? | Proof, p. 9 |
| Why does degree 18 fail for this family of certificates? | Proof, p. 10 |
| Why do the same states maximize every order $\alpha\ge 2$? | Follow-up note, p. 4 |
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

The audit rerun completed across two sessions. Both implementations share the candidate certificate and mathematical reduction. An expert review of the symmetry argument, rank bounds, rounding estimates and equality classification would be especially valuable. This draft awaits human peer review. No Lean formalization is included here. Nasser's separate proof of the bound has one.

For a proposed correction, please open a GitHub issue with the page or file, the disputed step, and a calculation or reproducible example where possible.

The five-level counts on pages 4–6 of the audit concern a separate problem. This repository makes no claim to solve the [two-ququint problem](https://lefttosolve.com/physics/p/two-ququint-maximal-stabilizer-entropy/).

## License

Everything in this repository, including the papers, notes, data and code, is licensed under [Apache License 2.0](LICENSE). Anyone may use, copy, modify and distribute it for any purpose under the terms of that license, with credit. Suggested attribution: FatManLean (2026), two-qutrit-stabilizer-purity, https://github.com/FatManLean/two-qutrit-stabilizer-purity, Apache 2.0.
