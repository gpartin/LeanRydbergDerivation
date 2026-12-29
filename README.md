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

## Research preprint

- [Published preprint v1.0](https://doi.org/10.5281/zenodo.25766725) and [concept DOI](https://doi.org/10.5281/zenodo.25766724).
- [Manuscript archive](paper/README.md).
- [LeanPool submission #1762](https://github.com/LeanPool/lean-pool/pull/1762) and [exact submitted source](https://github.com/gpartin/lean-pool/tree/32656da3314722e1e2a89b58b7b44b33e08bad27). The submission was open and unmerged at preprint publication; it does not represent peer review or experimental confirmation.
