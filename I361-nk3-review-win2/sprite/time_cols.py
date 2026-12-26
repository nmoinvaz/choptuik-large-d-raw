import sys, time
sys.path.insert(0, '/home/sprite/wthirdrev/solver/inner_conv')
import third_review as tr, third_review_block as tb
from flint import ctx
t0 = time.time(); cn = tr.Cen('/home/sprite/in361third/third_56.json', 128); cn.products(); print('products', time.time() - t0, flush=True)
blk = (101, 103, 102)
for kind, j0, m0 in [("Y", 0, 1), ("Y", 50, 51), ("Y", 101, 103), ("c", 50, 60), ("c", 0, 0), ("w", 0, 0)]:
    t1 = time.time(); z = tb.df_column(cn, blk, kind, j0, m0); print(kind, j0, m0, len(z), round(time.time() - t1, 1), 's', flush=True)
