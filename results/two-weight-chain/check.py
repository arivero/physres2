"""Reproduce the two ordered paths and the tree-level calibration with NumPy."""
import numpy as np


def create(index):
    a = np.zeros((16, 16))
    for k in range(16):
        if not (k >> index) & 1:
            a[k | (1 << index), k] = (-1)**((k % (1 << index)).bit_count())
    return a


def paths():
    eye = np.eye(16)
    modes = [create(i) for i in range(4)]
    for i, a in enumerate(modes):
        for j, b in enumerate(modes):
            assert np.allclose(a@b+b@a, 0)
            assert np.allclose(a@b.T+b.T@a, eye*(i == j))
    bu, bd, lu, ld = modes
    charge_b = eye - bu@bu.T - bd@bd.T
    charge_l = -eye + lu@lu.T + ld@ld.T
    spin_up = bu@bd.T + lu@ld.T
    b = ld@eye[0]
    ell = bu@lu@b
    scalar = (bu@ld-bd@lu)@eye[0]/np.sqrt(2)
    vector = (bu@ld+bd@lu)@eye[0]/np.sqrt(2)
    mixed = lu@ld@eye[0]
    assert np.allclose(spin_up@scalar, 0)
    assert np.isclose(np.linalg.norm(spin_up@vector)**2, 2)
    for state, nb, nl in [(b, 1, 0), (ell, 0, 1), (scalar, 0, 0),
                          (vector, 0, 0), (mixed, 1, 1)]:
        assert np.allclose(charge_b@state, nb*state)
        assert np.allclose(charge_l@state, nl*state)
    signed = [2*(ell@lu@s)*(s@bu@b) for s in (scalar, vector)]
    signed.append(2*(ell@bu@mixed)*(mixed@lu@b))
    assert np.allclose(signed, [-1, -1, 2])
    print("Signed products in units of m:", np.round(signed, 8))


def spectrum():
    # Antisymmetric and symmetric off-diagonal hidden generators. The
    # lower member of the probe doublet is the (2,3) matrix unit.
    h = np.zeros((3, 3))
    h[1, 2] = 1
    generators = [(h+h.T)/2, (h-h.T)/(2j)]
    y = np.diag([-1, -1, 2])/6
    iz = np.diag([1, -1, 0])/2
    for charge in (y, iz):
        assert np.allclose(charge@h-h@charge, -h/2)
    v, g = 7., .31
    q = v*np.eye(3)
    # Contract the microscopic generator in the two Yukawa terms with
    # q and with the unit-normalized hyperino adjoint modes sqrt(2) T.
    yb = np.array([[2*g*np.trace(q.T@a@c) for c in generators] for a in generators])
    yl = np.array([[2*g*np.trace(c@a@q) for c in generators] for a in generators])
    mv2 = np.array([[g*g*np.trace(q.T@(a@c+c@a)@q)
                     for c in generators] for a in generators])
    b, ell = 1197.449, 105.6583745
    x = (b-ell)/(b+ell)
    mb = np.linalg.svd((1+x)*yb, compute_uv=False)
    ml = np.linalg.svd((1-x)*yl, compute_uv=False)
    assert np.allclose((mb+ml)/2, np.sqrt(np.linalg.eigvalsh(mv2)))
    scale = b/mb[0]
    assert np.isclose(ml[0]*scale, ell)
    pred = np.sqrt(mv2[0, 0].real)*scale
    kaon = 493.677
    print(f"x={x:.8f}, mass={pred:.6f} MeV, excess={pred-kaon:.6f} MeV")
    print(f"Required real moment-map coefficient = {(kaon/pred)**2:.8f}")


if __name__ == "__main__":
    paths()
    spectrum()
