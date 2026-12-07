import http.client as C,json as J,os,struct
A=4**16-1;a=0xE0E0E0E;b=a*8;d=a-14;c=d>>5;M=9**5;R=range
q=[x-33-(x>34)-(x>92)for x in b"MR{gcNm3kg=NSV{gejZt`g=LOREgeXMUhgc?Rlcgc@fV0gh'['zgh(n'Pm>#Y*ogh(e>sgj2s{,gj/mWNggeXBOgjBei[gj1aZymhMa[*mjqQuBglYWzogo$dmVmhJdmFgns^qVmjrWz_glWw0(mhO^n{mjidm+gnq^suglG6:[_(S$=4_(e$X,_&:$y<X*L7'~X'u;q&X*H$81_+0$UpX(#6:_X%V0:)X(!%myR)e7f?X#-Z5>R)TSm5R)WH}~R&|220R'/fj]X%UZXAR)H>3tR'/E_zR$eML$R':YHTR'MOAnR'LEAwR'?#39R'WMD}R'Zv,WR*(=AjX%VtBlazwq|^Zz(YuTanEY-kgi}gY7as<Y(Uappq6OafupnCai>lk]auV^o`aMY_<&akkvt;aA5e5.akidmKan7^vQaF+ea~akkkWwgnzdm8aC^WpfaF%Kv{akhjkBgj%^n^aF)QrLaHPjrfai8^nkglP^nlaF+^naaJyWsBan/dm'glNWpTgnwWpeaF%^xzal!1K{X*K7'~X*H$:WX*Y%%_R.[O#QX,r%*SR3_$c#R16%%zX*KU$5_-W1.WR3^%*QR3n$^:X/C0ftX/R0fuR1D&]SR3_3geX*/6eOX-%$DnR6.HZ(R173j%X(2#|{X1y$jnR16Qc^R,@d[2X*I#2XX-*){(X1lWHLR'?Wd6X/@#Vk_+AUHdX,f|^eR1HEb(R,#aZYpXfMZ^a}!Z?Y"]
p=[sum((q[i]*8464+q[i+1]*92+q[i+2])//15**k%15-7<<8*(k+i%2*5)for i in(f,f+3)for k in R(5))for f in R(0,720,6)]
B=sum(q[720+j]+83<<8*j for j in R(10))*(1+4**40)
V=[0]*128+[*R(64)]+[64]*64;U=struct.Struct(">10H").unpack
D,I,O,W,V=[[x*y*(o-45)*400//3 for x in V for y in V]for o in q[730:]]
E=[{1<<s:p[o+s]+(p[u-s]<<80)for s in R(32)}for o,u in((0,55),(56,119),(24,31),(88,87))];F=E,E[2:]+E[:2]
def Q(X,s):a,b,c,d,e,f,g,h,i,j=U(X.to_bytes(20));return((D[f]-D[a]+I[g]-I[b]+O[h]-O[c]+W[i]-W[d]+V[j]-V[e])*(1-2*s)>>12)+3
def S(u,v,k,s,n,O,P,p,q,X):
 global N;N+=1
 if N>L:1/0
 if q>39 or p>59:return 0
 C=15<<28-28*s;U=O;B=-M;W=n-(n>0);Z=i=Y=0
 if n and(e:=T.get(y:=(u,v,k,s,q*(q>15)))):
  x,h,z,Z=e
  if(x>=n)*(P-O<2)*(z>=P,z<=O,1)[h-1]:return z
 for t in((0,1)if Z else(1,)):
  if t:
   e=~(u|v)&A;f,g=(u&k,u)if s else(u,u&k)
   D=e>>4;I=e>>3&a;E=e>>5&c;G=e<<4;h=e<<3&b;J=e<<5&d
   x=D&v;j=(x>>3&a|x>>5&c|((I|E)&v)>>4)&f;x=G&v;j|=(x<<3&b|x<<5&d|((h|J)&v)<<4)&g
   if(j<1)*(n<1 or(P-O<2)*(n<3)*(P*P<2e9)):
    if((D|I|E)&f|(G|h|J)&g)<1:return p-M
    r=Q(X,s)
    if q>15:r=r*(40-q)//24
    if n<1 or(i<1)*(r-120*n>=P):return r
    Y=r+100*n<=O
   if j:
    D={};g=j;J=7829367
    while g:
     f=g&-g;g^=f;E=k&f>0;I=[(f,u^f|v,v,0)]
     while I:
      r,x,h,w=I.pop();z=0;e=r&A//17>0
      for m,V,l in((J,r<<5-e,r<<9),(J*2,r<<4-e,r<<7))*(E or s<1)+((J<<8,r>>3+e,r>>7),(J<<9,r>>4+e,r>>9))*(s or E):
       if(r&m)*(h&V>0==x&l):
        z=1
        if l&C>0==E:D[f|l,w|V]=0
        else:I+=(l,x^V,h^V,w|V),
      if w>0==z:D[f|r,w]=0
    o=[(0,m)for m in D if m!=Z]
   else:
    o=[];V=H.get;w=K[p]
    for z,m in(4,D&f),(3,I&f),(5,E&f),(-4,G&g),(-3,h&g),(-5,J&g):
     while m:x=m&-m;m^=x;l=x<<z if z>0 else x>>-z;e=x|l;e^Z and o.append((-(l&C>0==k&x)*8e9-(e==w)*7e9-V(e*2+s,0),e))
    if not(o or Z):return p-M
    o.sort()
  else:o=[(0,Z)]
  J=F[s]
  for _,m in o:
   f,z=(m,0)if m*0==0 else m;x=f&u;l=f^x or x;e=k&x>0;f=e or l&C>0;g=t and j<1>(f>e)
   if g&Y*(i>1):break
   r=X-J[e][x]+J[f][l];w=k&~z;f=u^x^l;x=w^x^l if e else w|l&C;h=(q+1)*(z<1);e=v^z
   while z:w=z&-z;z^=w;r-=J[2+(k&w>0)][w]
   z=g*(i>2<n)*(1+(i>6<n+2))
   w=-S(e,f,x,s^1,W-z,(-P,-O-1)[i>0],-O,p+1,h,r)
   if i*(w>O)*(z or w<P):w=-S(e,f,x,s^1,W,-P,-O,p+1,h,r)
   i+=1
   if w>B:B=w;R=m
   if w>O:O=w
   if O>=P:
    if g:K[p]=m;H[m*2+s]=V(m*2+s,0)+n*n
    break
  if O>=P:break
 if n:T[y]=n,(B>=P)-(B<=U),B,R
 return B
z=C.HTTPConnection(os.getenv("MAKEFUN_ENV_URL")[7:])
P=lambda f,**w:(z.request("POST",f,J.dumps(w)),J.load(z.getresponse()))[1]
while(g:=P("/game"))["status"]>"e":
 T={};H={};K=[0]*64
 while g["status"]>"x":
  l=g["legal_moves"];m=l[0]
  if l[1:]:
   f,s,k=g["position"].split();s=s>"b";k=int(k);x=y=t=0;X=B
   for i in R(32):
    if(h:="bBwW".find(f[i]))+1:u=1<<i;X+=E[h][u];t|=h%2*u;x|=(h//2==s)*u;y|=(h//2!=s)*u
   Z=3500*1.2**min(9,g["level"])*.67**((len(l)<3)+(k>24)+(g["plies"]>150));f=x,y,t,s,k*(k>15);e=N=0
   try:
    for j in R(1,40):L=Z*(j>1)or M;w=S(x,y,t,s,j,-M,M,0,k,X);e=T[f][3];w*w>2e9 and 1/0
   except:0
   for m in l:
    w=[int(n)*4+(ord(i)-1>>1)-52 for i,n in zip(m[::2],m[1::2])];u=1<<w[0]|1<<w[-1]
    if e in(u,(u,sum(1<<(i+j>>1)+(i>>2&1)for i,j in zip(w,w[1:])))):break
  g=P("/move",game=g["game"],move=m)
