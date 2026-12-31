# How to compare a weight using an uninitialized register

[Model and result](README.md) · [Learning map](../learning/README.md)

Use one target bit $`t`$, a borrowed register $`d`$ of $`m=\lceil\log_2(4n)\rceil`$ bits,
and the largest odd $`k\le n-1-m`$ other bits $`x_i`$. Ignore any spare bit. For large
$`n`$ write $`M=2^m`$ and $`h=(k+1)/2`$. First form $`y_i=x_i\oplus t`$ by moving the
control along the line and back. The goal is to flip $`t`$ if $`u=\sum_i y_i`$ is high.
This makes the output equal to the majority of the original $`x_i`$ away from the
comparison boundary.

Choose $`0\lt \eta\lt 1/2`$ and $`w=\max(1,\lfloor\eta k\rfloor)`$. Partition the offsets
into consecutive integer bins $`[a,b)`$ of width at most $`w`$. For each bin implement
two operations on the target.

* Apply $`Z`$ if $`a\le d\lt b`$.
* Apply $`R=\exp(-i\pi X/4)`$ if $`(d+u-a-h)\bmod M\le b-1+k-a-h`$.

Denote these operations by $`A,G`$. Use the group commutator $`AGA^\dagger G^\dagger`$.
Both predicates are independent of the present value of the target. On their intersection
the commutator equals $`iX`$, since $`ZRZ=R^{-1}`$. Everywhere else it is the identity.
Exactly one bin has a true first predicate. In that bin the second predicate is true for
$`u\ge h`$ and false for $`u\le h-w`$, because a negative residue wraps above the test
interval. Consequently a target excitation can survive only if the original weight of the
$`k`$ bits exceeds $`h-w`$ or equals that boundary. This argument works for every initial
offset. The basis phases have no effect on thermal populations.

In detail, let $`s`$ be the original weight. For $`t=0`$ and $`s\le h-w`$ there is no
flip. For $`t=1`$ the same inequality gives $`u=k-s\ge h`$, so the target flips down.
Thus the error is at most $`\Pr(\mathrm{Bin}(k,p)\ge h-w)`$, using a conservative
boundary. Since $`k/n\to1`$, the binomial tail has exponent at least
$`D(1/2-\eta\Vert p)`$ whenever $`p\lt 1/2-\eta`$. Now take the supremum over fixed
families as $`\eta`$ tends to zero. No fixed proportionality factor is asserted to attain
the exact endpoint of the exponent interval.

## Cost of implementing the two predicates

Compute the second predicate by adding $`u`$ to the borrowed register, testing a circular
interval, and undoing the addition. The register always returns to its input. In the
positive Fourier convention the addition is
$`F^\dagger\mathrm{diag}(e^{2\pi i ju/M})F`$. The middle diagonal factor splits
into controlled phases between every data bit and every binary Fourier digit. Two
contiguous blocks of lengths $`k,m`$ exchange order by parallel adjacent swaps in
$`k+m-1`$ layers, with each pair crossing exactly once. Insert its controlled phase at
that crossing. Reverse the swaps. Each addition and its inverse thus have linear depth,
using $`O(km)`$ gates plus the small Fourier transform. The $`m`$-qubit Fourier
transform, including routing, costs polynomial in $`m`$.

Each circular interval splits into two ordinary intervals at most. Binary trie
decomposition of an interval uses at most $`2m+2`$ disjoint prefixes. Each prefix costs
polynomial in $`m`$ gates using exact ancilla-free multiply controlled one-qubit gates
and local routing on the end register. For example use
[Barenco et al.](https://arxiv.org/abs/quant-ph/9503016). With $`O(1/\eta)`$ bins the
claimed cost follows. The ability to resolve small phases exactly matters. Fault
tolerance and work consumption are outside the result.

---

Previous · [The unrestricted benchmark and the depth lower bound](limit.md)

Next · [Earlier work and sources](../references/README.md)
