from math import *
def q(f,*a):
 for i in range(0,len(a)-2,2):
  x,u,y,v=a[i:i+4]
  if f<=y:return u+(v-u)*(.5-.5*cos(pi*max(0,(f-x)/(y-x))))
 return a[-1]
def pulse(f,a,b,c,d):return q(f,a,0,b,1,c,1,d,0)
def curve(f,a,b,c,d,e,g):
 return q(f,1,0,a,0,b,-.13,c,1,d,.79,e,.79,g,0)
def ik(x,y,L):
 d=hypot(x,y)
 assert d<2*L,(x,y,d)
 return degrees(atan2(x,-y)),degrees(2*acos(d/(2*L)))
def point(x,y,t,a,b):
 t=radians(t);return x+a*cos(t)-b*sin(t),y+a*sin(t)+b*cos(t)

from dataclasses import dataclass
@dataclass(frozen=True)
class Perfil:
    base: float
    lateral: float
    vertical: float
    superior: float
    inferior: float
    def ombro(self,x,y,t,h,lado=1):
        return point(x,self.base+y,t,lado*self.lateral,self.vertical+h)
    def alcance(self,x,y):
        d=hypot(x,y)
        a,b=self.superior,self.inferior
        if min(a,b)<=0 or not abs(a-b)<d<a+b:
            raise ValueError("Alvo fora da margem de flexão")
        return degrees(atan2(x,-y)),degrees(acos(max(-1,min(1,(d*d-a*a-b*b)/(2*a*b)))))
def tempo(frame,fps,duracao,ritmo=1):
    if min(frame,fps,duracao,ritmo)<=0: raise ValueError("Parâmetros positivos necessários")
    return min(1,(frame-1)*ritmo/(fps*duracao))
