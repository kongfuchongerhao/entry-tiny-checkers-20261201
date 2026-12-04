import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
G=10000
M=99999
class A(Exception):pass
S=[((i%4)*2+(i//4)%2,i//4) for i in range(32)]
def I(f,r):
 return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
N=[]
for i in range(32):
 f,r=S[i];t=[]
 for a,b in((1,1),(-1,1),(1,-1),(-1,-1)):
  j=I(f+a,r+b);l=I(f+2*a,r+2*b)
  if j>=0:t.append((j,l,b))
 N.append(t)
C=0
def J(b,i,p,s,y,c,o):
 w=1 if s=='b' else -1;e='wW' if s=='b' else 'bB';k=p.isupper();v=0
 for j,l,d in N[i]:
  if l>=0 and (k or d==w) and b[j] in e and b[l]=='.':
   v=1;n=b[:];n[i]='.';n[j]='.';n[l]=p;u=S[l][1]
   if not k and u==(7 if s=='b' else 0):o.append((y+(l,),c+(j,)))
   else:J(n,l,p,s,y+(l,),c+(j,),o)
 if not v and c:o.append((y,c))
def D(b,s):
 c=[]
 for i,p in enumerate(b):
  if p.lower()==s:J(b,i,p,s,(i,),(),c)
 if c:return c
 w=1 if s=='b' else -1;o=[]
 for i,p in enumerate(b):
  if p.lower()==s:
   for j,l,d in N[i]:
    if (p.isupper() or d==w) and b[j]=='.':o.append(((i,j),()))
 return o
def Y(b,m):
 n=b[:];n[m[0][0]]='.'
 for c in m[1]:n[c]='.'
 e=m[0][-1];q=b[m[0][0]]
 if q.islower() and S[e][1]==(7 if q=='b' else 0):q=q.upper()
 n[e]=q;return n
def V(b):
 t=0
 for i,p in enumerate(b):
  if p=='.':continue
  f,r=S[i];c=4 if 2<=f<=5 else 0
  if p=='b':t+=100+6*r+c
  elif p=='w':t-=100+6*(7-r)+c
  elif p=='B':t+=180+c
  else:t-=180+c
 return t
def O(s):return 'w' if s=='b' else 'b'
def R(b,s,d,a,z,q):
 global C;C+=1
 if C>G:raise A
 m=D(b,s)
 if not m:return -M
 if d<=0:
  if q<=0 or not any(x[1] for x in m):return V(b) if s=='b' else -V(b)
  m=[x for x in m if x[1]]
 m=sorted(m,key=lambda x:-len(x[1]))
 u=-M
 for x in m:
  v=-R(Y(b,x),O(s),d-1,-z,-a,q-1)
  if v>u:u=v;w=x
  if u>a:a=u
  if a>=z:break
 return u
def T(b,s,d):
 m=sorted(D(b,s),key=lambda x:-len(x[1]));a=-M;w=m[0]
 for x in m:
  v=-R(Y(b,x),O(s),d-1,-M,-a,10)
  if v>a:a=v;w=x
 return w
def B(b,s):
 global C
 m=D(b,s)
 if len(m)==1:return m[0]
 w=m[0]
 for d in range(1,10):
  C=0
  try:w=T(b,s,d)
  except A:break
 return w
def P(p,y):
 q=urllib.request.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def H(i):
 f,r=S[i];return F[f]+str(r+1)
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=list(g["position"].split()[0]);s=g["position"].split()[1];m=B(b,s)
  v="".join(H(i) for i in m[0])
  if v not in g["legal_moves"]:v=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":v})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
