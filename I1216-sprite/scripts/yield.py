import csv, datetime as dt
calls=list(csv.DictReader(open('/home/sprite/out1216/calls.csv'))); st=list(csv.DictReader(open('/home/sprite/out1216/states.csv')))
def sec(rows): return sum(float(r['t_call']) for r in rows if r['t_call'] and r['it']!='0')
d=[r for r in calls if not r['file'].split('/')[-1].startswith('q384')]; m=[r for r in calls if r['file'].split('/')[-1].startswith('q384')]
conv=set(s['file'] for s in st if s['converged']=='True')
db=[r for r in d if r['D']!='3.03']; cb=[r for r in db if r['file'] in conv]; mc=[r for r in m if r['file'] in conv]
el_d=(dt.datetime(2026,12,5,12,11)-dt.datetime(2026,12,3,21,13)).total_seconds(); el_m=(dt.datetime(2026,12,5,14,43)-dt.datetime(2026,12,5,3,5,37)).total_seconds()
print('dh610 window %.1f h, call seconds %.1f h, converged %.1f h, yield %.2f'%(el_d/3600,sec(db)/3600,sec(cb)/3600,sec(cb)/el_d))
print('macm3 window %.1f h, call seconds %.1f h, converged %.1f h, yield %.2f'%(el_m/3600,sec(m)/3600,sec(mc)/3600,sec(mc)/el_m))
