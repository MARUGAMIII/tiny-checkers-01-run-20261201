import json as J,os as O,sys as Y,http.client as H
from urllib.parse import urlparse as U
u=U(O.environ['MAKEFUN_ENV_URL'])
C=H.HTTPConnection(u.hostname,u.port or 80,timeout=30)
N=0;T={};K=[0]*512;R=[0]*2048
A=[0]*32;M=[0]*32;P=[0]*32;Q=[0]*32
JT=[[[] for _ in range(32)] for _ in range(5)]
ST=[[[] for _ in range(32)] for _ in range(5)]
for s in range(32):
 r=s//4;f=s%4*2+(r&1);A[s]=chr(97+f)+str(r+1);M[s]=(7-r)*4+f//2
 m=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else(4 if f==4 else 0)
 P[s]=m;Q[s]=3*(min(f,7-f)+min(r,7-r))-6
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+d,f+e
  if 0<=x<8 and 0<=y<8:
   t=x*4+y//2;(ST[1] if d==1 else ST[3])[s].append(t);ST[2][s].append(t);ST[4][s].append(t)
  x,y=r+2*d,f+2*e
  if 0<=x<8 and 0<=y<8:
   t=x*4+y//2;z=(r+d)*4+(f+e)//2;(JT[1] if d==1 else JT[3])[s].append((z,t));JT[2][s].append((z,t));JT[4][s].append((z,t))
for p in range(5):JT[p]=tuple(tuple(x) for x in JT[p]);ST[p]=tuple(tuple(x) for x in ST[p])
G=175;V=(0,100,G,100,G);E=100000;F=10**9;L=20000
class X(Exception):pass
def D(b,s,p,a,t,o):
 f=0
 for m,l in JT[p][s]:
  q=b[m]
  if q and(q-1)//2!=(p-1)//2 and b[l]==0:
   f=1;b[s]=0;b[m]=0;b[l]=p
   if p==1 and l>27 or p==3 and l<4:
    b[l]=p+1;o.append((a+(l,),t+(m,)));b[l]=p
   else:D(b,l,p,a+(l,),t+(m,),o)
   b[s]=p;b[m]=q;b[l]=0
 if not f and t:o.append((a,t))
def g(b,w):
 o=[];z=[]
 for s in range(32):
  p=b[s]
  if p and(p-1)//2==w:
   D(b,s,p,(s,),(),o)
   if not o:
    for l in ST[p][s]:
     if b[l]==0:z.append(((s,l),()))
 return o if o else z
def v(b,w):
 a=c=d=0
 for i,p in enumerate(b):
  if p==1:a+=100;c+=P[i];d+=1
  elif p==2:a+=G;c+=Q[i];d+=1
  elif p==3:a-=100;c-=P[M[i]];d+=1
  elif p==4:a-=G;c-=Q[M[i]];d+=1
 t=a+c+int(a*(24-d)/96)
 return t if w<1 else -t
def o(b,m,y,t):
 def k(x):
  a,e=x;s=0
  if t is not None and x==t:s+=1000000
  for n in e:s+=10*V[b[n]]
  p=b[a[0]]
  if p==1 and a[-1]>27 or p==3 and a[-1]<4:s+=500
  j=a[0]*32+a[-1]
  if K[y*2]==j:s+=400
  elif K[y*2+1]==j:s+=300
  return -s-R[j]
 m.sort(key=k);return m
def a(b,m):
 p,t=m;q=b[p[0]];z=[b[x] for x in t];b[p[0]]=0
 for x in t:b[x]=0
 w=q==1 and p[-1]>27 or q==3 and p[-1]<4
 b[p[-1]]=q+1 if w else q
 return q,z,w
def e(b,m,q,z,w):
 p,t=m;b[p[-1]]=0
 for x,y in zip(t,z):b[x]=y
 b[p[0]]=q
def s(b,w,d,a1,b1,y,q):
 global N
 N+=1
 if N>L:raise X()
 if q>=40:return 0
 m=g(b,w)
 if not m:return -E+y
 c=len(m[0][1])>0
 if d<=0 and not c:return v(b,w)
 if y>=120:return v(b,w)
 k=(bytes(b),w);n=T.get(k);t=None
 if n is not None and n[0]>=d:
  z,f=n[1],n[2]
  if abs(z)<E-200:
   if f==0:return z
   if f==1 and z>=b1:return z
   if f==2 and z<=a1:return z
  t=n[3]
 if d>0:o(b,m,y,t)
 h=-F;u=m[0];a0=a1
 for x in m:
  q2,z2,w2=a(b,x);r=-s(b,1-w,d-1,-b1,-a1,y+1,0 if x[1] else q+1);e(b,x,q2,z2,w2)
  if r>h:h=r;u=x
  if r>a1:a1=r
  if a1>=b1:
   if not x[1] and not w2:
    j=x[0][0]*32+x[0][-1]
    if K[y*2]!=j:K[y*2+1]=K[y*2];K[y*2]=j
    R[j]+=d*d+1
   break
 T[k]=(d,h,0 if h>a0 and h<b1 else(1 if h>=b1 else 2),u)
 return h
def W(b,w,q):
 global N
 m=g(b,w)
 if len(m)==1:return m[0]
 N=0;T.clear();h=m[0];d=[(x,0) for x in m]
 try:
  for z in range(1,15):
   a1=-F
   for i,(x,_) in enumerate(d):
    q2,z2,w2=a(b,x);r=-s(b,1-w,z-1,-F,-a1,1,0 if x[1] else q+1);e(b,x,q2,z2,w2);d[i]=(x,r)
    if r>a1:a1=r
   d.sort(key=lambda x:-x[1]);h=d[0][0]
   if d[0][1]>=E-200:break
 except X:pass
 return h
def r(p):
 a=p.split();c={'.':0,'b':1,'B':2,'w':3,'W':4};return [c[x] for x in a[0]],0 if a[1]=='b' else 1,int(a[2])
def P2(p,y):
 global C
 d=J.dumps(y).encode()
 for _ in range(2):
  try:
   C.request('POST',p,body=d,headers={'content-type':'application/json'});return J.loads(C.getresponse().read())
  except Exception:C=H.HTTPConnection(u.hostname,u.port or 80,timeout=30)
 Y.exit(1)
while 1:
 G2=P2('/game',{})
 if G2['status']=='done':break
 while G2['status']=='your_move':
  b,w,q=r(G2['position']);G2=P2('/move',{'game':G2['game'],'move':''.join(A[x] for x in W(b,w,q)[0])})
