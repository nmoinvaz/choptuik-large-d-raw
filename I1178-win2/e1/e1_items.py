import json, os, sys
root = 'D:/choptuik-i1178f'
sys.path.insert(0, root); os.chdir(root)
import check_numbers as cn
out = {}
for fn in (cn.proposed_readme, cn.series_rows):
    for it in fn():
        out[fn.__name__ + ': ' + str(it[0])] = (float(it[1]), float(it[2]), float(it[3]))
json.dump(out, open(sys.argv[1], 'w'))
print(len(out), 'items')
