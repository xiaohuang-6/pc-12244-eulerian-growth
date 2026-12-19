"""Rational checks of the projection, compatibility and limiting construction."""
from fractions import Fraction as F
from itertools import product
e=[[F(i==j) for j in range(3)] for i in range(3)]
def dot(a,b):
    return sum(u*v for u,v in zip(a,b))
def mv(M,x):
    return [dot(a,x) for a in M]
def pair(X,Y):
    return sum(dot(a,b) for a,b in zip(X,Y))
def add(a,b):
    return [x+y for x,y in zip(a,b)]
def mul(c,x):
    return [c*v for v in x]
def lin(a,X,b,Y):
    return [add(mul(a,x),mul(b,y)) for x,y in zip(X,Y)]
def prod(a,b):
    return [mul(x,b) for x in a]
def dev(a):
    return lin(1,prod(a,a),-dot(a,a)/3,e)
def proj(M,k):
    r=dot(k,k)
    c=mv(M,k)
    c=mul(1/r,add(c,mul(-dot(k,c)/r,k)))
    return lin(1,prod(k,c),1,prod(c,k))
def err(M,k):
    return lin(1,M,-1,proj(M,k))
def cross(x,y):
    return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
Q=[dev(x) for x in e]
D=lambda i,j:lin(1,Q[i],-1,Q[j])
A=lin(F(1,3),Q[0],F(2,3),Q[1])
assert A==lin(F(1,3),Q[1],F(-1,3),Q[2])
assert A==lin(F(-1,3),Q[0],F(-2,3),Q[2])
for i,j in [(1,2),(0,1),(0,2)]:
    M=D(i,j)
    k=add(e[i],e[j])
    assert M==proj(M,k)
    assert cross(e[i],cross(e[j],e[i]))==e[j]
    print("shifted-mode squared errors for pair",i,j)
    losses=[]
    for n in (8,64,512):
        v=add(mul(n,k),[F(1),F(-2),F(3)])
        residual=err(M,v)
        losses.append(pair(residual,residual))
    assert losses[0]>losses[1]>losses[2]
    print([float(v) for v in losses])
for p in (F(1),F(1,3),F(1,100)):
    assert p*sum(pair(M,M)/p**2 for M in Q)/6==1/(3*p)
count=0
for k in product(map(F,range(-2,3)),repeat=3):
    if not dot(k,k):continue
    for w in e+[[F(-3),F(5),F(2)]]:
        M=dev(w)
        Z=proj(M,k)
        assert pair(M,M)==F(2,3)*dot(w,w)**2
        assert proj(Z,k)==Z and Z==proj(prod(w,w),k)
        assert pair(Z,err(M,k))==0
        assert pair(Z,Z)==2*dot(mv(Z,k),mv(Z,k))/dot(k,k)
        for a in e:
            v=add(a,mul(-dot(a,k)/dot(k,k),k))
            T=lin(F(1,2),prod(v,k),F(1,2),prod(k,v))
            assert pair(T,M)==pair(T,Z)
            assert 2*pair(T,T)==dot(v,v)*dot(k,k)
        count+=1
print("PASS projector and production identities",count)
