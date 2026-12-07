import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
F="abcdefgh"
def P(p,b):
 try:
  r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
def R(s):return s//4,(s%4)*2+(s//4)%2
def Q(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
U=[];J=[]
for s in range(32):
 r,f=R(s);a=[];b=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  t=Q(r+d,f+e)
  if t>=0:a.append((t,d))
  m=Q(r+d,f+e);t=Q(r+2*d,f+2*e)
  if m>=0 and t>=0:b.append((m,t,d))
 U.append(a);J.append(b)
def C(b,s,d):
 p=b[s];o=[]
 for m,t,r in J[s]:
  if b[t]or((d==1 and b[m]not in(3,4))or(d==3 and b[m]not in(1,2)))or(p==1 and r<0)or(p==3 and r>0):continue
  c=b[:];c[t]=c[s];c[s]=0;c[m]=0;v=t//4
  if(p==1 and v==7)or(p==3 and v==0):
   c[t]=2 if p==1 else 4;o.append([s,t])
  else:
   z=C(c,t,d)
   if z:
    for q in z:o.append([s]+q)
   else:o.append([s,t])
 return o
def G(b,d):
 c=[];e=[]
 for s in range(32):
  p=b[s]
  if(d==1 and p not in(1,2))or(d==3 and p not in(3,4)):continue
  for m,t,r in J[s]:
   if b[t]==0 and((d==1 and b[m]in(3,4))or(d==3 and b[m]in(1,2)))and not(p==1 and r<0)and not(p==3 and r>0):
    c.extend(C(b,s,d));break
  else:
   for t,r in U[s]:
    if b[t]==0 and not(p==1 and r<0)and not(p==3 and r>0):e.append([s,t])
 return c or e
def A(b,m):
 c=b[:];p=c[m[0]]
 for a,d in zip(m,m[1:]):
  x,y=R(a);v,w=R(d)
  if abs(v-x)==2:c[Q((x+v)//2,(y+w)//2)]=0
  c[d]=c[a];c[a]=0
 if p==1 and d//4==7:c[d]=2
 elif p==3 and d//4==0:c[d]=4
 return c
M="00000101102002131324243535464650"
K="01101221123223322332123212210110"
def V(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+int(M[i])
  elif p==2:s+=275+int(K[i])
  elif p==3:s-=100+int(M[31-i])
  elif p==4:s-=275+int(K[31-i])
 for i in range(4):
  if b[i]==1:s+=6
  if b[28+i]==3:s-=6
 return s
T=100000
N=0;L=20000;D={}
class X(Exception):pass
def O(b,m,d,t):
 if t and t in m:m=[t]+[x for x in m if x!=t]
 def k(v):
  z=0
  if len(v)>2 or abs(v[1]//4-v[0]//4)==2:z+=100*(len(v)-1)
  p=b[v[0]]
  if(p==1 and v[-1]//4==7)or(p==3 and v[-1]//4==0):z+=50
  return -z
 m.sort(key=k);return m
def H(b,d,a,e,p,n):
 global N
 N+=1
 if N>L:raise X
 if n>=40:return 0
 z=V(b)*(1 if d==1 else -1)
 if z>=e:return e
 if z>a:a=z
 if p>12:return a
 m=G(b,d);c=[v for v in m if abs(v[1]//4-v[0]//4)==2]
 if not c:return a
 for v in O(b,c,d,None):
  w=-H(A(b,v),3 if d==1 else 1,-e,-a,p+1,0)
  if w>a:a=w
  if a>=e:break
 return a
def S(b,d,h,a,e,p,n):
 global N
 N+=1
 if N>L:raise X
 if n>=40:return 0
 m=G(b,d)
 if not m:return -T+p
 if h<=0:return H(b,d,a,e,0,n)
 k=(bytes(b),d,h);t=D.get(k);y=None
 if t:
  y=t[3]
  if t[0]>=h:
   if t[1]==0:return t[2]
   if t[1]==1 and t[2]>=e:return t[2]
   if t[1]==2 and t[2]<=a:return t[2]
 v=-T;w=None;o=a
 for q in O(b,m,d,y):
  z=0 if abs(q[1]//4-q[0]//4)==2 else n+1
  x=-S(A(b,q),3 if d==1 else 1,h-1,-e,-a,p+1,z)
  if x>v:v=x;w=q
  if v>a:a=v
  if a>=e:break
 D[k]=(h,2 if v<=o else 1 if v>=e else 0,v,w)
 return v
def B(b,d,n=0):
 global N
 N=0;D.clear();m=G(b,d)
 if len(m)==1:return m[0]
 z=m[0]
 try:
  for h in range(2,30):
   w=None;v=-T;a=-T
   for q in O(b,m,d,None):
    x=0 if abs(q[1]//4-q[0]//4)==2 else n+1
    y=-S(A(b,q),3 if d==1 else 1,h-1,-T,-a,1,x)
    if y>v:v=y;w=q
    if v>a:a=v
   z=w
 except X:pass
 return z
def W(s):
 r,f=R(s);return F[f]+str(r+1)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[{".":0,"b":1,"B":2,"w":3,"W":4}[c] for c in t[0]];d=1 if t[1]=="b" else 3
  g=P("/move",{"game":g["game"],"move":"".join(W(s) for s in B(b,d,int(t[2])))})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
