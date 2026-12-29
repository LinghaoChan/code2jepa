from math import*
def f(t,n=12,d=1):u=min(1,max(0,t/n));return d*u*u*(3-2*u)
def C(o,t):
 x,y,_,_,u,v=o;p=f(t,22);x,y=(u+.006,v)if 54<=t<254 else(x*p,y*p);a=1-f(t,42);b=a+f(t-68,38);c=f(t-254,37);d=f(t-52)
 return(x-.006-.16*(a+c),y,.033+.126*(b-f(t-200,37)+c),0,.09-.028*(d-f(t-242))),(x+.023+.16*(a+f(t-188,28)),y,.033+.126*b,1.570796*(f(t-109,59)-f(t-211,42)),.09-.028*(d-f(t-176)))
def Policy(task):g=G();next(g);return lambda obs,step:C(obs,step)if task=='cube'else g.send(obs)
M=lambda s:[(ord(c)-95)/2e3 for c in s]
def G():
 H=[(x,.01,.161,0,0,.06)for x in(-.255,.255)]
 D=H[:];i=0;o,l=yield;N=len(o);F=N>2;p=N==2;R=pi/2;E=lambda:dist((x,y),o[i][:2])
 while 1:
  if F:i=next((j for j,(x,y,z,a,X,Y)in enumerate(o)if hypot(x-X,y-Y)>.0085 or abs(a)>.103),4)
  k=i>F
  if i==N:
   if(l or 0)>=-.08:o,l=yield(*D,);continue
   *_,X,Y=o[0];A=[(n,X+.024,Y+y,z,0,0,.008)for n,y,z in zip((28,17,18,20,10,15),M('óó\x9bSGG'),M('ķËÿëãŷ'))]+[(30,*H[1])]
  else:
   u,v,r=[(.026,.012,0),(0,.04,R),(-.026,-.027,0),(-.0287,-.039,-.29146)][i]if F else(0,.038*p,0);h,g,w,L,d,q=M(['r¡}ŏ¿¡','q§{ǩō\x8f','s¥sķu¥'][N//2]);A=[*zip((29,22,7,11,26,44,24,6,11,20),(L,h,h,h,L,L,d,d,d,L),(g,g,g,w,w,w,w,w,q,q)),(32,*H[k])]
  while A:
   n,*B=A.pop(0);T=D[k]
   if len(B)<3:
    x,y,_,a,X,Y=o[i];z,b=B
    if n==26:B=*T[:2],z,*T[3:]
    elif 0<len(A)<6:B=X+u+.017*(2*i-1)*p,Y+v*F,z,r,R*(1-F),b
    else:B=x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z,a+r,0,b
   for j in range(n):
    D[k]=tuple(a+f(j+1,n,b-a)for a,b in zip(T,B));o,l=yield(*D,)
    if n==22 and E()>.004:A=[(19,L,g)];break
   if n in(16,29)and E()>.003:A[:0]=[(16,L,g)]
   if n==26 and o[i][2]<.045:A=[(15,*H[k])]
  i+=n==32
