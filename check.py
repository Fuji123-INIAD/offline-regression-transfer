"""Compare the two different five-point examples for offline approximation."""
from fractions import Fraction as Q
def c(y):
    if len(y)<=2:return Q(0)
    x=[2*i-len(y)+1 for i in range(len(y))]
    slope=Q(sum(a*b for a,b in zip(x,y)),sum(u*u for u in x))
    return sum((v-Q(sum(y),len(y))-u*slope)**2 for u,v in zip(x,y))
assert c([0,1,0])==Q(2,3)
assert c([3,0,0,0,0])==Q(18,5) and c([3,0,0,0,0,0])==Q(30,7)
lam,eps,eta=Q(9,2),Q(3,4),Q(3,11)
for last in [0,1]:
    y=[3,0,0,0,last]
    f=[Q(0)]
    for j in range(1,6):
        f.append(min(f[i]+lam+c(y[i:j]) for i in range(j)))
    vals=[(1-eta)*f[i]+lam+c(y[i:4]) for i in (0,1)]
    parent=vals.index(min(vals))
    proxy=(min(vals)+c(y[1:])-c(y[1:4]))/(1-eta)
    real=f[parent]+lam+c(y[parent:])
    assert parent==0 and f[5]<=real<=proxy<=(1+eps)*f[5]
    assert (real>f[5])==bool(last)
    local=min(f[i]+lam+c(y[i:]) for i in [0,1])
    if last:
        assert (local,real,proxy)==(Q(93,10),Q(97,10),Q(165,16))
        assert f[5]==f[2]+lam+c(y[2:])==Q(55,6)<local
    print(y,'optimal',f[5],'restricted',local,'realized',real,'proxy',proxy)
for n in range(1,31):
    assert c([3*i+7 for i in range(n)])==0
print('singular and exact-fit checks passed')
