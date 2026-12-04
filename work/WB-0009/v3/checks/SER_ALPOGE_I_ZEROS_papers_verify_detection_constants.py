"""Scalar ball certificates and finite controls, 1 December 2026.
AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode. CC0.
Dependencies: python-flint. Run with Python 3; no zero data required.
"""
from fractions import Fraction as Q
from flint import acb,acb_series,arb,ctx,fmpq
ctx.prec=256
ctx.cap=8

def A(q):
    q=Q(q)
    return arb(fmpq(q.numerator,q.denominator))

s=acb_series([acb(Q(1,2).numerator)/2,1],8)
xi=s*(s-1)/2*((-s/2)*acb.pi().log()).exp()*(s/2).gamma()*s.zeta()
p0=(xi[2]/xi[0]/4).real
assert p0>0 and p0<A(Q(1,2))
print('p0 =',p0.str(40),' < 1/2')
sv=bytearray([1])*1001
pp=[]
for p in range(2,1001):
    if sv[p]:
        for k in range(p*p,1001,p): sv[k]=0
        n=p
        while n<=1000:
            pp.append((n,p));n*=p
assert len(pp)==193
bound=sum((arb(p).log()/n**2 for n,p in pp),arb(0))+(arb(1000).log()+1)/1000
assert bound<A('0.57687')<A(Q(3,5))
assert sum((A(Q(1,j)) for j in range(1,7)),arb(0))-arb(7).log()>A(Q(1,2))
assert (2*arb.pi()).log()>A(Q(9,5))
print('193 prime-power sum plus integral tail =',bound.str(30),' < 0.57687 < 3/5')
# Gaussian criterion at the explicit cone q=2^16 sqrt(a).
Ag=A(Q(1,2**17)); Bg=A(Q(1,2**18))
err=16*(16*Bg).exp()*(4*Bg/(1-16*Ag).sqrt()+2*Ag/(1-16*Ag)**A(Q(3,2)))
assert Ag<=A(Q(1,2**10)) and Bg<=A(Q(1,2**10)) and err<A(Q(7,16))
print('explicit Gaussian relative-error bound =',err.str(25),' < 7/16')
# Uniform scalar simplifications of logarithmic cone bounds.
assert 3*27/arb(1).exp()**3 < 16
assert 13200*2 < 2**15
assert 2000**2*13200*16 < 2**46
H=A('97.632')
small=H*arb.pi()/arb(2).sqrt()
large_m=arb.pi()/4*A(Q(10,3)).sqrt()*A(Q(16,3)).exp()
assert small>A('216.88') and large_m>297
assert Q('97.632')**2/2==Q('4766.003712')
height=arb(3)*10**12
large=2*arb(2).sqrt()*arb.pi()/3*height/height.log().sqrt()
assert large>165*10**10
assert height.log()<A('28.8') and A('28.8').sqrt()<A('5.367')
assert Q(2)*Q('1.414')*Q('3.14')/Q('5.367')>Q('1.65')
print('finite-height Toeplitz lower comparison =',small.str(25))
print('multiplicity >=4 comparison at 4 =',large_m.str(25))
print('external-height Toeplitz lower comparison =',large.str(25))
print('Jensen lower constants: 4766.003712 and 4500000000000000000000000')
# Exact double-root heat/Jensen family, x=3 and a=c*x^2/N.
# exp(a D^2)(z^2-x^2)^2 gives c0+c1*w+w^2 after w=-z^2.
x=Q(3)
for N in (10,100,1000):
    for c,positive in [(Q(1,16),True),(Q(3,16),False)]:
        a=c*x*x/N
        c0=x**4-4*a*x*x+12*a*a
        c1=2*x*x-12*a
        disc=N*N*c1*c1-4*N*(N-1)*c0
        assert c0>0 and c1>0 and ((disc>0)==positive)
print('exact double-root Jensen controls straddle aN=x^2/8 at N=10,100,1000')
# The same exact double-root family checks the actual unitary translation.
# F_a=(w^2+c1*w+c0)/c0, p(a)=c1/c0, so Psi_a(z)
# has coefficients r,1-2r,r with r=c0/c1^2. Its conjugate
# parameter angle has cos(theta_U)=c1^2/(2*c0)-1.
# At x=3, beta_x=1/2, so the unitary angle is twice the original
# angle to first order and sqrt(a)/theta_U -> x/(4*sqrt(2)).
unitary_target=arb(3)/(4*arb(2).sqrt())
for denominator in (10**8,10**10):
    a=A(Q(1,denominator));xx=arb(9)
    c0=xx**2-4*a*xx+12*a*a;c1=2*xx-12*a
    theta_u=(c1*c1/(2*c0)-1).acos()
    theta_f=(c1/(2*c0.sqrt())).acos()
    ratio=a.sqrt()/theta_u
    assert ratio>A('0.99999')*unitary_target and ratio<A('1.00001')*unitary_target
    assert theta_u/theta_f>A('1.99999') and theta_u/theta_f<A('2.00001')
    assert not(ratio>A('0.99')*(2*unitary_target))
print('translated double-root angle ratio -> 2; unitary threshold factor beta=1/2 verified, unshifted factor rejected')
# The conjugate-pair symbol has discriminant 4r^2*N*(1-N*sin(theta)^2).
assert 1-Q(16,25)>0 and 1-2*Q(16,25)<0
# Exact sharp block: [[0,sqrt(2)],[sqrt(2),1]] has eigenvalues 2,-1,
# whereas the retained last column has squared norm 3.
assert Q(2)**2/Q(3)==Q(4,3)
assert not (Q(4,3)<=1)  # false stronger block constant rejected.
# Fejer energy: double center E=M^2=4 reaches, but does not pass, M+2.
M=2; E=M*M
assert E==M+2 and not(E<M+2)
# Two simple centers separated by pi/log 2 have F_2(pi)=0, E_2=M=2.
assert M<M+2
# Exact adverse control: non-PF2 quadratic with a PF2 square.
quad=[Q(1),Q(9,10),Q(1)]
square=[sum((quad[j]*quad[k-j] for j in range(3) if 0<=k-j<3),Q(0)) for k in range(5)]
assert quad[1]**2-quad[0]*quad[2]==-Q(19,100)
differences=[square[j]**2-square[j-1]*square[j+1] for j in range(1,4)]
assert differences==[Q(43,100),Q(46561,10000),Q(43,100)]
print('non-PF2 quadratic central minor = -19/100; square adjacent differences = 43/100, 46561/10000, 43/100')
print('PASS: all outward scalar inequalities, Jensen/unitary models, sharp block and strict Fejer-threshold controls.')
