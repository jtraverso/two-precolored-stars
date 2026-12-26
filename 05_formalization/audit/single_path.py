"""Independent audit of the single-path argument in Section 6.4."""
from itertools import permutations, product
from functools import lru_cache
import json
from pathlib import Path

rows = {
'A':('012120012012','',''),
'B':('012120013013','',''),
'C':('012120001001','03','xyB'),
'D':('012120033033','13','xyB'),
'E':('012123013001','03','0yB 5yB'),
'F':('012123123012','03','0xB 0yA'),
'G':('001123123001','03','1xE 1yF'),
'H':('001123223002','12','2xG xyG'),
'I':('012123113011','01','1yH xyE'),
'J':('012120003003','13','13C 1xI'),
'K':('012120000000','01','xyC'),
'L':('012120333333','03','xyD')}
# Supply the cut colors explicitly so x and y are unambiguous.
cut = dict(C='00',D='33',E='30',F='30',G='30',H='22',I='11',J='33',K='00',L='33')
sides = 'LLLRRRLLLRRR'
def require(ok, detail):
    if not ok:
        raise ValueError(detail)
def matchings(s,I):
    if not I:
        yield []
        return
    i=I[0]
    for j in I[1:]:
        if (s[i]==s[j])==(sides[i]!=sides[j]):
            for rest in matchings(s,[k for k in I if k!=i and k!=j]):
                yield [(i,j)]+rest
def encode(w):
    return sorted(zip(w[:3],w[3:6])),sorted(w[6:9]),sorted(w[9:])
@lru_cache(None)
def recognize(w):
    for rev in (False,True):
        v=w[3:6]+w[:3]+w[9:]+w[6:9] if rev else w
        for p in permutations('0123'):
            sig=encode(v.translate(str.maketrans('0123',''.join(p))))
            for key,(s,_,_) in rows.items():
                if sig==encode(s):
                    return key,rev,''.join(p)
    raise ValueError(w)
if __name__ == "__main__":
    targets=set()
    for z in ('012120','012201'):
        for w in map(''.join,product('0123',repeat=3)):
            k,_,_=recognize(z+w+w)
            targets.add(k)
            require((len(set(w))==3)==(k in 'AB'),k)
    require(targets==set('ABCDJKL'),targets)
    report={}
    for k,(s,ab,rule) in rows.items():
        require(recognize(s)[0]==k,k)
        if not ab: continue
        responses={}
        count=0
        def name(i):
            if i<6:return str(i)
            if i<9:return 'x' if s[i]==cut[k][0] else '?'
            return 'y' if s[i]==cut[k][1] else '?'
        for pairs in matchings(s,[i for i,c in enumerate(s) if c in ab]):
            count+=1
            works=False
            for i,j in pairs:
                for a,b,to in rule.split():
                    if {a,b} != {name(i),name(j)}: continue
                    post=list(s)
                    for pos in (i,j):post[pos]=ab[1] if post[pos]==ab[0] else ab[0]
                    got,rev,rename=recognize(''.join(post))
                    require(got==to and got<k,(k,a,b,to,got))
                    responses[a+b]=dict(to=got,reverse=rev,rename=rename)
                    works=True
            require(works,(k,pairs))
        require(count and len(responses)==len(rule.split()),k)
        report[k]=dict(word=s,colors=ab,pairings=count,paths=responses)
    print(json.dumps(report,indent=2))
