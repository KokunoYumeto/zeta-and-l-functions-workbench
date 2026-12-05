"""Exact rational pencils; Sturm intervals certify every asserted strict separation."""
import json
from sympy import I, Matrix, Poly, Rational, symbols

z=symbols('z')
profiles={
 'symmetric_constant':[(-1,1,1)],
 'two_unequal_plateaus':[(-1,0,1),(0,1,5)],
 'narrow_asymmetric_core':[(Rational(-1,3),Rational(1,9),1),(Rational(1,9),1,7)]
}

def check(name,intervals):
    def moment(k):
        return sum(Rational(weight,k+1)*(Rational(right)**(k+1)-Rational(left)**(k+1))
                   for left,right,weight in intervals)
    moments=[moment(k) for k in range(18)]
    output=[]
    previous=[]
    for m in range(1,10):
        G=Matrix(m,m,lambda i,j:moments[i+j])
        J=Matrix(m,m,lambda i,j:Rational(j-i,2)*moments[i+j-1] if i+j else 0)
        assert G.det()>0 and J==-J.T
        # det(zG-iJ)/det(G) by exact characteristic polynomial of G^-1 iJ.
        poly=Poly((G.inv()*(I*J)).charpoly(z).as_expr(),z)
        assert poly.gcd(poly.diff()).degree()==0
        assert (poly.eval(0)==0)==(m%2==1)
        roots=poly.intervals(eps=Rational(1,10**8))
        assert len(roots)==m and all(mult==1 for _,mult in roots)
        listed=[iv for iv,_ in roots]
        for i,(a,b) in enumerate(previous):
            assert listed[i][1]<a and b<listed[i+1][0]
        smallest=min((min(abs(a),abs(b)) for a,b in listed if a*b>0),default=None)
        gap=min((listed[i+1][0]-listed[i][1] for i in range(m-1)),default=None)
        # Omitting the derivative of the taper would leave formal differentiation,
        # a nilpotent operator, and would fail to reproduce this nonzero gap.
        if m>=2: assert smallest is not None and smallest>0
        output.append(dict(dimension=m,distinct_certified_roots=len(listed),has_central_root=m%2==1,
                           smallest_nonzero_abs_lower=round(float(smallest),7) if smallest else None,
                           smallest_gap_lower=round(float(gap),7) if gap else None))
        previous=listed
    return dict(profile=name,rows=output)

if __name__=='__main__':
    print(json.dumps([check(n,p) for n,p in profiles.items()],indent=2))
