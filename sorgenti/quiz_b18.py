# Libro 18: quiz scritti a mano (capitoli 1-10)
from quiz_b18_a import E as _A
from quiz_b18_b import E as _B
from quiz_b18_c import E as _C
E={}
E.update(_A); E.update(_B); E.update(_C)
from fixd_b18 import FIXD
for (_c,_i),_d in FIXD.items():
    _l,_q=E[_c][_i]; E[_c][_i]=(_l,(_q[0],[_q[1][0]]+list(_d),0,_q[3]))
