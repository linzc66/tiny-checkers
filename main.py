import json,os,sys,http.client as C
M=1e5
R=[i>>2 for i in range(32)]
F=[i%4*2+i//4%2 for i in range(32)]
A=[-1]*128;J=[-1]*128
D=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 for d,(a,b) in enumerate(D):
  r,f=R[q]+a,F[q]+b
  if 0<=r<8 and 0<=f<8:A[q*4+d]=r*4+(f>>1)
  r,f=R[q]+2*a,F[q]+2*b
  if 0<=r<8 and 0<=f<8:J[q*4+d]=r*4+(f>>1)
V=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
U=(0,1,2,3,3,2,1,0)
W=(15<<28,15)
E=(0,1,2,3)
def I(x):
 while x:yield (x&-x).bit_length()-1;x&=x-1
def p(s):
 s=s.split();B=X=K=0
 for i,c in enumerate(s[0]):
  if c>'.':
   b=1<<i
   if c in 'bB':B|=b
   else:X|=b
   if c<'a':K|=b
 return B,X,K,s[1]=='w',int(s[2])
def g(B,X,K,s,H=0):
 u=B if s==0 else X;t=X if s==0 else B;o=B|X;m=[];c=[];d=(2*s,2*s+1);pp=[];ph=[]
 def a(f,q,w,v):
  x=f|q<<5|w<<10
  if (x,v) in zip(m,c):return
  m.append(x);c.append(v)
  if H:pp.append(tuple(ph))
 def j(f,q,k,o,t,v):
  y=0
  for e in(E if k else d):
   l=J[q*4+e]
   if l<0 or o>>l&1:continue
   z=A[q*4+e]
   if not t>>z&1:continue
   y=1;w=v|1<<z;ph.append(l)
   if not k and W[s]>>l&1:a(f,l,1,w)
   else:j(f,l,k,o&~(1<<z),t&~(1<<z),w)
   ph.pop()
  if not y and v:a(f,q,0,v)
 for q in I(u):ph.append(q);j(q,q,K>>q&1,o^(1<<q),t,0);ph.pop()
 if m:return m,c,pp
 for q in I(u):
  k=K>>q&1
  for e in(E if k else d):
   w=A[q*4+e]
   if w>=0 and not o>>w&1:
    m.append(q|w<<5|((0 if k else W[s]>>w&1)<<10));c.append(0)
    if H:pp.append((q,w))
 return m,c,pp
def v(B,X,K,s):
 a=b=0
 for m,e in((B,1),(X,-1)):
  while m:
   y=m&-m;q=y.bit_length()-1;m^=y;z=q if e>0 else 31-q
   if K>>q&1:a+=e*175;b+=e*(3*(U[F[z]]+U[R[z]])-6)
   else:a+=e*100;b+=e*V[z]
 n=(B|X).bit_count();r=a+b+a*(24-n)//96
 return r if s==0 else -r
def mk(B,X,K,s,x,y):
 f=x&31;t=(x>>5)&31
 if s==0:NB=(B^(1<<f))|(1<<t);NW=X&~y
 else:NW=(X^(1<<f))|(1<<t);NB=B&~y
 NK=K&~y
 if K>>f&1:NK=(NK^(1<<f))|(1<<t)
 elif(x>>10)&1:NK|=1<<t
 return NB,NW,NK
T={};ND=[0];LM=[6e3];AB=[0];RP=[0]
def S(B,X,K,s,q,d,a,b,p,e=10):
 ND[0]+=1
 if LM[0] and ND[0]>=LM[0]:AB[0]=1;return 0
 if q>=40:return 0
 z=RP[0]+p
 if z>=400:return 0
 k=(B,X,K,s,q)
 t=T.get(k);u=-1;w=0
 if t:
  u,w=t[3],t[4]
  if t[0]>=d:
   r=t[2];r+=-p if r>M-200 else p if r<-M+200 else 0
   if t[1]==1 or(t[1]==2 and r>=b)or(t[1]==3 and r<=a):return r
 m,c,_=g(B,X,K,s)
 if not m:return -M+p
 y=c[0]!=0
 if d<=0 and(not y or e<=0):return v(B,X,K,s)
 if d<0:d=0
 K2=[1<<30 if x==u and y==w else(1<<29)+(y.bit_count()*4+(y&K).bit_count())*2+((x>>10)&1) if y else 1<<28 if x>>10&1 else 0 for x,y in zip(m,c)]
 o=sorted(range(len(m)),key=lambda i:-K2[i])
 a0=a;be=-M-1;bm,bc=m[0],c[0]
 for j,i in enumerate(o):
  x,y2=m[i],c[i]
  NB,NW,NK=mk(B,X,K,s,x,y2)
  nq=0 if y2 else q+1
  e2=e-1 if d<=0 else e
  r=-S(NB,NW,NK,1-s,nq,d-1,-b,-a,p+1,e2) if j==0 else -S(NB,NW,NK,1-s,nq,d-1,-a-1,-a,p+1,e2)
  if j and a<r<b:r=-S(NB,NW,NK,1-s,nq,d-1,-b,-a,p+1,e2)
  if AB[0]:return 0
  if r>be:be,bm,bc=r,x,y2
  if r>a:a=r
  if a>=b:
   break
 fl=3 if be<=a0 else 2 if be>=b else 1
 r=be;r+=-p if r>M-200 else p if r<-M+200 else 0
 if len(T)>5e5:T.clear()
 T[k]=(d,fl,r,bm,bc)
 return be
def r(B,X,K,s,q,pl):
 RP[0]=pl;m,c,pp=g(B,X,K,s,1)
 if len(m)==1:return m[0],c[0],0,pp[0]
 o=[(x,y,0,z) for x,y,z in zip(m,c,pp)];be=o[0]
 for d in range(1,65):
  ND[0]=0;AB[0]=0;LM[0]=0 if d==1 else 6e3
  a=-M-1;no=[]
  for x,y,_,pa in o:
   NB,NW,NK=mk(B,X,K,s,x,y)
   z=-S(NB,NW,NK,1-s,0 if y else q+1,d-1,-M-1,-a,1)
   if AB[0]:break
   no.append((x,y,z,pa))
   if z>a:a=z
  if AB[0]:break
  no.sort(key=lambda z:-z[2]);o=no;be=o[0]
  if be[2]>=M-200:break
 return be
N=C.HTTPConnection(os.environ['MAKEFUN_ENV_URL'][7:])
def P(a,b):
 N.request('POST',a,json.dumps(b))
 w=N.getresponse()
 if w.status>=400:sys.exit(w.status)
 return json.loads(w.read())
while 1:
 G=P('/game',{})
 if G['status']=='done':break
 while G['status']=='your_move':
  B,X,K,s,q=p(G['position']);L=G['legal_moves']
  x,y,_,pa=r(B,X,K,s,q,G['plies'])
  mv=''.join('abcdefgh'[F[z]]+str(R[z]+1) for z in pa)
  if mv not in L:mv=L[0]
  G=P('/move',{'game':G['game'],'move':mv})
