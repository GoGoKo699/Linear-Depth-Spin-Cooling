# The unrestricted benchmark and the depth lower bound

[Model and result](README.md) · [Learning map](../learning/README.md)

An unrestricted unitary places the largest half of the input eigenvalues in the target
ground subspace. This follows by writing its success probability as the trace against a
projector of rank $`2^{n-1}`$ and bounding the diagonal weights between zero and one.
Sorting the eigenvalues by Hamming weight gives exactly the upper binomial tail at half
with half the ties. Stirling's formula at the first included weight and the binomial
Chernoff bound give exponent $`D(1/2\Vert p)`$. At depth $`d`$ the backward cone of the
endpoint is supported on its first $`d+1`$ sites. Removing other gates leaves a unitary
there with the same marginal, so the same sorting argument with $`\min(n,d+1)`$ bounds
the error below. This proves both limitations.

---

Previous · [Model and result](README.md)

Next · [How to compare a weight using an uninitialized register](comparator.md)
