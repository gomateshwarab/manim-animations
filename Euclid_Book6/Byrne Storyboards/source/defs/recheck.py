"""Second check of the three wrong turns and the checks on random figures. Shares no code with verify.py."""
import random, math
random.seed(6); n = 5000; close = lambda a, b: math.isclose(a, b, rel_tol=1e-9)
for _ in range(n):
    # 1: any two rectangles have equal angles; similar only if the side ratios match. A leaning rhombus never matches a square.
    a, b, c, d = (random.uniform(1, 9) for _ in range(4)); assert not close(a/b, c/d) and not close(a/b, d/c)
    t = random.uniform(5, 85); assert not close(t, 90)
    # 2: scaled sides (k not 1) are never reciprocal, in either pairing; the side a*b/c always is
    k = random.choice([random.uniform(.2, .95), random.uniform(1.05, 5)])
    assert not close(a/(k*a), (k*b)/b) and not close(a/(k*b), (k*a)/b)
    e = a*b/c; assert close(a/c, e/b) and close(a*b, c*e)
    # 3: apex past the base end: the near side is always longer than the perpendicular
    base, over, h = random.uniform(1, 9), random.uniform(.5, 9), random.uniform(1, 9)
    A, B, C = (0, 0), (base, 0), (base+over, h)
    heron = [math.dist(A, B), math.dist(B, C), math.dist(A, C)]; s = sum(heron)/2
    ar = math.sqrt(s*(s-heron[0])*(s-heron[1])*(s-heron[2]))
    assert abs(2*ar/base - h) < 1e-5 and heron[1] > h
    # mean ratio: whole-number cuts never work, on lines of any whole length
    w = random.randint(2, 10**6); m = random.randint(1, w-1); assert m*m != w*(w-m)
    # and the cut is found by bisection at 0.618... of the line
    lo, hi = 0, w
    for _ in range(80):
        mid = (lo+hi)/2
        if mid*mid < w*(w-mid): lo = mid
        else: hi = mid
    assert close(lo/w, (math.sqrt(5)-1)/2)
print("recheck passes on", n, "random figures")
