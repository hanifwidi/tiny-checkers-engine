import http.client as C,json as J,os
A=4**16-1;a=0xE0E0E0E;b=a*8;c=7368816;d=a-14;M=10**5;Y=99e3;Q=65535;I=int.bit_count;R=range
P,K=[],[]
for s in R(32):r=s>>2;f=s%4*2+r%2;m=min(f,7-f);n=min(r,7-r);P+=b"00125:B0"[r]-48+(m>1)*(0,0,4,7)[n]-(m<1)*2,;K+=(m+n)*5-10-6*(s%31<1),
o,p,q,r,u,v=[t for w in(P,P[::-1],K)for j in(0,16)for t in([512],)if[t.extend([y+x+Q+1 for y in t])for x in w[j:j+16]]]
B=[I(i&10)*18+sum((i&m==m)*(w-48)for m,w in zip(b"\n&\x0e\4\1",b"T><:6"))for i in R(256)]
W=[B[int(f"{i:08b}"[::-1],2)]for i in R(256)]
F=lambda x:x<<4|(x&a)<<3|(x&c)<<5
D=lambda x:x>>4|(x&b)>>3|(x&d)>>5
def G(u,v,k,s,j,c):
 o=[];J=7829367
 while j:
  f=j&-j;j^=f;K=k&f>0;q=[(f,(u|v)^f,v,0)]
  while q:
   a,x,y,p=q.pop();z=0;e=a&A//17>0
   for m,t,l in((J,a<<5-e,a<<9),(J*2,a<<4-e,a<<7))*(K or s<1)+((J<<8,a>>3+e,a>>7),(J<<9,a>>4+e,a>>9))*(s or K):
    if a&m and y&t and not x&l:
     z=1
     if l&c>0==K:o+=(f,l,p|t),
     else:q+=(l,x^t,y^t,p|t),
   if p>0==z:o+=(f,a,p),
 return dict.fromkeys(o)
def V(x,y,k,s,z,e):
 if s:x,y=y,x
 E,K=x&k,y&k;m,n=x^E,y^K;X=u[E&Q]+v[E>>16];Z=u[K&Q]+v[K>>16];f,g=X>>16,Z>>16;h=(X&Q)-(Z&Q)
 X=o[m&Q]+p[m>>16];Z=q[n&Q]+r[n>>16];j,l=X>>16,Z>>16;t=24-j-l-f-g;P=(j-l)*100+(f-g)*(140+t//2)
 w=P+P*t//72+(X&Q)-(Z&Q)+h+(l>0)*B[m&255]-(j>0)*W[n>>24]+(I((F(x)|D(E))&e)-I((D(y)|F(K))&e))*3
 if m>>20:w+=I(D(e)&m&15<<24)*14+(y<1<<24)*I(m>>20&15)*18
 if n&4095:w-=I(F(e)&n&240)*14+(x&255<1)*I(n>>8&15)*18
 if t>15 and P:
  U,T,E,g=((x,E,K,-1),(y,K,E,1))[P>0]
  if E:X=F(U)|D(U);w+=g*(I(U&0x81818181)*8-I(T&285212808)*14+I(E&(F(X)|D(X)))*16)
 return(w*(40-z)//24 if z>15 else w)*(1-2*s)
def S(u,v,k,s,n,O,P,p,q):
 global N;N+=1
 if N>L:raise EOFError
 if q>39 or p>59:return 0
 C=15<<28-28*s;U=O;B=-M;E=n-(n>0);Z=i=0
 if n:
  t=T[s];y=u,v,k,q*(q>15)
  if e:=t.get(y):
   x,h,z,Z=e;z+=((z<-Y)-(z>Y))*p
   if x>=n and P-O<2 and(h==0 or(z>=P,z<=O)[h<0]):return z
 for W in(0,1)[not Z:]:
  if W:
   e=~(u|v)&A;f,g=(u&k,u)if s else(u,u&k);j=0
   if f:x=e>>4&v;j=((x&c)>>3|(x&d)>>5|((e>>3&a|e>>5&c)&v)>>4)&f
   if g:x=e<<4&v;j|=((x&d)<<3|(x&c)<<5|((e<<3&b|e<<5&d)&v)<<4)&g
   r=M
   if j<1 and(n<1 or P-O<2 and n<3-i and-Y<P<Y):
    if not(D(e)&f or F(e)&g):return p-M
    r=V(u,v,k,s,q,e)
    if n<1 or i<1 and r-120*n>=P:return r
   J=0;h=H[s]
   if j:
    o=[m for m in G(u,v,k,s,j,C)if m!=Z]
    if len(o)>1:o.sort(key=lambda m:-I(m[2])*2-I(m[2]&k))
   else:
    o=[];X=h.get;w=K[p]
    for z,m in(4,e>>4&f),(3,e>>3&a&f),(5,e>>5&c&f),(-4,e<<4&g),(-3,e<<3&b&g),(-5,e<<5&d&g):
     while m:x=m&-m;m^=x;l=x<<z if z>0 else x>>-z;Q=x|l;Q^Z and o.append((-8e9 if l&C>0==k&x else-7e9 if Q==w else-X(Q,0),Q))
    if not(o or Z):return p-M
    o=[m for _,m in sorted(o)]
    J=n<2 and r+110<=O
  else:o=[Z];J=0
  for m in o:
   x,l,z,Q=(m&u,m&~u,0,q+1)if m*0==0 else(*m,0);f=k&~z;g=W and j<1>(l&C>0==k&x)
   if J and i>1 and g:break
   e,f,r=u^x^l,f^x^l if k&x else f|l&C,g and i>2 and n>2
   w=-S(v^z,e,f,s^1,E-r,(-P,-O-1)[i>0],-O,p+1,Q)
   if i and w>O and(r or w<P):w=-S(v^z,e,f,s^1,E,-P,-O,p+1,Q)
   i+=1
   if w>B:B=w;R=m
   if w>O:O=w
   if O>=P:
    if g:K[p]=m;h[m]=X(m,0)+n*n
    break
  if O>=P:break
 if n:len(t)>9**5 and t.clear();t[y]=n,(B>=P)-(B<=U),B+((B>Y)-(B<-Y))*p,R
 return B
z=0
def P(f,w={}):
 global z
 for _ in 0,1:
  try:z.request("POST",f,J.dumps(w));return J.load(z.getresponse())
  except:z=C.HTTPConnection(os.getenv("MAKEFUN_ENV_URL")[7:])
while(g:=P("/game"))["status"]>"e":
 T=[{},{}];H=[{},{}];K=[0]*80
 while g["status"]>"x":
  l=g["legal_moves"];m=l[0]
  if len(l)>1:
   f,s,k=g["position"].split();x,y,t=[sum((f[i]in w)<<i for i in R(32))for w in("bB","wW","BW")];s=s>"b";k=int(k)
   if s:x,y=y,x
   Z=1e4*(2/3)**((len(l)<3 or I(x|y)<7)+(k>21)+(g["plies"]>110));U=T[s];f=x,y,t,k*(k>15);e=N=0
   try:
    for j in R(1,40):
     L=Z*(j>1)or M*M;w=S(x,y,t,s,j,-M,M,0,k);e=U[f][3]
     if abs(w)>Y:break
   except EOFError:0
   for m in l:
    w=[ord(n)*4+(ord(i)-1>>1)-244 for i,n in zip(m[::2],m[1::2])]
    U,Z=1<<w[0],1<<w[-1]
    if e in(U|Z,(U,Z,sum(1<<(i+j>>1)+(i>>2&1)for i,j in zip(w,w[1:])))):break
  g=P("/move",dict(game=g["game"],move=m))
