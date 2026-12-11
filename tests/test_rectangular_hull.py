from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def kernels(vertices, depth):
    out = {}
    for t in range(depth):
        width = 2**(depth-t)
        for i in range(2**t):
            ks = set()
            for q in vertices:
                left = sum(q[i*width:i*width+width//2])
                right = sum(q[i*width+width//2:(i+1)*width])
                if left+right:
                    ks.add(left/(left+right))
            out[t, i] = sorted(ks) or [F(0)]
    return out


def enumerate_hull(ks, depth):
    for choices in product(*ks.values()):
        p = dict(zip(ks, choices))
        mass = [F(1)]
        for t in range(depth):
            mass = [x*y for i, x in enumerate(mass)
                    for y in (p[t, i], 1-p[t, i])]
        yield tuple(mass)


def dp(ks, payoff, depth):
    val = list(map(F, payoff))
    for t in reversed(range(depth)):
        val = [max(k*val[2*i]+(1-k)*val[2*i+1]
                   for k in ks[t, i]) for i in range(2**t)]
    return val[0]


def law(*weights):
    return tuple(F(x, sum(weights)) for x in weights)


def test_fixed_marginals():
    q = [law(1,9,9,1), law(9,1,1,9)]
    k = kernels(q, 2)
    b = (0,1,0,1)
    assert max(dot(x,b) for x in q) == F(1,2)
    assert dp(k,b,2) == F(9,10)
    assert dp(k,tuple(-x for x in b),2) == -F(1,10)
    assert law(1,9,1,9) in set(enumerate_hull(k,2))


def test_null_nodes_and_exact_dp():
    q = [law(0,0,0,0,1,2,0,1), law(0,0,0,0,0,1,2,1),
         law(0,0,0,0,3,0,1,0)]
    k = kernels(q,3)
    hull = list(enumerate_hull(k,3))
    assert all(sum(x)==1 and sum(x[:4])==0 for x in hull)
    for h in product((-1,0,1), repeat=8):
        assert dp(k,h,3)==max(dot(x,h) for x in hull)


def test_rectangular_local_quotes():
    # Root left mass 1/2; each branch has independent left kernel 1/4 or 3/4.
    q = [law(a,4-a,b,4-b) for a,b in product((1,3),repeat=2)]
    k = kernels(q,2)
    assert set(enumerate_hull(k,2)) == set(q)
    for h in product((-1,0,1),repeat=4):
        assert dp(k,h,2)==max(dot(x,h) for x in q)


def test_conditional_projection_weights():
    q0,q1 = law(1,1,3,3),law(3,1,0,0)
    mix=tuple((a+b)/2 for a,b in zip(q0,q1))
    # Node reach changes the mixture weights: 1/5 and 4/5, not 1/2.
    assert mix[0]/sum(mix[:2]) == F(1,5)*F(1,2)+F(4,5)*F(3,4)
