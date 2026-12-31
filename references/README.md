# Related work and sources

[Dynamic Cooling on Contemporary Quantum Computers](https://arxiv.org/abs/2401.09134)
derives the optimal single-qubit temperature and studies a recursive alternative to
costly exact sorting. [Reda et al.](https://arxiv.org/abs/2607.23641) study globally
optimal passive arrangements for several targets. Those results supply the benchmark.
Repeated fixed odd-block majority with block length $`b>1`$ maps small error $`x`$ to
order $`x^{(b+1)/2}`$, so at $`n=b^r`$ its negative log error is sublinear in $`n`$.
[Kaye](https://arxiv.org/abs/quant-ph/0703194) analyzes the three-bit case.
[Zi, Yuan and Nie](https://arxiv.org/abs/2610.25315) supply exact symmetric-function
circuits with logarithmically many initialized work bits. Here a single uninitialized
counter and noncommuting controls suffice for the full supremal exponent on a line. This
construction trades precision at the majority boundary for linear propagation time.

The
[hierarchical rank sorter](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction/blob/be0985acd6bc35ee835a9261fe7513ce00b44fd3/science/hierarchical-sorter.md)
controls uniform-input mean-square error for extracting work. Its guarantee alone would
allow changing the decision on two complementary tails around weights $`\approx pk`$ and
$`\approx(1-p)k`$. Such a change can be negligible under the uniform law and severe under
the thermal law. For cooling it is important that the comparator above works on every
promised input.

## Background reading

Ronald de Wolf,
[Quantum Computing: Lecture Notes](https://arxiv.org/pdf/1907.09415v6#page=43) (2026),
Sections 1.2–1.4 and 4.4–4.5.

The [learning map](../learning/README.md) connects the notation and assumptions to the
[model](../science/README.md).

## Research articles and preprints

- A. Barenco, C. H. Bennett, R. Cleve, D. P. DiVincenzo, N. Margolus, P. Shor, T.
  Sleator, J. Smolin, H. Weinfurter,
  [Elementary gates for quantum computation](https://arxiv.org/abs/quant-ph/9503016)
  (1995).
- Lindsay Bassman Oftelie, Antonella De Pasquale, Michele Campisi,
  [Dynamic Cooling on Contemporary Quantum Computers](https://arxiv.org/abs/2401.09134)
  (2024).
- Mattia Reda, Massimiliano Sacchi, Chiara Macchiavello, Giacomo Guarnieri,
  [Optimal Dynamic Cooling of Multiple Qubits](https://arxiv.org/abs/2607.23641) (2026).
- Phillip Kaye,
  [Cooling algorithms based on the 3-bit majority](https://arxiv.org/abs/quant-ph/0703194)
  (2007).
- Wei Zi, Pei Yuan, Junhong Nie,
  [Exact quantum Hamming-weight computation at optimal depth and minimum width](https://arxiv.org/abs/2610.25315)
  (2026).

[Download BibTeX entries](bibliography.bib) · [Project overview](../README.md)
