"""Integer profiles with local and cyclic blocking tested at the same inversion."""
from functools import lru_cache
from itertools import product
import argparse


def population(size, t, w, d):
    return max(w, size - (d - 1) * (t - w) - min(2, t - w))


def stack(total, target):
    return max(0, (total - target) // 2 + 1)


@lru_cache(2048)
def separate(m, b, t, first_width, last_width):
    f, g = t - last_width + 1, t - first_width + 1
    return (min(f, g) >= m and f + g - 1 > t
            and stack(f + g, t + 1) + stack(f + g, b) >= m)


def residual(m, b, left, right):
    d = 2*m - 1
    separate.cache_clear()
    result = []
    for p, s in product(range(1,b), repeat=2):
        if left > (d - 1)*p + min(2,p) or right > (d - 1)*s + min(2,s):
            continue
        excess = p + s - b
        if min(p,s) >= 2*m and excess >= 2*m-2:
            continue
        first = next(w for w in range(1,p+1) if population(left,p,w,d) >= m)
        last = next(w for w in range(1,s+1) if population(right,s,w,d) >= m)
        if separate(m,b,p,first,first) and separate(m,b,s,last,last):
            continue
        success = False
        for a in range(1, min(p,excess+1) + 1):
            if not separate(m,b,p,a,a):
                break
            A = population(left,p,a,d)
            for c in range(1,min(s,excess+2-a)+1):
                if not separate(m,b,s,c,c):
                    break
                B = population(right,s,c,d)
                for h in range(1,min(m,A,B)+1):
                    inner = max(((A-h+a-1)//a)//2, ((B-h+c-1)//c)//2)
                    if h+inner>=m:
                        success = True
                        break
                if success:
                    break
            if success:
                break
        if not success:
            result.append((p,s))
    return result


def balanced(m,b):
    size=(2*m-1)*(b-1)+1
    return residual(m,b,size//2,(size+1)//2)


# Entries specify J, C, and z for A=4,5,...,Amax in the manuscript.
BRIDGES = (
    (9, 5, (0, 0, 1)),
    (10, 5, (0, 0, 1)),
    (11, 6, (0, 0, 1, 1, 2)),
    (12, 6, (0, 0, 0, 1, 2)),
    (14, 7, (0, 0, 0, 0, 1, 2, 3)),
)


def margins(m, J, C, zs, A, z):
    """Affine integer margins after substituting b=6m-J and p=4m-A."""
    d, b = 2*m-1, 6*m-J
    N = (d*(b-1) + 1)//2
    amax = 3+len(zs)
    bad = 4*m-amax-1
    bad_width = (bad-2*m+5)//2
    bad_cap = (d-1)*(bad-bad_width+1)+m+1
    p, smax = 4*m-A, 4*m-max(A,J+3-A)
    u, v = m-z, smax-3*m+C
    f, g = p-u+1, 3*m-C+1
    S = N-(d-1)*(p-u)-2
    T = N-(d-1)*(3*m-C)-2
    extra = int((J,A)==(11,6))
    h = m-extra
    # Local stack sizes are positive and affine; the outer stack sizes are
    # constant. The script checks positivity explicitly for this affine use.
    innerS = 1 + (2*f-p-1)//2
    innerT = 1 + (2*g-smax-1)//2
    return (N-bad_cap-1, amax-4, J-amax-1, u-1, v-1,
            f-m, g-m, 2*f-2-p, 2*g-2-smax, innerS-1, innerT-1,
            innerS+stack(2*f,b)-m, innerT+stack(2*g,b)-m,
            f+g-b, T-1, (u if z<=extra else S)-h,
            T-(m+v if extra else m))


def symbolic():
    count=0
    for J,C,zs in BRIDGES:
        for A,z in enumerate(zs,4):
            at_eight=margins(8,J,C,zs,A,z)
            at_nine=margins(9,J,C,zs,A,z)
            if min(at_eight)<0 or min(y-x for x,y in zip(at_eight,at_nine))<0:
                raise ValueError((J,A,at_eight,at_nine))
            count+=1
    print(f"Verified {count} affine parameter cases, valid for all m>=8.")


def bridges():
    tested=0
    for m,first,prior in [(3,10,12),(4,14,17),(5,19,22),(6,25,28),(7,30,34)]:
        for b in range(first,prior):
            possible=balanced(m,b)
            expected=[(12,14)] if (m,b)==(5,19) else []
            if possible!=expected:
                raise ValueError((m,b,possible))
            tested+=1
    print(f"Verified {tested} finite boundary orders, including the (12,14) half-cut case.")


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scan',action='store_true',help='also list unexcluded smaller orders')
    args=parser.parse_args()
    bridges()
    symbolic()
    if args.scan:
        for m in range(3,21):
            unresolved=[b for b in range(4,6*m-5) if balanced(m,b)]
            print(f"m={m}, orders left by scalar tests: {unresolved}")
