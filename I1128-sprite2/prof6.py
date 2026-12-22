import sys,time; sys.path.insert(0,'solver/lit_gaps_dss')
import slaving_bound as sb
t=time.time(); print(sb.derive(""),time.time()-t)
