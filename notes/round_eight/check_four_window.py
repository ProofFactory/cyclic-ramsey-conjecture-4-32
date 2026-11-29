"""Check the uniform even-m shared-center obstruction on small orders."""
from itertools import combinations


def check(m):
    n = 3*m - 1
    guard = m//2
    def blue(i,j):
        i,j = sorted((i,j))
        return guard <= i < j < n-guard and j-i >= m-1
    D = [[0]*n for _ in range(n)]
    for size in range(2,n+1):
        for i in range(n-size+1):
            j = i+size-1
            D[i][j] = max(D[i+1][j],D[i][j-1],D[i+1][j-1]+(not blue(i,j)))
    assert D[0][-1] == m-1
    f = [i for i in range(n) if any(blue(i,j) for j in range(i+1,n))]
    e = [j for j in range(n) if any(blue(i,j) for i in range(j))]
    assert len(f)==len(e)==m and f[-1]==e[0]
    for q in combinations(range(n),4):
        perimeter = [blue(q[z],q[(z+1)%4]) for z in range(4)]
        assert sum(perimeter) < 3


if __name__=='__main__':
    for m in range(4,21,2):
        check(m)
    print("Verified nine shared-center examples, even m=4 through 20.")
