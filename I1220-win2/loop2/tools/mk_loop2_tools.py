"""Make the loop2 copies of the grade, record and push scripts of t5's loop (edited copies; each replacement must match exactly once)."""
R = 'C:/Users/nathan/Source/i1177-run/'


def rep(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


def rd(p):
    s = open(R + p, encoding='utf8', newline='').read()
    assert '\r' not in s
    return s


def wr(p, s):
    open(R + p, 'w', encoding='utf8', newline='\n').write(s)


g = rd('grade_loop_1220.sh')
g = rep(g, '# #1220 loop on win2: for each D<D>_chain',
        '# #1220 follow-up on win2 (t3b, loop2): grade_loop_1220.sh with OUT = I1220-win2/loop2/grade and the D folders named on the command line\n# (required). It was: for each D<D>_chain')
g = rep(g, 'OUT=$R/loop/grade', 'OUT=$R/loop2/grade')
g = rep(g, 'LIST=${*:-$(ls -d D*_chain | sort -t D -k2 -n)}', 'LIST=${*:?"name the D<D>_chain folders to grade"}')
g = rep(g, '#     bash grade_loop_1220.sh [D_chain ...]       (default: every D*_chain folder)', '#     bash grade_loop2_1220.sh D_chain ...')
wr('grade_loop2_1220.sh', g)

m = rd('mkrec_loop1220.py')
old = ('how = ("the jump started from the stored chain state at this D (T138-win2/chain"\n'
       '       + ("_o" if float(dstr.split("_")[0]) > 173.5 else "") + "), the h5 to h13 release and the tail from it (#1220)") if kind == "chain" else \\\n')
new = ('subdir = next(l.split("\\t")[1] for l in open(os.path.join(os.path.dirname(os.path.abspath(run)), "loop2", "states.tsv")) if l.split("\\t")[0] == dstr)\n'
       'how = ("the jump started from the stored chain state at this D (" + subdir + "), the h5 to h13 release and the tail from it (#1220)") if kind == "chain" else \\\n')
m = rep(m, old, new)
m = rep(m, '" and I1220-win2/criteria.md sections 25 and 26, grades in I1220-win2/loop/grade"',
        '" and I1220-win2/criteria.md sections 25, 26 and 28 to 30, grades in I1220-win2/loop2/grade"')
wr('mkrec_loop2_1220.py', m)

p = rd('push_loop_1220.sh')
p = rep(p, '# #1220 loop on win2: each solve',
        '# #1220 follow-up on win2 (t3b, loop2): push_loop_1220.sh with the grades in loop2/grade, mkrec_loop2_1220.py and loop2/push_far.sh. It was: each solve')
p = rep(p, 'G=$LV/I1220-win2/loop/grade', 'G=$LV/I1220-win2/loop2/grade')
sed_line = ("sed 's/I1220-win2\\/criteria.md sections 10 to 12/I1220-win2\\/criteria.md sections 25 and 26, grades in I1220-win2\\/loop\\/grade/' $RB/mkrec_below216.py > $RB/mkrec_loop1220.py\n"
            "grep -q 'sections 25 and 26' $RB/mkrec_loop1220.py || { echo \"sed did not apply\"; exit 2; }\n")
p = rep(p, sed_line, 'grep -q "sections 25, 26 and 28 to 30" $RB/mkrec_loop2_1220.py || { echo "mkrec_loop2_1220.py is not the loop2 one"; exit 2; }\n')
p = p.replace('$RB/mkrec_loop1220.py', '$RB/mkrec_loop2_1220.py').replace('I1220-win2/loop/push_far.sh', 'I1220-win2/loop2/push_far.sh')
p = rep(p, '"I1220-win2: records and grades of the loop\'s full solves (criteria 25-26)"', '"I1220-win2: records and grades of the loop2 full solves (criteria 25, 26, 28 to 30)"')
p = rep(p, '"I1177-win2/below216_records: the #1220 loop\'s solves that passed (D 75-215)"', '"I1177-win2/below216_records: the #1220 loop2 solves that passed (D 173.5-215.13125)"')
wr('push_loop2_1220.sh', p)
print('ok')
