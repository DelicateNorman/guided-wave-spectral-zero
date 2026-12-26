# Scope and independent checks

## Status

This is a new question about a specified guide and bulk Hamiltonian, motivated by the projected planar kink system of Chen and Yang. The planar kink in that work has positive resonant coupling. Their formal reduced equation at zero damping motivates checking the phase. Our mass choices, form factor, absence of other nonlinear terms and freely adjustable direct cubic term are part of our model. Lindblad and Soffer supply the scalar comparison for the outgoing phase. Neither source was used as a theorem proving scattering in this model.

A keyword and source screen of the Physics Commons issue snapshots and both public problem catalogs did not identify this question. PC-838 concerns an alternating mode in a three-component one-dimensional kink model. PC-90524 asks about a scalar one-dimensional kink including the translation mode. The status check is limited to the material located.

## Analytical checks

1. Recomputed the two contractions in physical space using derivatives of the Gaussian, independently of the moment calculation in Fourier space. The completed square has a positive quartic coefficient throughout the claimed interval.
2. Resolved both harmonics as polynomials in the cosine. Setting the guide amplitude to zero removes the obstruction. For nonzero amplitude a fixed multiplicative time step detects the logarithmic phase even when its coefficient is small. The free-wave profile is a real-linear isometry and requires the factor cosh z in the norm.
3. In the projection estimate the fourth-order zero concerns the product of the two transforms. The twice integrated amplitude has finite integral through zero. A general free bulk wave in the energy class need not obey the smooth final-wave decay estimate used in the outgoing construction.
4. Rechecked both sign cases of the spacetime Jacobian. At opposite signs and zero total momentum the phase degenerates on a null set of input pairs. In lifting the source to the plane, changing transverse momentum to frequency costs half a derivative in the guide variable. This cost is included before applying the energy bound.
5. The boundary term after removing the diagonal is uniformly bounded by convolution and tends to zero by density. The full-line formula uses both roots in the amplitude before squaring. The two signs of the outgoing transverse momentum account for extending the ordered domain to all pairs.

## Replication and limits

- Uniform rapidity density on [-1,1] has guide energy 2 under the specified normalization. The enclosed ratio lies between 29.202 and 29.212. Direct outgoing quadrature using the momentum roots converged to 29.20656875. An independent Gaussian test with F(ξ) = exp(−ξ²/2) gave full-line impulse norm squared about 991.15584 in both coordinate systems. Only the uniform benchmark and the upper envelope use certified numerics.
- Ten altered records cover unsupported meshes, non-integer entries, inconsistent intervals and incorrect inequalities.
- A concentration of rapidities can make the normalized impulse arbitrarily small. There is no positive uniform lower bound. The full-line impulse is a difference of free asymptotic amplitudes. It gives the outgoing amplitude for zero incoming bulk state in the forced problem. It does not imply a positive final energy for arbitrary incoming radiation.
- No claim of asymptotic completeness, monotonic guide energy or stability of a particular outgoing packet under arbitrary energy perturbations is made.
