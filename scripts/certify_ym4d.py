from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import cos, sin, sqrt, fsum, pi
import argparse
import sys

if not __debug__:
    raise SystemExit('Run with assertions enabled')
owners = [0,0,3,2,1,3,1,2,2,1,3,1,2,3,0,0]


def active(link):
    pos, axis = link
    return owners[sum((val % 2) << idx for idx, val in enumerate(pos))] != axis


def shift(pos, axis, step):
    return tuple(val + step*(idx == axis) for idx, val in enumerate(pos))


def near(link):
    pos, axis = link
    for other in range(4):
        if axis == other:
            continue
        for sign in [1, -1]:
            start = pos if sign == 1 else shift(pos, other, -1)
            face = {(start, axis), (start, other), (shift(start, other, 1), axis),
                    (shift(start, axis, 1), other)}
            free = frozenset(filter(active, face))
            assert len(free) == 3
            yield free


def geometry():
    table = Counter()
    columns = Counter()
    for pos in product(range(2), repeat=4):
        for axis in range(4):
            link = pos, axis
            assert active(link) == active((shift(pos, axis, 1), axis))
            faces = list(near(link))
            if not active(link):
                continue
            adj = set().union(*faces) - {link}
            paths = Counter()
            entries = []
            for face in faces:
                for mid in face - {link}:
                    for arg in face - {mid}:
                        entries.append((mid, arg, 0, 2 if arg != link else 1))
                    for second in near(mid):
                        if second != face:
                            assert face & second == {mid}
                            paths.update(second - {mid})
                            for end in second - {mid}:
                                for arg in face - {mid}:
                                    entries.append((end, arg, 1, 2 if arg != link else 1))
            for end, (base, direction), order, weight in entries:
                for power, total in enumerate([6*int(end in adj), 3*paths[end]]):
                    columns[tuple(val%2 for val in base), direction, order+power, weight] += weight*(2-order)*total
            table[len(adj), sum(paths[end] for end in adj), sum(val**2 for val in paths.values())] += 1
    assert table == {(12, 16, 224): 48}
    print('48 types: degree, adjacent paths, squared multiplicity = (12, 16, 224)')
    assert len(columns) == 288 and all(val == 16*weight*[9,12,42][power] for (_,_,power,weight), val in columns.items())
    return max(row[1] for row in table), max(row[2] for row in table)


overlap, squares = geometry()
scale = 10**52


def decimal(num):
    return '%d.%052d' % divmod(num, scale)


def root(label, margin, unit):
    lower, upper = 0, scale
    while upper-lower > 1:
        mid = (lower+upper)//2
        if margin(Q(mid, scale*unit)) > 0:
            lower = mid
        else:
            upper = mid
    assert margin(Q(lower, scale*unit)) > 0 > margin(Q(upper, scale*unit))
    print(label, decimal(lower), decimal(upper))
    return Q(lower, scale*unit)


def certify(label, unit, dim, diag, mixed, factor, diag_sq):
    assert factor**2 >= diag_sq
    reduction = ((2+factor)/3)**2
    def mass(beta):
        ratio = beta/dim
        return Q(1,2)-beta*ratio*(diag+540*mixed*ratio+reduction*(27+Q(9,4)*overlap*ratio+Q(9,16)*squares*ratio**2))

    def area(beta):
        ratio = beta/dim
        return Q(1,2)-6*beta-beta*ratio*((0 if unit == 4 else Q(3,2))+180*mixed*ratio+diag_sq*(6+60*ratio**2))

    print(label)
    joint = min(root('mass', mass, unit), root('area', area, unit))
    assert joint > Q('.0604707271') > Q('.06047') > Q(1,24) > 1/Q('28.840002') > Q(1,48)
    if unit > 1:
        assert mass((Q('.345') if unit == 4 else Q('.760'))/unit) < 0


certify('SU2 beta_W', 4, Q(3,4), 6, 1, Q('.578'), Q(1,3))
certify('SU3 beta_W', 9, Q(8,9), 6*(Q(1,4)+2*Q('1.174')), Q('1.174'), Q('.662'), Q(7,16))
certify('N>=4 uniform b', 1, Q(15,16), Q(51,2), Q(9,4), Q('.708'), Q(1,2))


