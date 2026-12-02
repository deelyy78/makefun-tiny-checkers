import json,os
from urllib.request import Request,urlopen
E=os.getenv("MAKEFUN_ENV_URL") or exit(1)
D=(1,1,-1,-1);F=(-1,1,-1,1);S=[];J=[];A=[];BM=[0]*32;BK=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);c=3 if 2<=r<=5 and 2<=f<=5 else 0;e=-1 if f%7==0 else 0
 BM[q]=100+(0,0,2,4,7,11,16,0)[r]+c+e+((0,8,4,8)[q] if r==0 else 0);BK[q]=169+3*(min(f,7-f)+min(r,7-r));A.append("abcdefgh"[f]+str(r+1));S+=[[-1]*4];J+=[[-1]*4]
 for d in range(4):
  a=r+D[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[q][d]=a*4+(b>>1)
  a+=D[d];b+=F[d]
  if 0<=a<8 and 0<=b<8:J[q][d]=a*4+(b>>1)
M=10**5;TT={};G=[0,0,0];KK=[0]*256
def JP(a,q,g,s,o,t,n,c):
 j=0
 for x in range(4) if g else range(2*s,2*s+2):
  y=J[q][x]
  if y<0 or(o>>y)&1:continue
  z=S[q][x]
  if not(t>>z)&1:continue
  j=1;v=n|(1<<z)
  if g==0 and(y>=28 if s==0 else y<4):c.append((a,y,v,1))
  else:JP(a,y,g,s,o^(1<<z),t^(1<<z),v,c)
 if not j and n:c.append((a,q,n,0))
def GN(b,w,k,s):
 u=b if s==0 else w;o=b|w;t=o^u;c=[];v=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1;JP(q,q,g,s,o^l,t,0,c)
  for x in range(4) if g else range(2*s,2*s+2):
   y=S[q][x]
   if y>=0 and not(o>>y)&1:v.append((q,y,0,g==0 and(y>=28 if s==0 else y<4)))
 return(c,1) if c else(v,0)
def MK(b,w,k,s,v):
 f,t,c,r=v
 if s==0:b=b^(1<<f)|(1<<t);w&=~c
 else:w=w^(1<<f)|(1<<t);b&=~c
 k&=~c
 if(k>>f)&1:k=k^(1<<f)|(1<<t)
 elif r:k|=1<<t
 return b,w,k
def EV(b,w,k,s):
 n=(b|w).bit_count();a=(b&k).bit_count();c=(w&k).bit_count();d=b.bit_count()-a;e=w.bit_count()-c;v=0;m=b|w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;v+=BK[q] if(l&b) and(k>>q)&1 else BM[q] if(l&b) else -BK[q] if(k>>q)&1 else -BM[(7-(q>>2))*4+(q&3)]
 v+=(100*(d-e)+175*(a-c))*(24-n)//96
 return v if s==0 else -v
def NM(b,w,k,s,q,d,a,e,p,g):
 G[0]+=1
 if G[0]>=G[1]>0:G[2]=1;return 0
 if q>=40:return 0
 v,c=GN(b,w,k,s)
 if not v:return -M+p
 y=(b,w,k,s,q);t=TT.get(y);o=None
 if t and t[0]>=d:
  _,f,h,m=t
  if abs(h)<M-200 and(f==1 or f==2 and h>=e or f==3 and h<=a):return h
  o=m
 if d<=0 and not c:
  h=EV(b,w,k,s);TT[y]=(0,1,h,None);return h
 v.sort(key=lambda m:10**6 if m==o else 10000+m[2].bit_count()*100+(m[2]&k).bit_count()*100+(500 if m[3] else 0) if m[2] else 5000 if m[3] else 4000 if KK[p*2]==m else 3900 if KK[p*2+1]==m else 0,reverse=True)
 a0=a;B=-M-1;R=v[0]
 for i,m in enumerate(v):
  x,y2,z=MK(b,w,k,s,m);q2=0 if m[2] else q+1
  if i==0:h=-NM(x,y2,z,s^1,q2,d-1,-e,-a,p+1,g+1)
  else:
   h=-NM(x,y2,z,s^1,q2,d-1,-a-1,-a,p+1,g+1)
   if a<h<e:h=-NM(x,y2,z,s^1,q2,d-1,-e,-a,p+1,g+1)
  if G[2]:return 0
  if h>B:B,R=h,m
  if h>a:a=h
  if a>=e:
   if not m[2] and not m[3] and KK[p*2]!=m:KK[p*2+1]=KK[p*2];KK[p*2]=m
   break
 f=3 if B<=a0 else 2 if B>=e else 1
 if abs(B)<M-200:TT[y]=(d,f,B,R)
 return B
def TX(u,c):
 z=[(ord(u[i])-97,int(u[i+1])-1) for i in range(0,len(u),2)];v=0
 for (a,b),(d,e) in zip(z,z[1:]):v|=1<<((b+e)//2*4+((a+d)//2>>1))
 return v==c
def SC(b,w,k,s,q,g):
 v,_=GN(b,w,k,s)
 if len(v)==1:return v[0]
 n=(b|w).bit_count();C=(11,15,22,32)[(n<20)+(n<12)+(n<6)]*1000
 if len(TT)>2**18:TT.clear()
 G[0]=0;G[2]=0;B=v[0];r=[(m,0) for m in v]
 for d in range(64):
  G[1]=0 if d==0 else C;a=-M-1
  for i,(m,_) in enumerate(r):
   x,y,z=MK(b,w,k,s,m);h=-NM(x,y,z,s^1,0 if m[2] else q+1,d,-M-1,-a,1,g+1)
   if G[2]:break
   r[i]=(m,h)
   if h>a:a=h
  else:
   r.sort(key=lambda x:-x[1]);B=r[0][0]
   if r[0][1]>=M-200:break
   continue
  break
 return B
def PS(z):
 a,b2,c=z.split();L=list(enumerate(a))
 x=sum(1<<i for i,ch in L if ch in'bB');y=sum(1<<i for i,ch in L if ch in'wW');k=sum(1<<i for i,ch in L if ch in'BW')
 return x,y,k,0 if b2=='b' else 1,int(c)
def PO(p,body):
 r=Request(E+p,json.dumps(body).encode())
 try:
  with urlopen(r) as s:return json.load(s)
 except Exception as e:exit(e)
while 1:
 g=PO("/game",{})
 if g["status"][0]=="d":break
 while g["status"][0]=="y":
  b,w,k,s,q=PS(g["position"]);v,_=GN(b,w,k,s);L0=g["legal_moves"];t=L0[0]
  if v:
   m=SC(b,w,k,s,q,g["plies"])
   if m[2]:
    for u in L0:
     if u[:2]==A[m[0]] and u[-2:]==A[m[1]] and TX(u,m[2]):t=u;break
   else:t=A[m[0]]+A[m[1]]
  g=PO("/move",{"game":g["game"],"move":t})
