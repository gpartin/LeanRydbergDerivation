# Inverse-distance bound modes

## Accepted live-binding result (December 31, 2026)

The [LeanPool-accepted live binding proof](LEANPOOL_ACCEPTANCE.md) now establishes
`Rydberg.Quiet.quiet_point_source_live_binding` on constructed exact quiet
point-source histories, preserving both transverse components. The two radial
preparations have controlled individual binding-scaled live phase limits along
one common weak-source refinement and a shared observation schedule for any
positive slow-time duration. Their ratio tends to one quarter. This closes the
prepared-probe asymptotic gate, not a stationary fixed-strength eigenmode or
nonlinear particle self-binding theorem. See `RadialLivePreparation.lean`,
`LiveFrequencyControl.lean` and the immutable [paper](https://doi.org/10.5281/zenodo.25766725).

The sections below record the earlier baseline controls and open gates at that
stage. The current owner package retains their original APIs and the same action;
its Lean 4.37.0 dependency pins are recorded in `lakefile.toml` and `lake-manifest.json`.

The pass is two nonzero bound modes of one probe equation on the
same source-generated χ history, with both binding frequencies read
relative to the same far-field carrier. The native action and
centered update are exact V3.7. The first target is a controlled
long-wave and weak-source limit. The ratio 1/4 is reserved for the
final comparison. An imposed potential, frozen responsive component,
fitted frequency, or two individually self-bound profiles cannot
pass that gate.

## Discovery and reuse

- C19Core `c4cc12f3c6b4e99cc7c6a2ce7bc9d0134d7729b7`,
  `LeanEinstein.Stage1.InfiniteDynamics.next_step` and
  `unique_step` give the exact incident variational update.
- Gravity `30d1f8021e5a92440edffeafe0f12152df7ef09a`,
  `point_histories` and `continuum_point` give exact live occupied
  histories and a point limit of the clock first variation.
  The point limit is taken away from the source and after the first
  variation. It is not uniform control of a probe Hamiltonian.
- Schrödinger `27c3d0b032cb0b7c6a372ef8279217545df042cf`,
  `plane_wave_schrodinger_equation` gives the rest-carrier mode
  handoff on its specified input. Its scalar readout cannot be
  assumed on the different occupied gravity reference.
- The Schrödinger–Poisson standing proof at `55746c4779de7e26813bcc35b78ac26a3eb10d84`
  tracks one profile that generates its own potential. Two solutions of
  that nonlinear equation generally specify two different backgrounds.
- The default discovery registry reports unrelated unregistered
  checkouts. The owner sources and cached public snapshot were checked.
  The Core revision above matches the shared compiled provider lane and
  retains the same V3.7 action.

The planned handoffs are the exact two-field probe tangent, the weak
fixed-source spatial limit on that same background, and convergent
binding frequencies. At the substrate level both complex fields
remain live. The clock readout is the gravity reference at infinity
and the frequency observable is its comparison with a bound probe
carrier. The continuum comparison is the spectrum of an attractive
inverse-distance Schrödinger operator.

Canonical lock SHA-256
`AA0C54A4ADB7A4CC34732A7F4ED6F0C84DC24C1792CDFC629B66CB1DA963BC76`.
Specification SHA-256
`57B5EFB0C7A2121D3C7C0F8BDF1DB5F8D5D82B0E47B166C90DDED42C4A61CB33`.

## Results and root-cause analysis

The source preparation rotates Ψ and χ in their common axial
direction, with positive Ψ population throughout the exterior. Its
onsite matter carrier reads the sum of the two densities.
`onsite_rate_variation` includes the associated population change
alongside the changing χ. Away from the source, the linearized
onsite rate has an attractive inverse-distance limit. This result
concerns the onsite coefficient in squared-frequency units.

`transverse_native_step` differentiates both rows of the same
centered update. If the transverse probe is `u` and its χ response
is `v`, the area term contains `χ*u - Ψ*v`. The second row
contains the reciprocal load from that same area. Freezing the
transverse χ response requires the area disturbance to be harmonic
on every occupied site. An ordinary scalar bound-state trial
has no such restriction in its equation.

The repair test retains both transverse components and uses
separate co-rotating carriers on the exact homogeneous exterior
reference. After dividing by the C19 stencil symbol, the off-diagonal
feedback has a nonzero coefficient. Lean proves that a detuning
of the same order cannot make the χ response vanish. The exact
centered-symbol numerical check gives a χ-to-Ψ amplitude ratio
of 0.35782 at wavelength 32 and 0.35779 at wavelength 256 on the
matter-dominated branch. These are propagating modes of the uniform
exterior control. The nonuniform sourced history still varies the
Ψ carrier rate across sites, which must be handled in a coupled
slow-envelope or spectral proof.

The spatially constant change of internal basis is a further test.
It combines `homogeneous_area_block` with the actual exterior onsite
coefficients. The exterior regulator onsite rate stays fixed by the
source balance, while the matter onsite rate changes. The resulting
matter-only attraction does not commute with the reciprocal kinetic
mixing, so a single constant polarization basis cannot diagonalize
both of these leading terms.

For comparison the scalar radial reference admits two square-integrable
s-waves in one attractive potential. Its constant and linear radial
polynomial factors independently select the two decay rates. The
binding-energy ratio is evaluated after this selection. A fixed
radial domain of 100 in units of kinetic coefficient divided by
inverse-distance strength gives these numerical control results.

| Radial pitch | Second binding energy / first binding energy |
| ---: | ---: |
| 0.25 | 0.250728164 |
| 0.125 | 0.250182838 |
| 0.0625 | 0.250045760 |
| 0.03125 | 0.250011443 |

The scalar comparison establishes the reference outcome. The native
spectral gate stays open until both bound frequencies are obtained
from the spatially varying two-field problem and compared to a single
far-field threshold. A separate source-core estimate is needed before
using the pointwise inverse-distance limit in that spectral problem.
