# LeanRydbergDerivation

A Lean investigation of whether one live C19 V3.7 gravity source supports
two stationary matter binding frequencies with the inverse-distance
energy ratio.

The native probe has two coupled transverse fields. The occupied
background drives transverse χ through the area force at the same
stencil order as the Ψ kinetic term. The scalar radial control has
two square-integrable modes and yields the reference ratio of one
quarter. The full native bound-state and spectral-convergence
theorems for a single nonuniform occupied source remain open.

- [Derivation stages and proof boundaries](DERIVATION.md)
- [Exact two-field tangent](LeanRydbergDerivation/NativeProbe.lean)
- [Source and occupied frequency readout](LeanRydbergDerivation/SourceReadout.lean)
- [Scalar radial reference](LeanRydbergDerivation/RadialReference.lean)

Use `python verify.py` to build and audit the pinned project. In
C19Workspace use its exact-pin cache preflight and pass
`--packages=.lake/package-overrides.json` to the verifier.
`python experiments/refinement.py` runs the numerical controls with
NumPy and SciPy.

> [Support independent mathematical research](https://emergentphysicslab.com/sponsor)
