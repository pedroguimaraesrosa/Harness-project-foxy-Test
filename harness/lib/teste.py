from geral import Perfil,tempo
from perfil_foxy import foxy
import math
assert tempo(61,30,4)==.5
assert math.isclose(Perfil(1,.3,.5,3,4).alcance(0,-5)[1],90)
assert math.dist(foxy.ombro(0,0,0,0),(.85,3.72))<1e-9
try:
    foxy.alcance(0,3)
except ValueError:
    pass
else:
    raise AssertionError('Limite de alcance')
print('OK')
