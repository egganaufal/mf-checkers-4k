import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("x")
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except E.HTTPError as e:sys.exit(p+str(e.code))
def I(a,b):return a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1
S=[];J=[];A=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];j=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+d,f+e;s.append(I(a,b));a+=d;b+=e;j.append(I(a,b))
 S.append(s);J.append(j);A.append("abcdefgh"[f]+str(r+1))
MP=[0]*32;KP=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 v=[0,4,8,13,19,26,34,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if f==0 or f==7:v-=2
 if r==0:v+=10 if f in(2,6) else 5 if f==4 else 4
 MP[i]=v
 c=min(f,7-f)+min(r,7-r);KP[i]=2*c-3
CR=[4026531840,15];DS=[(0,1),(2,3)]
def V(b,w,k,s):
 v=0;m=b
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  v+=260+KP[i] if k>>i&1 else 100+MP[i]
 m=w
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  v-=260+KP[31-i] if k>>i&1 else 100+MP[31-i]
 p=(b|w).bit_count();v+=v*(24-p)//96
 return v if s==0 else -v
def G(b,w,k,s):
 u,t=(b,w)if s==0 else(w,b);o=b|w;M=[]
 m=u
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  Jp(i,i,k>>i&1,s,o^1<<i,t,0,(i,),M)
 if M:return M
 m=u
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  for d in[0,1,2,3]if k>>i&1 else DS[s]:
   y=S[i][d]
   if y>=0 and not o>>y&1:M.append((i,y,0,(i,y)))
 return M
def Jp(a,i,g,s,o,t,c,p,M):
 f=0
 for d in[0,1,2,3]if g else DS[s]:
  y=J[i][d]
  if y<0 or o>>y&1:continue
  z=S[i][d]
  if not t>>z&1:continue
  f=1;e=c|1<<z
  if not g and CR[s]>>y&1:M.append((a,y,e,p+(y,)))
  else:Jp(a,y,g,s,o^1<<z,t^1<<z,e,p+(y,),M)
 if not f and c:M.append((a,i,c,p))
def Ap(b,w,k,s,m):
 a,t,c,_=m
 if s:w^=1<<a|1<<t;b&=~c
 else:b^=1<<a|1<<t;w&=~c
 if k>>a&1:k^=1<<a|1<<t
 elif CR[s]>>t&1:k|=1<<t
 return b,w,k&~c
T={};N=[0];L=12000;KL=[0]*256
class Ab(Exception):pass
def K(m,k,s,e,p):
 v=m[2].bit_count()*100
 if m[2]&k:v+=150
 if CR[s]>>m[1]&1 and not k>>m[0]&1:v+=60
 if KL[p]==m[0]|m[1]<<5:v+=80
 if e and m[0]==e[3]&31 and m[1]==e[3]>>5:v+=10000
 return -v
def Sr(b,w,k,s,d,a,be,q,p):
 N[0]+=1
 if N[0]>L:raise Ab
 if q>=40:return 0
 y=b|w<<32|k<<64|s<<96
 e=T.get(y)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 M=G(b,w,k,s)
 if not M:return -99999+p
 if d<=0:return Q(b,w,k,s,a,be,q,p)
 M.sort(key=lambda m:K(m,k,s,e,p))
 ao=a;bs=-10**9;bm=-1
 for m in M:
  x,y2,z=Ap(b,w,k,s,m)
  v=-Sr(x,y2,z,1-s,d-1,-be,-a,0 if m[2] else q+1,p+1)
  if v>bs:bs=v;bm=m[0]|m[1]<<5
  if v>=be:KL[p]=m[0]|m[1]<<5;T[y]=(d,1,v,bm);return v
  if v>a:a=v
 T[y]=(d,0 if bs>ao else 2,bs,bm)
 return bs
def Q(b,w,k,s,a,be,q,p):
 N[0]+=1
 if N[0]>L:raise Ab
 if q>=40:return 0
 M=G(b,w,k,s)
 if not M:return -99999+p
 st=V(b,w,k,s)
 if st>=be:return be
 if st>a:a=st
 C=[m for m in M if m[2]]
 C.sort(key=lambda m:-(m[2].bit_count()*100+(m[2]&k).bit_count()*150))
 for m in C:
  x,y,z=Ap(b,w,k,s,m)
  v=-Q(x,y,z,1-s,-be,-a,0,p+1)
  if v>=be:return v
  if v>a:a=v
 return a
def Rt(b,w,k,s,q):
 M=G(b,w,k,s)
 if len(M)==1:return M[0]
 N[0]=0;T.clear();d=1;best=M[0]
 while d<65:
  try:
   bs=-10**9;nb=None
   for m in M:
    x,y,z=Ap(b,w,k,s,m)
    v=-Sr(x,y,z,1-s,d-1,-10**6,10**6,0 if m[2] else q+1,1)
    if v>bs:bs=v;nb=m
   best=nb;M.remove(nb);M.insert(0,nb);d+=1
  except Ab:break
 return best
def Ps(p):
 f=p.split();t=f[0];b=w=k=0
 for i,c in enumerate(t):
  if c=='.':continue
  m=1<<i
  if c in 'bB':b|=m
  else:w|=m
  if c.isupper():k|=m
 return b,w,k,0 if f[1]=='b' else 1,int(f[2])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=Ps(g["position"])
  try:m=Rt(b,w,k,s,q)
  except Exception:m=G(b,w,k,s)[0]
  mv=''.join(A[i] for i in m[3])
  if mv not in g["legal_moves"]:
   print("?",mv,file=sys.stderr);mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
