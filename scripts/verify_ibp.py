from collections import Counter, defaultdict
from itertools import combinations, product

import numpy as np

if not __debug__:
    raise SystemExit('Run with assertions enabled')


def geometry():
    owners = (0, 0, 3, 2, 1, 3, 1, 2, 2, 1, 3, 1, 2, 3, 0, 0)
    axes = range(4)
    side = 8

    def shift(site, axis):
        return tuple((coord + (axis == index)) % side for index, coord in enumerate(site))

    def owner(site):
        return owners[sum((coord % 2) << index for index, coord in enumerate(site))]

    stars = defaultdict(list)
    for site in product(range(side), repeat=4):
        assert owner(shift(site, owner(site))) == owner(site)
        for left, right in combinations(axes, 2):
            square = {(site, left), (site, right), (shift(site, left), right), (shift(site, right), left)}
            free = frozenset(edge for edge in square if owner(edge[0]) != edge[1])
            assert len(free) == 3
            for edge in free:
                stars[edge].append(free)
    columns = defaultdict(Counter)
    types = set()
    for source, faces in stars.items():
        assert len(faces) == 6
        adjacent = set().union(*faces) - {source}
        counts = Counter()
        entries = []
        for face in faces:
            for middle in face - {source}:
                ends = [middle]
                for other in stars[middle]:
                    if other != face:
                        assert face & other == {middle}
                        ends.extend(other - {middle})
                        counts.update(other - {middle})
                for endpoint in ends:
                    for column in face - {middle}:
                        entries.append((endpoint, column, int(endpoint != middle), int(source == column)))
        assert (len(adjacent), sum(counts[key] for key in adjacent), sum(num**2 for num in counts.values())) == (12, 16, 224)
        types.add((tuple(coord % 2 for coord in source[0]), source[1]))
        for endpoint, column, power, diagonal in entries:
            for extra, value in enumerate((2 * int(endpoint in adjacent), counts[endpoint])):
                columns[column][power + extra, diagonal] += value * 2**(2-power-diagonal)
    assert len(types) == 48 and len(columns) == 3 * side**4
    for totals in columns.values():
        for diagonal in range(2):
            assert [totals[power, diagonal] for power in range(3)] == [value * (2-diagonal) for value in (48, 64, 224)]
    print(len(types), 'types;', len(columns), 'unfolded columns passed')


def adj(matrix):
    return matrix.conj().swapaxes(-1, -2)


def trace(matrix):
    return matrix.trace(axis1=-2, axis2=-1).real


def test(rank):
    rng = np.random.default_rng(141 + rank)
    size = 96
    coupling = .23
    angles = 2*np.pi*np.arange(size)/size
    modes = 1j*np.fft.fftfreq(size, 1/size)

    def random_group():
        sample = rng.normal(size=(2, rank, rank))
        unitary, upper = np.linalg.qr(sample[0] + 1j*sample[1])
        unitary *= np.sign(upper.diagonal().real)
        unitary[:, 0] /= np.linalg.det(unitary)
        return unitary

    basis = []
    for low, high in combinations(range(rank), 2):
        for phase in (1, 1j):
            elementary = np.zeros((rank, rank), complex)
            elementary[low, high] = phase
            basis.append((elementary - adj(elementary))/np.sqrt(2))
    for index in range(1, rank):
        basis.append(1j*np.diag([1]*index + [-index] + [0]*(rank-index-1))/np.sqrt(index*(index+1)))
    casimir = rank - 1/rank
    assert np.allclose(sum(gen@gen for gen in basis), -casimir*np.eye(rank))
    errors = [0., 0.]
    control = [0., 0.]
    for reverse, inverse, diagonal in product((False, True), repeat=3):
        shared, outer, first, second, third = [random_group() for _ in range(5)]
        left, right = basis[0], basis[-1]
        insert = ((left@right + right@left)/2 @ first if diagonal else left@first@right)
        extra = [random_group() for _ in range(5)]

        def neighbor(link, end):
            return (adj(link) if reverse else link) @ second @ (adj(end) if inverse else end) @ third

        for gen in basis:
            eig, vectors = np.linalg.eigh(-1j*gen)
            speed = 1/min(abs(eig[abs(eig) > 1e-8]))
            orbit = (vectors * np.exp(1j*angles[:, None, None]*speed*eig)) @ adj(vectors)
            def derivative(values):
                return np.fft.ifft(modes*np.fft.fft(values)).real/speed

            for step in range(2):
                moving = orbit @ (outer if step else shared)
                if step:
                    coefficient = sum(trace(insert @ direction @ shared)*trace(neighbor(direction @ shared, moving)) for direction in basis)
                    action = trace(neighbor(shared, moving)) + sum(trace(moving @ factor) for factor in extra)
                else:
                    coefficient = trace(insert @ moving)
                    action = trace(moving @ first) + trace(neighbor(moving, outer)) + sum(trace(moving @ factor) for factor in extra[:4])
                field = (1+.2*trace(moving @ second)) * (1-.3*trace(moving @ third))
                density = np.exp(coupling*action)
                slope = derivative(coefficient)
                nondrift = derivative(slope)*field + slope*derivative(field)
                drift = coupling*slope*field*derivative(action)
                residual = abs(np.mean(density*(nondrift+drift)))
                assert residual < 1e-15
                errors[step] = max(errors[step], residual)
                control[step] = max(control[step], abs(np.mean(density*(nondrift-drift))))
    print(rank, 'max residuals', *errors, 'wrong-sign controls', *control)
    assert min(control) > 1e-5


geometry()
test(2)
test(3)
