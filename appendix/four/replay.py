"""Check all geometric premises, then replay the ordered hints using packed clauses."""
from array import array
from pathlib import Path
import lzma
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'five'))
from check import Instance, require

def verify(n):
    graph = Instance(n,4,(n+1)//3)
    literals = array('i')
    offsets = array('I',[0])
    def store(clause):
        literals.extend(clause)
        offsets.append(len(literals))
    with lzma.open(HERE / f'order{n}.cnf.xz','rt') as stream:
        fmt, kind, nv, na = stream.readline().split()
        nv, na = int(nv), int(na)
        require((fmt,kind)==('p','cnf') and nv==len(graph.edges)+len(graph.arcs), 'bad header')
        for row in stream:
            clause = list(map(int,row.split()))
            require(clause and clause.pop()==0, 'missing clause terminator')
            require(all(1<=abs(v)<=nv for v in clause) and
                    len({abs(v) for v in clause})==len(clause), 'invalid axiom')
            graph.licensed(clause)
            store(clause)
    require(len(offsets)==na+1,'bad axiom count')
    values = array('b',[0])*(nv+1)
    hints = steps = 0
    ended = False
    with lzma.open(HERE / f'order{n}.lrat.xz','rt') as stream:
        for row in stream:
            fields=list(map(int,row.split()))
            require(not ended and fields[-1]==0 and fields.count(0)==2 and
                    fields[0]==len(offsets),'invalid proof identifier or delimiter')
            split=fields.index(0)
            clause=fields[1:split]
            refs=fields[split+1:-1]
            require(bool(refs),'missing antecedents')
            changed=[]
            for lit in clause:
                v=abs(lit)
                require(1<=v<=nv and not values[v],'invalid derived clause')
                values[v]=-1 if lit>0 else 1
                changed.append(v)
            for j,ref in enumerate(refs):
                require(0<ref<len(offsets),'invalid antecedent')
                candidate=0
                for pos in range(offsets[ref-1],offsets[ref]):
                    lit=literals[pos]
                    value=values[abs(lit)]
                    require(value==0 or (value>0)!=(lit>0),'satisfied premise')
                    if value==0:
                        require(candidate==0,'nonunit premise')
                        candidate=lit
                if j==len(refs)-1:
                    require(candidate==0,'missing final conflict')
                else:
                    require(candidate!=0,'early conflict')
                    v=abs(candidate)
                    values[v]=1 if candidate>0 else -1
                    changed.append(v)
            for v in changed: values[v]=0
            store(clause)
            hints+=len(refs)
            steps+=1
            ended=not clause
    require(ended,'empty clause missing')
    print(f'{n} vertices: {na:,} geometric axioms, {steps:,} additions, {hints:,} unit hints; empty clause verified.',flush=True)

if __name__=='__main__':
    for order in (map(int,sys.argv[1:]) if len(sys.argv)>1 else (23,29)):
        verify(order)
