import json,os,urllib.request as R
M=0xFFFFFFFF;A=0x1010101;E=0x0F0F0F0F;O=M^E;H=A*128
S=[lambda x:((x&E&~A)<<3|(x&O)<<4)&M,lambda x:((x&E)<<4|(x&O&~H)<<5)&M,lambda x:(x&E&~A)>>5|(x&O)>>4,lambda x:(x&E)>>4|(x&O&~H)>>3]
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3));W=((1,2),(3,4));P=(1,2,3,4)
HM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1];HK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
V=[0,[100+x for x in HM],[290+x for x in HK],[-(100+x)for x in HM[::-1]],[-(290+x)for x in HK]];m=[0,100,290,-100,-290]
def B(x):
	while x:y=x&-x;x^=y;yield y.bit_length()-1
def F(b,i):return next(p for p in P if b[p]>>i&1)
def Q(b):return b[1]|b[2]|b[3]|b[4]
def L(f,z):return f(1<<z).bit_length()-1
def J(b,i,p,s,P,R):
	g=0
	for d in D[p]:
		lb=S[d](S[d](1<<i)&(b[W[1-s][0]]|b[W[1-s][1]]))&~Q(b)&M
		if lb:
			l=lb.bit_length()-1;m=S[3-d](lb).bit_length()-1;g=1;t=F(b,m);b[p]&=~(1<<i);b[t]&=~(1<<m);b[p]|=1<<l;P.append(l)
			if p&1 and l//4==7*(p==1):R.append(tuple(P))
			else:J(b,l,p,s,P,R)
			P.pop();b[p]&=~(1<<l);b[t]|=1<<m;b[p]|=1<<i
	if not g and len(P)>1:R.append(tuple(P))
def G(b,s):
	e=~Q(b)&M;C=[];T=[]
	for p in W[s]:
		for d in D[p]:
			y=S[d](b[p]);r=S[3-d]
			for z in B(y&e):T.append((L(r,z),z))
			for z in B(S[d](y&(b[W[1-s][0]]|b[W[1-s][1]]))&e):
				m=L(r,z);q=L(r,m);t=F(b,m);b[p]&=~(1<<q);b[t]&=~(1<<m);b[p]|=1<<z
				if p&1 and z//4==7*(p==1):C.append((q,z))
				else:J(b,z,p,s,[q,z],C)
				b[p]&=~(1<<z);b[t]|=1<<m;b[p]|=1<<q
	return C or T,bool(C)
def N(x):return S[0](x)|S[1](x)|S[2](x)|S[3](x)
def AP(b,mv):
	st=mv[0];p=F(b,st);tk=[];pv=st;b[p]&=~(1<<st)
	for sq in mv[1:]:
		if abs(sq//4-pv//4)==2:
			m=(N(1<<pv)&N(1<<sq)).bit_length()-1;tp=F(b,m);tk.append((m,tp));b[tp]&=~(1<<m)
		pv=sq
	en=mv[-1];cw=p&1 and en//4==7*(p==1);np=p+1 if cw else p
	b[np]|=1<<en
	return tk,cw
def u(b,mv,z):
	en=mv[-1];np=F(b,en);p=np-1 if z[1]else np
	b[np]&=~(1<<en);b[p]|=1<<mv[0]
	for m,tp in z[0]:b[tp]|=1<<m
I=1000000;T={};h=[0]*1024;ND=0;AB=Exception
def K(b,s):return b[1]|b[2]<<32|b[3]<<64|b[4]<<96|s<<128
def order(b,s,M,ic,d):
	t=T.get(K(b,s));tm=t[3]if t else None
	if ic:M.sort(key=len,reverse=True)
	elif d>2 or tm is not None:M.sort(key=lambda m:-h[m[0]*32+m[1]])
	if tm is not None and tm in M:M.remove(tm);M.insert(0,tm)
	return M
def EV(b):
	e=sum(V[p][i]for p in P for i in B(b[p]));q=sum(m[p]*b[p].bit_count()for p in P)
	return e+int(q*(24-Q(b).bit_count())/96)
def X(b,s,d,a,bt,n,y,g):
	global ND;ND+=1
	if ND>g:raise AB
	if n>=40:return 0
	k=K(b,s);t=T.get(k)
	if t and d>0 and t[0]>=d and y>0:
		v,f=t[1],t[2]
		if f==0:return v
		if f==1:a=max(a,v)
		else:bt=min(bt,v)
		if a>=bt:return v
	M,ic=G(b,s)
	if d<=0 and not ic:
		e=EV(b)
		if n>=20 and abs(e)>=40:e-=(2*(e>0)-1)*(n-20)*3
		return e if s==0 else-e
	if not M:return y-100000
	if d<=0:d=1
	M=order(b,s,M,ic,d)
	bs=-I;bm=M[0];A=a;f1=1
	for mv in M:
		z=AP(b,mv);R=lambda u,w:-X(b,1-s,d-1,u,w,n+(not z[0]),y+1,g)
		if f1:v=R(-bt,-A);f1=0
		else:
			v=R(-A-1,-A)
			if A<v<bt:v=R(-bt,-A)
		u(b,mv,z)
		if v>bs:bs,bm=v,mv
		if v>A:A=v
		if A>=bt:
			if not z[0]:h[mv[0]*32+mv[1]]+=d*d
			break
	T[k]=(d,bs,(bs>=bt)+2*(bs<=a),bm)
	return bs
def Z(p,b):
	return json.load(R.urlopen(R.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
def Y(s):
	global ND;t=s.split();b=[0]*5
	for i in range(32):b[".bBwW".index(t[0][i])]|=1<<i
	sd=t[1]!="b";n=int(t[2]);ND=0;g=(7000,11000,32000)[(Q(b).bit_count()<=15)+(Q(b).bit_count()<=8)];M,ic=G(b,sd);bs=M[0];g*=len(M)>1
	for d in range(1,99999):
		try:
			a=-I;bv=-I;M,ic=G(b,sd);M=order(b,sd,M,ic,99)
			for mv in M:
				z=AP(b,mv);v=-X(b,1-sd,d-1,-I,-a,n+(not z[0]),1,g);u(b,mv,z)
				if v>bv:bv,bm=v,mv
				if v>a:a=v
		except AB:break
		bs=bm
		if abs(bv)>99000 or ND>=g:break
	return "".join("abcdefgh"[(s%4)*2+(s//4&1)]+str(s//4+1)for s in bs)
while 1:
	g=Z("/game",{})
	if g["status"]=="done":break
	while g["status"]=="your_move":g=Z("/move",{"game":g["game"],"move":Y(g["position"])})
