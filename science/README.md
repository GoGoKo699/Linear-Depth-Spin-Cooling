# Exponential cooling on a line with no initialized workspace

An initialized register would make it easy to store the Hamming weight of a thermal
sample. Here every spin is warm. Can the coldest achievable output be approached at the
speed at which the information can reach it?

## Statement

Take $`n`$ qubits on a line in the independent state $`\mathrm{diag}(1-p,p)`$, with
$`0\lt p\lt 1/2`$ fixed. Use arbitrary exact nearest-neighbor two-qubit and one-qubit
unitaries. There are no measurements, discarded auxiliary systems, clean bits or resets
during the circuit. There is no energy or gate-synthesis accuracy constraint. Read the
excited population of the first spin. If $`e_n(C)`$ is the minimum at depth at most
$`Cn`$, then

```math
\sup_{0\lt C\lt \infty}\liminf_{n\to\infty} -\frac{\ln e_n(C)}n
=D(1/2\Vert p).
```

Here the relative entropy is

```math
D(q\Vert p)= q\ln\frac qp+(1-q)\ln\frac{1-q}{1-p}.
```

The supremum allows the prefactor in depth to increase with the desired exponent. We give
temperature-independent circuit families indexed by one width parameter. Depth $`o(n)`$
cannot achieve a positive exponent. For fixed parameter the number of elementary gates is
$`O(n\log n)`$.

## A worked example

Suppose the target bit starts at one, and just two of eleven data bits are one. XOR with
the target changes their weight to nine. In a counter of size 32, an unknown initial
offset of 29 now gives six modulo 32. The bin from 27 through 29 admits this wrapped
value because the weight exceeds the threshold of six. Only this bin has a true first
test. Its two controls flip the target to zero and undo the counter additions. A counter
that compared the wrapped value directly would make mistakes, for instance at offset 24.
A modulus larger than the data length plus the bin width suffices here. The construction
for general sizes uses a more generous margin.

## Proof route

- [The unrestricted benchmark and the depth lower bound](limit.md)
- [How to compare a weight using an uninitialized register](comparator.md)

See [how to reproduce the example checks](../verification/README.md), the
[learning map](../learning/README.md) and [related work](../references/README.md).

[Project overview](../README.md)
