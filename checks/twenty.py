"""A simultaneous obstruction for all cosine envelopes at the fixed half tilt."""
from fractions import Fraction as F
from math import comb, lcm, factorial

from three_answers import PRICES21


if not __debug__:
    raise SystemExit("Enable assertions")

PARAMETERS = [[F(x, 10**8) for x in row] for row in PRICES21]


def require(value, reason):
    if not value:
        raise AssertionError(reason)


def exp_interval(x):
    assert 0 <= x <= 3
    values = [x**i/factorial(i) for i in range(33)]
    lo = sum(values)
    return lo, lo+values[-1]


N = 10**6
Q = 10**8
ETA = {2:159326, 3:203127, 4:280526, 5:209359, 6:118390, 7:29272}
HELP = {20:390, 21:33209, 22:26299, 23:12611, 35:884, 36:2684, 38:13292,
        39:8113, 40:12898, 55:3130, 56:23714, 57:11529, 58:47788, 59:20612,
        60:43920, 62:33729, 63:7002, 64:53022, 65:42302, 66:74503, 67:55401,
        68:39362, 69:18454, 73:8124, 74:3407, 75:13513}
# Each list consists of (multiplicity / 2, 50*z, smaller-side reciprocal w).
LISTS = [(471180,[(9,2,F('2.08')),(1,64,F('1.30'))]),
         (64800, [(10,13,F('1.90'))])]


def cosine(j):
    """Power coefficients of T_j(2u-1) by the real part of (sqrt(u)+i sqrt(1-u))^(2j)."""
    p = [0]*(j+1)
    for k in range(j+1):
        for s in range(j-k+1):
            p[k+s] += (-1)**(j-k+s)*comb(2*j,2*k)*comb(j-k,s)
    return p


def product(p,q):
    ans = [0]*(len(p)+len(q)-1)
    for j,a in enumerate(p):
        for k,b in enumerate(q):
            ans[j+k] += a*b
    return ans


def add(p,q,multiplier):
    require(len(p)>=len(q),'degree')
    for j,b in enumerate(q):
        p[j] += b*multiplier


def bernstein(poly):
    """Check strict positivity on [0,1], retaining a common integer denominator."""
    n = len(poly)-1
    den = lcm(*(comb(n,j) for j in range(n+1)))
    scaled = [p*(den//comb(n,j)) for j,p in enumerate(poly)]
    row = [sum(scaled[j]*comb(i,j) for j in range(i+1)) for i in range(n+1)]
    for k in (0,1,2,3,4):
        direct = sum(a*k**j*4**(n-j) for j,a in enumerate(poly))
        via = sum(a*comb(n,j)*k**j*(4-k)**(n-j) for j,a in enumerate(row))
        require(direct*den==via,'Bernstein conversion')
    todo = [(row,0)]
    count = 0
    while todo:
        row,depth = todo.pop()
        if min(row)>0:
            count += 1
            continue
        require(depth<24,('failed positivity',min(row)))
        left,right = [],[]
        for shift in range(n,-1,-1):
            left.append(row[0]<<shift)
            right.append(row[-1]<<shift)
            row = [a+b for a,b in zip(row,row[1:])]
        todo.extend(((left,depth+1),(right[::-1],depth+1)))
    return count


def square_price(index,w,params):
    t_lo,t_hi = exp_interval(F(index,50))
    q = 1/w
    y = [-a for a in params[-2:0:-1]]+[F(0)]+params[1:-1]
    j = min(19,int(20*q))
    d = y[j]+(20*q-j)*(y[j+1]-y[j])
    W = 1+params[0]*(t_hi*t_hi*w-3)+w*d
    require(W>0,'price')
    return 10*W**2/((1+t_lo)**2*w)


def main():
    require(sum(ETA.values())==N and min(*ETA.values(),*HELP.values())>0,'weights')
    require(cosine(0)==[1] and cosine(1)==[-1,2] and cosine(2)==[1,-8,8],'basis')
    costs = [0,0]
    gap = [0]*131
    for mass,path in LISTS:
        require(mass>0 and sum(j for j,_,_ in path)==10,'list')
        kernel = [1]
        prices = [1,1]
        for j,index,w in path:
            lo,_ = exp_interval(F(index,50))
            # H^2 = 1 - c(1-cos(index*s)), s = theta/25.
            c = -(-2*lo*Q//(1+lo)**2)
            require(0<c<=Q//2,'angular factor')
            factor = [b*c for b in cosine(index)]
            factor[0] += Q-c
            for _ in range(j):
                kernel = product(kernel,factor)
            for h,p in enumerate(PARAMETERS):
                prices[h] *= square_price(index,w,p)**j
        add(gap,kernel,3*mass)
        for h in range(2):
            costs[h] += mass*prices[h]/N
    require(max(costs)<1,'both price budgets')
    print('Price sums bounded above in millionths',[-(-v*N//1) for v in costs])

    # Scale of gap is N*Q^10. For sech use a lower approximation and
    # pay the uniform absolute error using |cos| <= 1.
    objective = 0
    for j,mass in ETA.items():
        x = F(j,25)
        lo,hi = exp_interval(x/2)
        sech = int(Q*2*hi/(1+hi*hi))
        require(Q*2*lo/(1+lo*lo)<=sech+2,'sech interval')
        add(gap,cosine(j),-mass*sech*Q**9)
        gap[0] -= 2*mass*Q**9
        objective += F(mass,N)*x*(hi*hi-1)/(hi*hi+1)
    for j,mass in HELP.items():
        add(gap,cosine(j),-mass*Q**10)
    require(objective<F('.014261') and F(5,2)**6>3**5*exp_interval(F('.000780')*6)[1],
            'strict separation')
    print('Scalar obstruction upper bound in millionths',-(-objective*N//1))
    print('Polynomial degree',len(gap)-1,'accepted Bernstein intervals',bernstein(gap))


if __name__=='__main__':
    main()
