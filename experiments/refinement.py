"""Two controls for the weak-source stationary binding gate."""

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq


def c19_difference(field):
    result = np.zeros_like(field)
    for axis in range(3):
        for sign in (-1, 1):
            result += 2*(field-np.roll(field, sign, axis=axis))
        for other in range(axis+1, 3):
            for a in (-1, 1):
                for b in (-1, 1):
                    result += field-np.roll(field, (a, b), axis=(axis, other))
    return result


def check_transverse_tangent():
    """Compare the tangent with both unexpanded force rows on a periodic lattice."""
    rng = np.random.default_rng(37)

    def field():
        return rng.normal(size=(4, 4, 4))+1j*rng.normal(size=(4, 4, 4))

    p, c, u, v = (field() for _ in range(4))
    g = c19_difference(c*u-p*v)
    well = lambda density: 3*(density-19**2)**5/19**8
    expected_p = (abs(p)**2+abs(c)**2)*u+2*c.conjugate()*g/361
    expected_c = (abs(p)**2+well(abs(c)**2))*v+2*c19_difference(v)-2*p.conjugate()*g/361

    def gradients(t):
        psi = np.stack((t*u, np.zeros_like(p), p), axis=-1)
        chi = np.stack((t*v, np.zeros_like(c), c), axis=-1)
        area = c19_difference(np.cross(chi, psi))
        p_density = np.sum(abs(psi)**2, axis=-1)
        c_density = np.sum(abs(chi)**2, axis=-1)
        grad_p = (p_density+c_density)[..., None]*psi + 2*np.cross(area, chi.conj())/361
        grad_c = ((p_density+well(c_density))[..., None]*chi
                  + 2*c19_difference(chi) + 2*np.cross(psi.conj(), area)/361)
        return np.stack((grad_p[..., 0], grad_c[..., 0]))

    t = 1e-5
    np.testing.assert_allclose((gradients(t)-gradients(-t))/(2*t),
                               np.stack((expected_p, expected_c)), atol=2e-8, rtol=2e-8)


def centered_shift(angle, offset, step):
    """Stable difference of the two exact centered frequency symbols."""
    return -4*np.sin(angle + offset/2)*np.sin(offset/2)/step**2


def occupied_probe():
    """Check the coupled tangent on the uniform exterior of the native source."""
    radius = 7565233/500000
    defect = radius**2-19**2
    well = 3*defect**5/19**8
    slope = 15*defect**4/19**8
    population = (slope*radius**2-well)/(1.5*(1-slope))
    matter = np.sqrt(population)
    step = 1/19
    rates = np.array([radius**2+population, population+well])
    angles = 2*np.arcsin(step*np.sqrt(rates)/2)
    area = np.array([radius, -matter])
    stiffness = (2/361)*np.outer(area, area) + np.diag([0., 2.])
    phase_slopes = 2*np.sin(angles)/step**2
    scale = np.sqrt(phase_slopes)
    guess = np.linalg.eigvalsh(stiffness/scale[:, None]/scale[None, :])
    upper = 2*float(guess[-1])
    for wavelength in (32, 64, 128, 256):
        k = 2*np.pi/wavelength
        lap = 24*np.sin(k/2)**2

        def matrix(scaled_offset):
            return stiffness + np.diag(centered_shift(angles, lap*scaled_offset, step)/lap)

        roots = []
        for i in range(len(guess)):
            root = brentq(lambda z: np.linalg.eigvalsh(matrix(z))[i], 0, upper)
            residual, vectors = np.linalg.eigh(matrix(root))
            vector = vectors[:, i]
            if abs(residual[i]) > 1e-10:
                raise ArithmeticError("Occupied transverse dispersion did not close")
            roots.append((root, float(abs(vector[1]/vector[0]))))
        print(f"occupied wavelength={wavelength}: (phase shift/stencil, |chi/psi|) {roots}")


def scalar_radial_reference():
    """Refine a control radial Hamiltonian without using any target ratio."""
    # In units of a/g for distance and g^2/a for energy, the
    # independently chosen positive coefficients a and g both become one.
    extent = 100
    for intervals in (400, 800, 1600, 3200):
        pitch = extent/intervals
        radius = pitch*np.arange(1, intervals)
        diagonal = 2/pitch**2-1/radius
        off_diagonal = np.full(intervals-2, -1/pitch**2)
        energies = eigh_tridiagonal(diagonal, off_diagonal, select="i",
                                    select_range=(0, 1), eigvals_only=True)
        if not np.all(energies < 0):
            raise ArithmeticError("The reference control needs two bound modes")
        print(f"scalar pitch={pitch:8.5f}: energies={energies}, ratio={energies[1]/energies[0]:.9f}")


if __name__ == "__main__":
    check_transverse_tangent()
    occupied_probe()
    scalar_radial_reference()
