"""Check the recorded radius-six b=9 array against every disjoint symmetric shell test."""
import json
import lzma
import sys
from pathlib import Path
from functools import lru_cache
from all_cuts import check
from all_cuts_bridge import violation_count, blue_failure

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent / "propagation"))
from check_two_stacks import separate, population

@lru_cache(None)
def shell(m,b,l,r,p,s):
 d=2*m-1
 for a in range(1,p+1):
  if not separate(m,b,p,a,a):break
  A=population(l,p,a,d)
  for c in range(1,s+1):
   if a+c>p+s-b+2 or not separate(m,b,s,c,c):break
   B=population(r,s,c,d)
   for h in range(1,min(A,B,m)+1):
    if h+max(((A-h+a-1)//a)//2, ((B-h+c-1)//c)//2)>=m:return True
 return False
def rejected(b,model):
 n=5*(b-1)+2;D=model['depth'];P=model['path']
 bad=[]
 for l in range(3,n-2):
  for r in range(3,n-l+1):
   for i in range(n):
    for gap in range(n-l-r+1):
     j=(i+l+gap)%n
     p,s=int(P[i][l-1]),int(P[j][r-1])
     if (min(p,s)>=6 and p+s-b>=4) or (max(int(D[i][l-1]),int(D[j][r-1]))<=2 and shell(3,b,l,r,p,s)):
      bad.append((l,r,i,j,p,s))
 return bad

if __name__ == "__main__":
    with lzma.open(root / "all_cuts_nine_radius6.json.xz", "rt") as stream:
        model = json.load(stream)
    n, number = check(3, 9, model, radius=6)
    assert not violation_count(9, model)
    assert not rejected(9, model)
    print("b=9: checked all single lists, near-cover pairs and arbitrary disjoint symmetric joins.")
    print("Compulsory blue chords to radius six:", number)
    print("First radius with a compulsory nine-path:", blue_failure(9, model))
