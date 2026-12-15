import sympy as sp, random
x,y,a,b=sp.symbols('x y a b',positive=True)
f=lambda t:1/t
R=[]
def rec(n,desc,ok): R.append((n,desc,ok)); print(n,ok,desc)
# step 4 examples
ex=[(sp.Rational(1,2),2),(sp.Rational(1,17),17),(sp.Rational(4,5),sp.Rational(5,4)),(1/sp.pi,sp.pi)]
rec(4,"examples 1/2->2,1/17->17,4/5->5/4,1/pi->pi",all(sp.simplify(f(p)-q)==0 for p,q in ex))
# step 5: 0<x<1 => 1/x>1
rec(5,"0<x<1 => 1/x>1 (reduce_inequalities)", sp.solve_univariate_inequality(1/x>1,x,relational=False)==sp.Interval.open(0,1))
# step 6: y>1 => x=1/y in (0,1) and f(x)=y
yy=sp.Symbol('yy')
rec(6,"f(1/y)=y and 1/y in (0,1) for y>1", sp.simplify(f(1/y)-y)==0 and sp.imageset(sp.Lambda(yy,1/yy),sp.Interval.open(1,sp.oo))==sp.Interval.open(0,1))
# step 7: 0<a<b => 1/a>1/b : 1/a-1/b=(b-a)/(ab)
rec(7,"1/a-1/b == (b-a)/(ab) (>0 when 0<a<b)", sp.simplify(1/a-1/b-(b-a)/(a*b))==0 and all((1/u>1/v) for u,v in [sorted([random.random(),random.random()]) for _ in range(10000)] if u<v))
# step 8 numerics
rec(8,"1/0.001=1000, 1/0.0001=10000", sp.Rational(1,1000)**-1==1000 and sp.Rational(1,10000)**-1==10000)
v=sp.N(1/sp.Rational('1729.641'),15); print("1/1729.641 =",v)
rec(8,"1/1729.641 starts 0.000578154 and lies in (0.0001,0.001)", str(v).startswith('0.000578154') and 0.0001<v<0.001)
# monotone => injective on (0,1); random check of bijection round-trip
rec(9,"round trip f(f(x))=x", sp.simplify(f(f(x))-x)==0)
# ---- new scenes S4/S5 ----
n,m=sp.symbols('n m',positive=True,integer=True)
rec(12,"1->1, 2->1/2, 13->1/13, 25->1/25", all(sp.Rational(1,k)==v for k,v in [(1,1),(2,sp.Rational(1,2)),(13,sp.Rational(1,13)),(25,sp.Rational(1,25))]))
rec(13,"1/n in (0,1] for n>=1 and 1 is the boundary", all(0<sp.Rational(1,k)<=1 for k in range(1,10001)) and sp.Rational(1,1)==1)
rec(15,"1/n-1/m == (m-n)/(nm) -> injective; brute force n,m<=2000 distinct", sp.simplify(1/n-1/m-(m-n)/(n*m))==0 and len({sp.Rational(1,k) for k in range(1,2001)})==2000)
rec(16,"onto Y: f(n)=1/n by construction", sp.simplify((1/n).subs(n,n)-1/n)==0)
s1=sp.solve(sp.Eq(1/sp.Symbol('t'),sp.Rational(3,10))); s2=sp.solve(sp.Eq(1/sp.Symbol('t'),1/sp.sqrt(2)))
print("1/n=0.3 ->",s1,"  1/n=1/sqrt2 ->",s2)
rec(17,"n=10/3 and n=sqrt2 are not natural", s1==[sp.Rational(10,3)] and not s1[0].is_integer and s2==[sp.sqrt(2)] and not s2[0].is_integer)

# CI: exit non-zero if any check failed
import sys
_failed = [r[0] for r in R if not r[2]]
print(f"{len(R) - len(_failed)}/{len(R)} pass" + (f"; FAILED: {_failed}" if _failed else ""))
sys.exit(1 if _failed else 0)