def check_group(rank):
    indices = range(rank)

    def matrix(entry):
        return [[entry(row,col) for col in indices] for row in indices]

    def mul(left, right):
        return matrix(lambda row,col: sum(left[row][idx]*right[idx][col] for idx in indices))

    def trace(value):
        return sum(value[idx][idx].real for idx in indices)

    def pair(left, right):
        return sum((left[row][col]*right[col][row]).real for row in indices for col in indices)

    def bracket(left, right):
        first, second = mul(left,right), mul(right,left)
        return matrix(lambda row,col: first[row][col]-second[row][col])

    basis = []
    for high in range(1,rank):
        for low in range(high):
            for phase in (1,1j):
                def rotation(angle, high=high, low=low, phase=phase):
                    return matrix(lambda row,col: (cos(angle) if row in (low,high) else 1) if row == col else
                                  sin(angle)*(phase if (row,col)==(low,high) else
                                              -phase.conjugate() if (row,col)==(high,low) else 0))
                gen = matrix(lambda row,col: (phase*(row==low and col==high)-phase.conjugate()*(row==high and col==low))/sqrt(2))
                basis.append((gen,rotation,sqrt(2)))
        norm = sqrt(high*(high+1))
        def diagonal(angle,high=high):
            return matrix(lambda row,col: (cos(angle)+1j*sin(angle))**(1 if row<high else -high if row==high else 0) if row==col else 0)
        basis.append((matrix(lambda row,col: 1j*((row<high)-high*(row==high))*(row==col)/norm),diagonal,norm))
    generators = [item[0] for item in basis]
    casimir = rank-1/rank
    errors = []
    products = [mul(gen,gen) for gen in generators]
    for row in indices:
        for col in indices:
            errors.append(abs(sum(item[row][col] for item in products)+casimir*(row==col)))
    for idx, left in enumerate(generators):
        for other, right in enumerate(generators):
            errors.append(abs(pair(left,right)+(idx==other)))
            errors.append(abs(sum(pair(bracket(left,gen),bracket(right,gen)) for gen in generators)/4+(idx==other)*rank/2))
    print('SU',rank,'basis, Casimir, Ricci max error',max(errors), file=sys.stderr)
    assert max(errors) < 1e-12

    def seed(offset):
        value = diagonal(0)
        for idx, (_,rotate,_) in enumerate(basis):
            value = mul(value,rotate(.43*sin(idx+offset)))
        return value

    shared, outer = seed(.3), seed(2.1)
    coupling = .27
    for same in (False,True):
        insert = mul(generators[0], generators[0 if same else -1])
        coeff = [pair(insert,mul(gen,shared)) for gen in generators]
        def contraction(value):
            return sum(weight*pair(gen,value) for gen,weight in zip(generators,coeff))
        for step in (1,2):
            residuals = []
            for gen, rotate, speed in basis:
                terms = []
                for idx in range(128):
                    angle = 2*pi*idx/128
                    moving = mul(rotate(angle),shared if step==1 else outer)
                    velocity = mul(gen,moving)
                    accel = mul(gen,velocity)
                    if step == 1:
                        action = trace(moving)+pair(moving,outer)
                        drift = trace(velocity)+pair(velocity,outer)
                        first, second = pair(insert,velocity), pair(insert,accel)
                    else:
                        action = trace(shared)+pair(shared,moving)
                        drift = pair(shared,velocity)
                        first, second = contraction(mul(shared,velocity)), contraction(mul(shared,accel))
                    weight = 1+.2*trace(moving)
                    deriv = .2*trace(velocity)
                    density = 1.
                    for degree in range(32,0,-1):
                        density = 1+coupling*action*density/degree
                    terms.append(density*(second*weight**2+first*(2*weight*deriv+coupling*drift*weight**2)))
                residuals.append(abs(fsum(terms)/len(terms)))
            print('SU',rank,'diagonal',same,'step',step,'max orbit residual',max(residuals), file=sys.stderr)
            assert all(value < 1e-15 for value in residuals)


parser = argparse.ArgumentParser()
parser.add_argument('--exact-only', action='store_true', help='skip floating diagnostics on stderr')
if not parser.parse_args().exact_only:
    check_group(2)
    check_group(3)
