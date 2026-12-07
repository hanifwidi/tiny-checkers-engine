import http.client as C,json as J,operator as O,os
A=4**16-1;a=0xE0E0E0E;b=a*8;c=7368816;d=a-14;M=99999;R=range;F=O.getitem;D=O.mul
q=[x-33-(x>34)-(x>92)for x in b"Xk)P$Sv|8QSh_&0PisR$eW]#XjwO7/Xr:O[bXLfUWcX%YO4e`1%I|'LsIOTOR$eMzjL+PO-UYzbOuNXjwIQOLHbOR9R)ZU.:a;hOuOYP,P:pX=uP:rK|;[tM`IOP`EeZFcZAKyobmm^r&UR|h!QQLhL<[OrsExz[%2?}-c5AIH*Mg]>4$Yd/DO^`<T]HVg%WTM?RU0IENMA[7COZ+bIaEa'O<|CRzsO>rTQxCB?NS^JP4N,UImZMigVO3NSaJ0GP+xCh!NS]VT)H0bJx1Q@LD4WKDX?CMIBhP0{IhHVQ]D[FPs~EnJPNMNV(=+X9quPPwE#g^3P7'yJp~Bz@`.IZe3w-hUL-v|)zASg]+]7d^{nOMbv|)zg9_i$m}0Q|om}]kDyWKEvtghl*vtvsURRj5tC*eAjcZ4vtgs{(vmVyT,wF5g~q^vx[J'vh`gXopjFb#6RDQg~d^r%Yp.dmrg4>QuOgX}L&KtBtWsxLaVWq?`HdQs%mWJ@%#nj>Qs5GuAKtiZ7_E{Fnj@K|,i8OJ5LYd1D|PSer8zvY>I>vuYczKoNGi@9jeMgu?h~MguWb8M?YEsnNT.9IxB5N3I5F|WEd}GCjEl?LzR?h~5I<9@>AkQd^kH1/9t`B5m-p[FVu-n2@3y^`QMB5?ry;ob'tlL0N?n&(:xdf<Nz!QkM::F3.MG!$3o'F4dElNH~&?uTL}.Qk>LZ+Qmh/s@QmhNQv^`hj]b[SUZ}FW4X!XGlG"]
p=[sum(((q[i]*8464+q[i+1]*92+q[i+2])//15**k%15-7)<<8*(t*5+k)for t in(0,1)for i in(f*6+t*3,)for k in R(5))for f in R(120)]
B=sum((q[720+j]+83)*(1+256**10)<<8*j for j in R(10))
V=[0]*128+[*R(64)]+[64]*64;I=V.__getitem__
u=q[734:729:-1];v=q[739:734:-1];Q=[[[(o-45)*133*x for x in V]for o in t]for t in(v+u,u+v)]
E=[{1<<s:p[o+s]+(p[u-s]<<80)for s in R(32)}for o,u in((0,55),(56,119),(24,31),(88,87))]
def G(u,v,k,s,j,c):
 o={};J=7829367
 while j:
  f=j&-j;j^=f;K=k&f>0;q=[(f,u^f,v,0)]
  while q:
   a,x,y,p=q.pop();z=0;e=a&A//17>0
   for m,t,l in((J,a<<5-e,a<<9),(J*2,a<<4-e,a<<7))*(K or s<1)+((J<<8,a>>3+e,a>>7),(J<<9,a>>4+e,a>>9))*(s or K):
    if a&m and y&t>0==x&l:
     z=1
     if l&c>0==K:o[f|l,p|t]=0
     else:q+=(l,x^t,y^t,p|t),
   if p>0==z:o[f|a,p]=0
 return o
def S(u,v,k,s,n,O,P,p,q,X):
 global N;N+=1
 if N>L:1/0
 if q>39 or p>59:return 0
 C=15<<28-28*s;U=O;B=-M;W=n-(n>0);Z=i=0
 if n:
  y=u,v,k,s,q*(q>15)
  if e:=T.get(y):
   x,h,z,Z=e
   if x>=n and P-O<2 and(h==0 or(z>=P,z<=O)[h<0]):return z
 for t in(0,1)[not Z:]:
  if t:
   e=~(u|v)&A;f,g=(u&k,u)if s else(u,u&k);x=e>>4&v;j=(x>>3&a|x>>5&c|((e>>3&a|e>>5&c)&v)>>4)&f;x=e<<4&v;j|=(x<<3&b|x<<5&d|((e<<3&b|e<<5&d)&v)<<4)&g
   if j<1 and(n<1 or P-O<2 and n<3-i and-99e3<P<99e3):
    if((e>>4|e>>3&a|e>>5&c)&f|(e<<4|e<<3&b|e<<5&d)&g)<1:return p-M
    r=X.to_bytes(20);r=(sum(map(D,map(F,Q[s],r[::2]),map(I,r[1::2])))>>12)-1
    if q>15:r=r*(40-q)//24
    if n<1 or i<1 and r-120*n>=P:return r
   if j:o=[(0,m)for m in G(u|v,v,k,s,j,C)if m!=Z]
   else:
    o=[];V=H.get;w=K[p]
    for z,m in(4,e>>4&f),(3,e>>3&a&f),(5,e>>5&c&f),(-4,e<<4&g),(-3,e<<3&b&g),(-5,e<<5&d&g):
     while m:x=m&-m;m^=x;l=x<<z if z>0 else x>>-z;e=x|l;e^Z and o.append((-(l&C>0==k&x)*8e9-(e==w)*7e9-V(e,0),e))
    if not(o or Z):return p-M
    o.sort()
  else:o=[(0,Z)]
  for _,m in o:
   f,z=(m,0)if m*0==0 else m;x=f&u;l=f&~u or x;e=k&x>0;f=e or l&C>0;g=t and j<1>(f>e)
   r=X-E[s*2+e][x]+E[s*2+f][l];w=k&~z;f,x=u^x^l,w^x^l if e else w|l&C;h=(q+1)*(z<1);e=v^z
   while z:w=z&-z;z^=w;r-=E[2-s*2+(k&w>0)][w]
   z=g and i>2 and n>2 and 1+(i>6 and n>4)
   w=-S(e,f,x,s^1,W-z,(-P,-O-1)[i>0],-O,p+1,h,r)
   if i and w>O and(z or w<P):w=-S(e,f,x,s^1,W,-P,-O,p+1,h,r)
   i+=1
   if w>B:B=w;R=m
   if w>O:O=w
   if O>=P:
    if g:K[p]=m;H[m]=V(m,0)+n*n
    break
  if O>=P:break
 if n:T[y]=n,(B>=P)-(B<=U),B,R
 return B
z=C.HTTPConnection(os.getenv("MAKEFUN_ENV_URL")[7:])
P=lambda f,w={}:(z.request("POST",f,J.dumps(w)),J.load(z.getresponse()))[1]
while(g:=P("/game"))["status"]>"e":
 T={};H={};K=[0]*64
 while g["status"]>"x":
  l=g["legal_moves"];m=l[0]
  if len(l)>1:
   f,s,k=g["position"].split();s=s>"b";k=int(k);x=y=t=w=0;X=B
   for i in R(32):
    if(h:="bBwW".find(f[i]))+1:u=1<<i;X+=E[h][u];t|=h%2*u;x|=(h<2)*u;y|=(h>1)*u;w+=1
   if s:x,y=y,x
   Z=4e3*1.22**g["level"]*.67**((len(l)<3 or w<7)+(k>21)+(g["plies"]>110));f=x,y,t,s,k*(k>15);e=N=0
   try:
    for j in R(1,40):L=Z*(j>1)or M*M;S(x,y,t,s,j,-M,M,0,k,X);e=T[f][3]
   except:0
   for m in l:
    w=[ord(n)*4+(ord(i)-1>>1)-244 for i,n in zip(m[::2],m[1::2])];U=1<<w[0]|1<<w[-1]
    if e in(U,(U,sum(1<<(i+j>>1)+(i>>2&1)for i,j in zip(w,w[1:])))):break
  g=P("/move",dict(game=g["game"],move=m))
