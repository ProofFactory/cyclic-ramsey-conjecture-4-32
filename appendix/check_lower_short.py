"""Compute the two actual cyclic maxima in the five Round 8 lower colorings."""
def verify(k, b):
    d, q = k-1, b-1
    base = d*q
    n = base+1
    def red(u,v):
        return base in (u,v) or min((u-v)%base,(v-u)%base)<d
    best_red = best_blue = 0
    for cut in range(n):
        w = [(cut+i)%n for i in range(n)]
        dp = [[0]*n for _ in w]
        blue = [1]*n
        for j in range(n):
            for i in range(j-1,-1,-1):
                edge_red=red(w[i],w[j])
                dp[i][j]=max(dp[i+1][j],dp[i][j-1],dp[i+1][j-1]+edge_red)
                if not edge_red:
                    blue[j]=max(blue[j],blue[i]+1)
        best_red=max(best_red,dp[0][-1])
        best_blue=max(best_blue,max(blue))
    assert (best_red,best_blue)==(k-1,b-1)
    print(f'Lower coloring at {n} vertices: red depth {best_red}, blue path order {best_blue}.')
if __name__=='__main__':
    for params in ((6,5),(6,6),(6,7),(8,4),(10,4)):
        verify(*params)
