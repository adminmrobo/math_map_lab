"""수학 지도 페이지의 숫자 검산: python3 code/check_numbers.py"""
def primes_upto(n):
    s=[True]*(n+1);s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i):s[j]=False
    return sum(s)
assert primes_upto(100)==25 and primes_upto(1000)==168
f=lambda x:(x-3)**2+1; g=lambda x:2*(x-3)
x=0.0; assert f(x)==10 and g(x)==-6
x1=x-0.25*g(x); assert x1==1.5 and f(x1)==3.25
x2=x1-0.25*g(x1); assert x2==2.25 and f(x2)==1.5625
# 보폭 1.0은 0 ↔ 6 왕복, 1.1은 멀어짐(거리 배율 |1-2a|)
x=0.0; xs=[x]
for _ in range(4): x=x-1.0*g(x); xs.append(x)
assert xs==[0,6,0,6,0]
assert abs(abs(1-2*1.1)-1.2)<1e-12
E=[('logic','alg'),('logic','dis'),('alg','num'),('alg','geo'),('alg','dis'),('num','ana'),('num','dis'),('geo','ana'),('geo','prob'),('ana','prob'),('dis','prob'),('opt','ana'),('opt','alg'),('opt','prob'),('opt','dis'),('opt','geo')]
from collections import Counter
d=Counter(a for e in E for a in e)
assert len(E)==16 and d['alg']==d['dis']==d['opt']==5 and d['logic']==2
print('primes 25/168, steps 10→3.25→1.5625, edges 16, degrees',dict(d),'— 모두 일치')
# ② 좌표: (0.6, 0.8)은 원 위, (1, 1)은 바깥
assert abs(0.6**2+0.8**2-1)<1e-12 and 1**2+1**2==2
print('좌표 검산 일치')
