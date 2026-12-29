"""50 Hz MuJoCo policy. Call act=Policy(task) once and left,right=act(obs,step) from step 0."""
from math import sin,cos,pi,hypot,dist
R=pi/2
HOME=tuple((x,.01,.161,0,0,.06) for x in (-.255,.255))
GRIP=((.026,.012,0),(0,.040,R),(-.026,-.027,0),(-.0287,-.039,-.29146))

def f(t,n):
 u=min(1,max(0,t/n))
 return u*u*(3-2*u)

def cube(o,t,anchor):
 # Seat both sides on the table, slide in symmetrically, then release and remeasure.
 if t==0:anchor[:]=o[:2]
 if t==67:anchor[2:]=o[:2]
 x,y=anchor[:2]
 r=f(t-67,8)
 if t>=67:
  x+=(anchor[2]-x)*r
  y+=(anchor[3]-y)*r
 x*=f(t,22);y*=f(t,22)
 a=1-f(t,32);b=a+f(t-89,32);c=f(t-262,34)
 s=.023-.015*f(t-44,17)
 g=.1-.045*(f(t-33,10)-f(t-61,6))-.038*f(t-76,10)
 z=.033+.126*b
 return ((x-s+(s-.006)*r-.16*(a+c),y,z+.126*(c-f(t-210,36)),0,g+.038*f(t-249,12)),
         (x+s+(.023-s)*r+.16*(a+f(t-194,28)),y,z,R*(f(t-123,52)-f(t-220,40)),g+.038*f(t-182,12)))

def table(task):
 hands=list(HOME)
 items,lid=yield
 def move(arm,n,target,watch=None):
  nonlocal items,lid
  start=hands[arm]
  for j in range(1,n+1):
   u=f(j,n)
   hands[arm]=tuple(a+(b-a)*u for a,b in zip(start,target))
   items,lid=yield tuple(hands)
   if watch and dist(watch,items[i][:2])>.004:return False
  return True
 flat=task in ('letters','push')
 pen=task=='marker'
 # Sort once. After insertion the first pen moves, but its identity must stay fixed.
 order=sorted(range(len(items)),key=lambda i:items[i][0])
 slot=0
 while True:
  if flat:
   i=next((i for i,(x,y,z,a,X,Y) in enumerate(items)
           if hypot(x-X,y-Y)>.0085 or abs(a)>.103),None)
  else:i=order[slot] if slot<len(items) else None
  if i is None:
   if task=='bud' and lid is not None and lid<-.08:
    X,Y=items[0][-2:]
    for n,dy,z in ((28,.074,.108),(17,.074,.054),(18,.030,.080),(20,-.006,.070),(10,-.012,.066),(15,-.012,.14)):
     yield from move(1,n,(X+.024,Y+dy,z,0,0,.008))
    yield from move(1,30,HOME[1])
   else:items,lid=yield tuple(hands)
   continue
  u,v,r=GRIP[i] if flat else (0,.038*pen,0)
  h,g,w,lift,drop,release=((.01,.035,.01,.108,.011,.035) if flat else
   (.009,.036,.014,.197,.119,.024) if pen else (.0095,.033,.015,.120,.048,.033))
  def grasp(z,gap):
   x,y,_,a,X,Y=items[i]
   return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z,a+r,0,gap
  def place(z,gap):
   X,Y=items[i][-2:]
   return X+u+.017*(2*slot-1)*pen,Y+v*flat,z,r,R*(not flat),gap
  # Choose from the observed grasp point instead of assuming a fixed lane.
  k=slot if pen else int(grasp(lift,g)[0]>0)
  n=29
  while True:
   seen=items[i][:2]
   yield from move(k,n,grasp(lift,g))
   if dist(seen,items[i][:2])<=.003:break
   n=16
  if not (yield from move(k,22,grasp(h,g),items[i][:2])):
   yield from move(k,19,grasp(lift,g))
   continue
  yield from move(k,7,grasp(h,g))
  yield from move(k,11,grasp(h,w))
  hold=hands[k]
  yield from move(k,26,(*hold[:2],lift,*hold[3:]))
  if items[i][2]<.045:
   yield from move(k,15,HOME[k])
   continue
  for n,z,gap in ((44,lift,w),(24,drop,w),(6,drop,w),(11,drop,release),(20,lift,release)):
   yield from move(k,n,place(z,gap))
  yield from move(k,32,HOME[k])
  if not flat:slot+=1

def Policy(task):
 if task not in ('cube','letters','push','marker','bud'):raise ValueError(task)
 state=[]
 def act(obs,step):
  if not state and step!=0:raise ValueError("First step must be zero")
  if task=='cube':return cube(obs,step,state)
  if step==0:
   state[:]=[table(task)]
   next(state[0])
  return state[0].send(obs)
 return act

if __name__=='__main__':
 from eval_code2jepa import main
 main()
