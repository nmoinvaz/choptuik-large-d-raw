#!/usr/bin/env python3
"""Write ~/out1071/REPORT.md from work/final.json, work/extras.json, issues and the control output."""
import json, collections, subprocess, datetime, re
W = '/home/sprite/out1071/work/'
R = '/home/sprite/w1071'
F = json.load(open(W + 'final.json')); X = json.load(open(W + 'extras.json'))
A = json.load(open(W + 'analysis2_all.json')); PS = json.load(open(W + 'plus_sets.json'))
by = {x['branch']: x for x in F}
exec(open('/home/sprite/out1071/scripts/overrides.py').read())

def git(*a):
    return subprocess.run(['git', '-C', R, *a], capture_output=True, text=True).stdout.strip()

def esc(s): return str(s).replace('|', '\\|').replace('\n', ' ')

def subj(h): return git('log', '-1', '--format=%h %s', h)[:130]

cls_order = ['MISSING', 'PART', 'STALE', 'SCRATCH', 'IN']
cnt = collections.Counter(x['class'] for x in F)
AUTO = json.load(open(W + 'auto_in.json'))
routes = collections.Counter()
for x in F:
    if x['class'] == 'IN':
        o = ('origin/' + x['branch']) in AUTO and AUTO['origin/' + x['branch']]
        if ('origin/' + x['branch']) in O: routes['hand'] += 1
        elif o and o.startswith('every'): routes['subject'] += 1
        elif o and o.startswith('suggest'): routes['identical'] += 1
        else: routes['coverage'] += 1
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
main_sha = '5f6039a5'
L = []
w = L.append

w(f"""# #1071 merge pass, refreshed: which work branches hold results main lacks

Written {now} on the sprite (t5's coordinator task). Read-only: no merges, no commits, no pushes, no posts.
The analysis is a snapshot: `git fetch` at 2026-12-04 23:25 UTC, `origin/main` = `{main_sha}` (the worktree `~/w1071` is detached there). At 00:06 UTC
`origin/main` had moved to `977c17dd` (15 commits, the float64 audit) and one branch had appeared; section 7 lists what that changes. The worktree's
local `main` is an older commit (`34fc08e3`). To reproduce the snapshot exactly, read `origin/main` below as `{main_sha}`.

All files are in `~/out1071`: `branches.csv` (one row per branch), this report, `control/control_output.txt` (the planted control),
`scripts/` (every script), `work/` (the data the tables come from), `api/` (the unauthenticated API responses).

## 1. Result

161 remote branches have a commit whose patch is not in main (`git cherry origin/main <branch>` prints a `+`).
504 branches exist besides main; 128 of them have no commit outside main and 215 more have commits whose patches are all in main
(`work/cherry.tsv`, from the loop in section 8).

| class | branches | `+` commits on them | meaning |
|---|---:|---:|---|""")
meaning = dict(MISSING='main lacks results or tools the branch holds', PART='some of the work is in main, a named piece is not',
               STALE='later main code replaced it (main commit named)', SCRATCH='diagnostic or CI control, no result',
               IN='content is in main, maybe edited')
for c in cls_order:
    w(f"| {c} | {cnt[c]} | {X['plus_per_class'].get(c, 0)} | {meaning[c]} |")
w(f"| total | {sum(cnt.values())} | {sum(X['plus_per_class'].values())} | |")
w(f"""
Each class cites the git command that decided it, in `branches.csv` (`decided_by_command`) and in the tables of sections 4 and 5.
The stack structure matters for reading the MISSING count: 11 branches are the ELL (l = 1) stack, 6 the argument-count stack, 5 the
quad-double family, so the {cnt['MISSING']} MISSING branches carry far fewer independent results than {cnt['MISSING']}. Two branches moved from MISSING or PART to IN after the snapshot (section 7, first item); the table counts them as IN.

Of the {cnt['MISSING'] + cnt['PART']} MISSING and PART branches, `git merge-tree --write-tree origin/main <branch>` is clean for {X['merge_tree'].get('clean', 0)} and
conflicts for {X['merge_tree'].get('conflicts', 0)} (counts of conflicted files are in the paragraphs).
A clean tree merge says nothing about whether hp's Rust still builds: the engine moved to multishoot, see 4.3.

""")
exec(open("/home/sprite/out1071/scripts/table1071.py").read())
w(f"""
## 2. What I did, in order

1. `git fetch origin '+refs/heads/*:refs/remotes/origin/*'` (505 heads at origin, 504 besides main).
2. `git cherry origin/main <b>` on each: 161 with a `+` (the loop in section 8).
3. `scripts/collect2.py` reads, for every file the `+` commits touch, the branch tip, the merge base and main's tip (`git cat-file --batch`)
   and counts how much of what the branch added over its merge base is in main: (a) 7-word shingles, whitespace-normalised, so a re-wrapped
   paragraph still matches (`wrap_prose.py --write` re-wraps notes); against the same file, its rename target, and every text file of
   main; (b) added lines of 16 or more characters, the same way. `scripts/classify.py` turns that into IN (at least 0.90 of the new
   shingles in main), PART (0.35 to 0.90), MISSING (below 0.35) per file and a first suggestion per branch.
4. Three independent checks: `scripts/idcheck.py` (do the python/rust function and class names, `--flags` and note headings the branch adds
   exist in main), `scripts/subjmatch.py` (is there a main commit with the same or a 0.86-similar subject for each `+` commit), and
   `scripts/quoted.py` (are the branch's new decimals, matched on leading 5 or more digits, in main's README, notes, `.md`, `.tex`,
   `findings.csv`, `all_values.csv`, `named_values.csv`).
5. `git merge-tree --write-tree --name-only origin/main <b>` per branch (`scripts/mergetree.py`), and `git grep` of the branch's name in
   main's README, notes, findings.csv, AGENTS.md, proof, matter, paper (is main pointing at the branch).
6. Issue states: `GET /issues/1071` and its comments (2 calls), `GET /issues?state=all&per_page=100` pages 1 to 11 (11 calls; pages 1 to 10 return
   967 issues numbered 1 to 1184, page 11 returns HTTP 422 because GitHub caps this list at 1000 items). One more call listed the
   raw-data repository's root (1000 entries, GitHub's cap). 14 calls in all, under the limit of 50.
7. Classes: 66 branches meet a written rule (every touched file already identical or covered; or every `+` commit has a same-subject
   commit in main; or code and docs are at least 0.85 covered and at least 0.85 of the new identifiers are in main). The other 95 I
   read by hand (commit messages, the notes' verdict tables, `git grep` of main for the branch's distinctive names) and decided in
   `scripts/overrides.py`, which also holds each note and deciding command. `scripts/assemble.py` joins everything into `branches.csv`.
   The classifier's first suggestion changed for {sum(n for k, n in X['crosstab'].items() if k.split('->')[0] != k.split('->')[1])} of 161
   branches after reading (crosstab in section 3).

## 3. Error bars and cross-checks (what each is)

* **Shingle coverage** is a ratio of counts, not an estimate: it has no ± . Its cuts (0.90, 0.35) are my choices. The spread of the first
  suggestion over the choices is an *estimator range*, not a bound:

| cut (IN at least, MISSING below) | MISSING | PART | IN |
|---|---:|---:|---:|""")
for k, v in X['sens'].items():
    w(f"| {k.replace('HI=', '').replace(',LO=', ', ')} | {v.get('MISSING', 0)} | {v.get('PART', 0)} | {v.get('IN', 0)} |")
w(f"""
  The MISSING count is stable (77 to 78); the IN/PART boundary is not (19 to 32 IN), which is why I read the borderline branches.
  Source: `scripts/extras.py`, `work/extras.json`.
* **Cross-check by independent signals** (they share no code with the shingle test except reading the same blobs): of the {X['agree']['MISSING total']} final
  MISSING branches, {X['agree']['MISSING: code/doc coverage < 0.35']} have code/doc coverage below 0.35, {X['agree']['MISSING: identifiers in main < 0.6']} have under 0.6 of
  their new identifiers in main, {X['agree']['MISSING: no + commit has a same-subject commit in main']} have no `+` commit with a same-subject commit in main. Of the {X['agree']['IN total']} final IN branches,
  {X['agree']['IN: code/doc coverage >= 0.85 (or no code/doc)']} have code/doc coverage of at least 0.85, {X['agree']['IN: identifiers in main >= 0.85 (or none)']} have at least 0.85 of their identifiers in main, and
  {X['agree']['IN: every + commit has a same-subject commit in main']} have a same-subject main commit for every `+` commit. The IN branches below those marks were decided by another test: {routes['subject']} by same-subject main commits (rebased with edits) and {routes['hand']} by hand
  (`layer-a-cert-m`, `layer-a-cert-m5`, `layer-a-lemmas-m`, `loader-fix`, `mixed-precision`, `mode-count`, `layer-b-docs`, `hp-recip-md`, `i1124-resid`, each with a main commit named in section 5, and `i1175-audit` and `i1178-kstar-gain`, which main merged after the snapshot).
* **Planted control** (section 6): the new file is MISSING, the edited cherry-pick is IN at 0.97, and two heavier edits (every 10th and 4th
  word replaced) are not IN (0.30 and 0.00). That bounds what the IN cut can mistake: three edited phrases (30 of 1098 shingles)
  are IN; one of every 10 words is not.
* **Blind spots**: a branch whose content moved to another file under another wording passes as MISSING in the shingle test and is
  caught only by the identifier and subject tests; the identifier test reads only python, rust, `--flags` and markdown headings
  (not lean, shell or C); `quoted.py` counts constants both texts share (a published value) as quoted, so its ratio is an upper bound
  on how much of the branch's own result main quotes; the paragraphs name the numbers main lacks.
* Crosstab, classifier suggestion -> final class: {', '.join(f'{k}: {n}' for k, n in X['crosstab'].items())}.
""")

# ------------------------------------------------------------------------------------------------ section 4
w("## 4. MISSING and PART\n")
w("Stacks first (one paragraph each, members in a table), then single branches. `+n` is the number of commits whose patch is not in main; "
  "`conflicts` is the number of conflicted files in `git merge-tree --write-tree origin/main <branch>` (0 = clean). "
  "\"Quoted\" is `scripts/quoted.py`: new decimals of the branch's documents found in main / all such decimals.\n")

def head(x):
    st = x['issue_state'] or 'no issue named'
    return f"last {x['last_date']}, +{x['n_commits']}, {st}"

def merge_line(x):
    if x['conflicts'] == 0: return "Merge: `merge-tree` clean."
    f = ", ".join(x['conflicted'][:5]) + (", ..." if len(x['conflicted']) > 5 else "")
    return f"Merge: {x['conflicts']} conflicted file(s): {f}."

def quote_line(x):
    s = f"Quoted in main: {x['numbers_in_main']} number tokens"
    if x['cited_in_main']:
        s += f"; main cites the branch by name ({x['cited_in_main']} line(s), e.g. `{esc(x['cites'][0])[:150]}`)"
    if x['lacking_ex']:
        s += "; new numbers main lacks, e.g. " + ", ".join(f"`{a}`" for a, b in x['lacking_ex'][:2])
    return s + "."

def hp_note(x):
    mf = " ".join(x['missing_files'])
    if 'hp/src/' in mf or x['branch'] in ('wip/i1153-pilot',):
        return " Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are."
    return ""

def stack_section(group, title, extra):
    mem = [x for x in F if x['group'] == group]
    union = set()
    for x in mem: union |= set(PS['origin/' + x['branch']])
    w(f"### {title}\n")
    w(extra + "\n")
    w(f"The {len(mem)} branches hold {len(union)} distinct unmerged commits between them.")
    left = set(union); cover = []
    while left:
        b = max(mem, key=lambda x: len(left & set(PS['origin/' + x['branch']])))
        cover.append(b['branch']); left -= set(PS['origin/' + b['branch']])
    w(f"A smallest set of members holding all of them (greedy): {', '.join('`'+c+'`' for c in cover)}.")
    iss = collections.OrderedDict()
    for x in mem:
        for t in x['issue_state'].split():
            iss[t] = 1
    w("Issues named by the members (state): " + ", ".join(sorted(iss, key=lambda t: int(re.sub(r'\D', '', t.split(':')[0]) or 0))) + ".\n")
    w("| branch | last | +commits | commits not on the largest member | issues | conflicts | quoted |")
    w("|---|---|---:|---:|---|---:|---|")
    top = max(mem, key=lambda x: x['n_commits'])
    for x in sorted(mem, key=lambda x: -x['n_commits']):
        own = len(set(PS['origin/' + x['branch']]) - set(PS['origin/' + top['branch']]))
        sts = [t.split(':')[1] for t in x['issue_state'].split() if ':' in t]
        w(f"| `{x['branch']}` | {x['last_date']} | {x['n_commits']} | {own} | {len(sts)} named ({sts.count('open')} open, {sts.count('closed')} closed) | {x['conflicts']} | {x['numbers_in_main']} |")
    w("")
    return mem

stack_section('ELL stack', "4.1 The l = 1 (ELL) stack: MISSING",
    "**What it holds.** The l = 1 growth-rate work of #1025 and its children (#1085 L1_BRANCH_OVERLAP, #1101 weak directions, #1102 ellrs, "
    "#1103 spectrum and strip, #1105 u0, #1111 stage 2 / ELL_ORTH, #1115 eigenvalues without det M / ELL_EIG, #1116 collocation / ELL_COLL). "
    "The five largest members touch 50 files; 46 are absent from main and 4 (`matter/ELL.md`, `solver/matter/dss_ell.py`, `ell_refine.py`, "
    "`data/ell0_validation.jsonl`) exist in main and are edited. Absent: `matter/ELL_EIG.md`, `ELL_COLL.md`, `ELL_ORTH.md`, "
    "`solver/matter/SPEED_ELL1.md`, `notes/L1_BRANCH_OVERLAP.md`, `ell_delta.py`, `ell_dd.py`, `ell_ddm.py`, `ell_fastm.py`, `ell_eigs.py`, `ell_leap.py`, `ell_lam.py`, "
    "`d18_secant.py`, `ell_eig.py`, `ell_coll.py`, `ell_orth.py`, `i1101_weakdir.py`, `i1103_*.py`, `i1105_u0.py`, `data/ell_lam_highD.json`, and the Rust crate "
    "`solver/matter/ellrs` (11 files). The merge base is `b2a9b188` (2026-11-19, 1389 commits behind main). `matter/ELL_EIG.md` says \"closed out on 2026-11-29 "
    "(numerical evidence)\"; `ELL_COLL.md` has its results in section 7 and proposed text for `matter/ELL.md` in section 10. "
    "The branches' own numbers are absent from main (table column 'quoted': the few hits are constants the notes share with main). "
    "**Merging**: every member is clean in `merge-tree` (the files are new or edit four files main has).")

stack_section('argcount stack', "4.2 The argument-count stack (#995, #1021, #1076, #1080, #1084): MISSING",
    "**What it holds.** `solver/inner_stokes/argcount.py` (adaptive winding count of the selection multiplier's zeros; 686 added lines), "
    "`argcount_merge.py`, `argcount_samebits.py`, `inner_mp.py`, `value_mp.py`, `zero_mp.py`, `value_mp_floor_check.py`, `start_path.py`, and "
    "`notes/EXCITED_ZEROS_M3.md` (its title: b11-15's +1 undecided, no M = 5 solution at either radius). None of these exists in main "
    "(`git ls-tree -r --name-only origin/main | grep -E 'argcount|value_mp|inner_mp|zero_mp|start_path|EXCITED_ZEROS_M3'` prints nothing). "
    "`feat/inner-mp` and `wip/value-mp-floor` carry the same 39 commits; `argcount-m3-bounds` and `excited-zeros` are subsets of them. "
    "**Merging**: clean in `merge-tree` (new files).")

qd_conf = '%d to %d' % (min(x['conflicts'] for x in F if x['group'] == 'qd family'), max(x['conflicts'] for x in F if x['group'] == 'qd family'))
stack_section('qd family', "4.3 The quad-double horizon family (2026-10-25 to 11-02): MISSING, cited by main",
    "**What it holds.** `Solver.residual_qdh` and `QdhSolver` (the residual's horizon block in quad-double), `residual_qd`, `scan_hp.py --qdh --pin_*`, "
    "`qdh_check.py`, `qdh_diag.py`, `qdh_delta_check.py`, `qdh_corrector_test.py`, `predictor_diag.py`, `corrector_diag.py`, `full_step_check.py`, "
    "and raw logs `hp/data/large_d/t69`, `t71`, `t73` (committed before the raw-data repository took raw output, which is why `qd-mac` has 607 files, 530 of them "
    "binary). Main has none of the code (`git grep -l -E 'residual_qdh|full_step_check|predictor_diag' origin/main -- hp` finds nothing; only "
    "`stall_margin.py` mentions `QdhSolver`), but `notes/QUAD_DOUBLE.md` cites the branch's commits (`be10434`, `37468e6`, `dd0186e`, `0129a65`) as where "
    "the code lives. `claude/qd-mac-on-main` (+44) contains `claude/qd-horizon-on-main`, `wip/qd-mac` and `wip/qd-horizon`; `wip/t101-mac` adds one commit, `0129a65a` \"scan_hp: a solve that raises on the predicted state is a failed step\" (cited by main's QUAD_DOUBLE.md line 982). "
    "**Merging**: " + qd_conf + " conflicted files (hp/src and driver files that main rewrote). Two things block a plain merge: hp's engine moved to multishoot, and "
    f"the commits carry `Co-Authored-By` trailers ({', '.join(f'{k} {v}' for k, v in X['coauthored'].items() if k in ('claude/qd-mac-on-main','wip/qd-horizon','wip/qd-mac','wip/t101-mac','claude/qd-horizon-on-main'))} commits), which AGENTS.md forbids; rewording them changes "
    "the hashes main's QUAD_DOUBLE.md cites. The cheapest way to keep the citations true is to leave the branch as the archive and say so in the note.")

# single MISSING by theme
mem_groups = {'ELL stack', 'argcount stack', 'qd family'}
singles = [x for x in F if x['class'] == 'MISSING' and x['group'] not in mem_groups]
theme = [
    ("4.4 Results in notes (large-D quest, low D, mode counts, Pade, lean): MISSING",
     ['wip/i668', 'wip/lowd-sonic', 'wip/large-d-inner', 'wip/large-d-factored', 'wip/lit-gaps-eeg', 'wip/lit-gaps-larged', 'wip/gpu-feasibility',
      'wip/mode-horizon-1083', 'wip/i1078-dm', 'wip/i1131-connection', 'wip/i1153-lowerD', 'wip/i1162', 'wip/i1163', 'wip/i1129-factored',
      'wip/i1098-sing', 'wip/i1153-pilot', 'feat/i1153-tilt', 'wip/i1125-fit', 'wip/i1161-extrap-start', 'wip/i1127-ell-mc', 'wip/i1156-ellcollapse',
      'wip/qd-mode-1082', 'feat/mode-equil', 'wip/i1154-xi', 'wip/i1135-prop3u', 'wip/i1135-breakfix']),
    ("4.5 Tools and options from single tasks: MISSING",
     ['wip/i744', 'wip/i800', 'wip/xf-884', 'wip/xf-900', 'wip/xf-902', 'wip/m752-854', 'wip/i259', 'hp/mixed-corrector', 'fix/project-start-pred',
      'wip/i713-subagent', 'feat/jet-run-sizes', 'wip/f64-residual', 'wip/ac38-subagent', 'wip/ac53-subagent']),
]
seen = set(); printed = {}
for title, names in theme:
    w(f"### {title}\n")
    for n in names:
        x = by[n]; seen.add(n)
        if x['note'] in printed:
            w(f"**`{n}`** ({head(x)}). Same files and note as `{printed[x['note']]}` above (it holds {by[printed[x['note']]]['n_commits']} commits, this branch {x['n_commits']}). {merge_line(x)} Decided by: `{x['cmd']}`.\n")
            continue
        printed[x['note']] = n
        w(f"**`{n}`** ({head(x)}). {x['note']} {merge_line(x)} {quote_line(x)}{hp_note(x)} Decided by: `{x['cmd']}`.\n")
rest = [x for x in singles if x['branch'] not in seen]
if rest:
    w("### 4.6 Other MISSING\n")
    for x in rest:
        w(f"**`{x['branch']}`** ({head(x)}). {x['note']} {merge_line(x)} {quote_line(x)}{hp_note(x)} Decided by: `{x['cmd']}`.\n")

w("### 4.7 PART\n")
for x in [y for y in F if y['class'] == 'PART']:
    w(f"**`{x['branch']}`** ({head(x)}). {x['note']} Missing files: {', '.join('`'+f+'`' for f in x['missing_files'][:6]) or 'see note'}"
      f"{' (+' + str(len(x['missing_files']) - 6) + ' more)' if len(x['missing_files']) > 6 else ''}. {merge_line(x)} {quote_line(x)}{hp_note(x)} "
      f"Decided by: `{x['cmd']}`" + (f"; main: {', '.join(subj(h) for h in x['by'][:2])}" if x['by'] else '') + ".\n")

# ------------------------------------------------------------------------------------------------ section 5
w("## 5. The rest: IN, STALE, SCRATCH\n")
w("`branch | class | last | +commits | why, and the main commit(s) | deciding command`. IN rows decided by the written rule carry the generic "
  "`git diff --stat` of the files they touch; the three tests behind them are in `branches.csv` (`auto_suggestion`) and `work/`.\n")
w("| branch | class | last | + | why / main commit | command |")
w("|---|---|---|---:|---|---|")
for c in ('STALE', 'SCRATCH', 'IN'):
    for x in [y for y in F if y['class'] == c]:
        bm = ""
        if x['by']:
            bm = " [" + "; ".join(subj(h) for h in x['by'][:2]) + "]"
        w(f"| `{x['branch']}` | {c} | {x['last_date']} | {x['n_commits']} | {esc(x['note'])[:260]}{esc(bm)[:210]} | `{esc(x['cmd'])[:170]}` |")

# ------------------------------------------------------------------------------------------------ section 6
ctl = open('/home/sprite/out1071/control/control_output.txt').read()
w(f"""
## 6. Acceptance control (planted)

Built in a separate clone (`~/out1071/ctl_repo`, `git clone --shared` of the object store, refs local to it; nothing was written to this
repository's refs) from `origin/main` `{main_sha}`: branch `ctl/1071-control` at `15921653` (the parent of main's `7f8dce1f`; main is 6 commits ahead of it) with two commits:

1. `6751359e` adds `notes/CTL_1071_NEW.md`, 9 lines of planted prose that exist nowhere in main.
2. `bf51e614` is `git cherry-pick -n 7f8dce1f` (main's `hp/freezing_cut.py` and `hp/data/freezing_cut.csv`) with three wording edits
   ("Freeing" -> "Releasing", "about" -> "roughly", "is not computed" -> "is interpolated, not computed", "a clone" -> "a local clone").
   Its patch id differs from main's, so `git cherry` prints `+`.

Planted failures that must not read IN: `ctl/1071-mut10` (the same cherry-pick with every 10th word replaced) and `ctl/1071-mut4` (every 4th);
`ctl/1071-plain` is the unedited cherry-pick, which `git cherry` prints as `-`.

| branch | commit | file | classifier | coverage | expected | pass |
|---|---|---|---|---:|---|---|
| ctl/1071-control | `6751359e` new file | `notes/CTL_1071_NEW.md` | MISSING | 0.00 (169 shingles, 0 in main) | MISSING | yes |
| ctl/1071-control | `bf51e614` edited cherry-pick | `hp/freezing_cut.py` | IN | 0.97 (1068 of 1098) | IN | yes |
| ctl/1071-control | `bf51e614` edited cherry-pick | `hp/data/freezing_cut.csv` | IN | 1.00 (same blob) | IN | yes |
| ctl/1071-mut10 | `87ed5d11` | `hp/freezing_cut.py` | MISSING | 0.30 (330 of 1096) | not IN | yes |
| ctl/1071-mut4 | `fdc8a4a2` | `hp/freezing_cut.py` | MISSING | 0.00 (0 of 1096) | not IN | yes |
| ctl/1071-plain | `8eec9af7` | (none) | no `+` commit | | `-` in `git cherry` | yes |

Full output: `control/control_output.txt` (`git cherry` lists, then `scripts/control_report.py` and `scripts/classify.py --files` on
`work/ctl_analysis.json`). The commands to rebuild it are in section 8.

## 7. Discrepancies

""")
disc = []
disc.append("**Changes after the snapshot (fetch 23:25 UTC, rechecked 2026-12-05 00:06 UTC).** `origin/main` moved from `5f6039a5` to `977c17dd` by 15 commits (the float64 audit: `ee384357` ... `977c17dd`, and `ceb2298a` kstar_gain.py). "
            "That merged two branches I had as unmerged: `wip/i1175-audit` (read MISSING; its files are now byte-identical to main's) and `wip/i1178-kstar-gain` (read PART; `ceb2298a` is its commit). Both are IN in `branches.csv`, with the snapshot class in the note. "
            "`git cherry origin/main <b>` was repeated for all 161 branches against the later state: no other branch's `+` set changed. One branch is new and is **not classified**: `wip/i1178-b` (2 commits made 23:54 and 23:55 UTC: "
            "`export_lowD.py: a record with a long series tail is not a value`, `export_delta_all.py: first-order err_kinds no longer say bound`; 11 files differ from main). "
            "My refs `origin/*` now show the later state (a second `git fetch` updates them opportunistically); the work files are the snapshot's.")
disc.append("**#1071's body against main.** The body names `wip/od-broyden`, `wip/inexact-newton`, `wip/plan-auto` as holding LARGE_D_WALL findings main lacks. "
            "Main has all three: Broyden's updates (`notes/LARGE_D_WALL.md` line 1403, commit `cf859b8b`), \"Lower-precision Newton matrices: valid only where they save nothing\" (line 1282) and "
            "\"The Taylor order by the cost of planned steps\" (line 1386). The branches' patches differ from main's only by edits (`od-broyden`: identifiers 34/34 in main, every `+` commit has a same-subject "
            "main commit; `inexact-newton`: 28/28; `plan-auto`: 64/66). All three are IN. `wip/exact-recip-1043-4204c9f9` is IN as well: `--od_start_F` is in main (`82cf936f`), with `EXACT_RECIP.md` (`394c9f2d`).")
disc.append("**#1071 is open with no comment and no acceptance table** (`api/i1071.json`: comments 0, updated 2026-11-22). Its \"about 35 branches\" is the count for branches touched since 2026-11-12; "
            "the same `git cherry` over every remote branch gives 161.")
disc.append(f"**Closed issues with unmerged results.** {len(X['closed_only'])} MISSING or PART branches name only closed issues: {', '.join('`'+k+'`' for k in X['closed_only'])}. "
            "Closing the issue did not bring the branch's result into main. Another "
            f"{len(X['no_issue'])} name no issue: {', '.join('`'+k+'`' for k in X['no_issue'])}.")
cit = X['cited']
disc.append("**Main cites branches as the home of code it lacks.** " + "; ".join(f"`{k}` ({v[0]} line(s))" for k, v in cit.items()) +
            ". Examples: `notes/LOW_D.md:526` says `feat/jet-run-sizes` keeps the jet sizes; `notes/OCTO_DOUBLE.md:250` says `hp/mixed-corrector` is \"not merged\"; "
            "`notes/CRAWL.md` says `wip/m752-854 394e45b0, not merged`; `notes/FACTORED_HORIZON.md:332` quotes runs of `--ks_w` on `wip/i744`, and main has no `ks_w`. "
            "Deleting these remote branches (#1071's step 5) would leave those citations pointing nowhere.")
disc.append("**A re-quote that differs from main.** `wip/pade-duals-requote` (`61639afd`) gives the P_gap lower end 2.2e-7 in `notes/PADE_FAR_END.md`; main's `0fb2d03b` gives 6.2e-7 "
            "(`git show origin/main:notes/PADE_FAR_END.md | grep -n 'P_gap | P_hi/P_lo'`, line 870). Main's value follows a full double-double rerun, so the branch is STALE, not a competing result.")
disc.append("**Commit trailers.** AGENTS.md forbids `Co-Authored-By` lines; "
            + ", ".join(f"`{k}` ({v})" for k, v in X['coauthored'].items()) + " carry them in commits that are not in main. Merging by rebase would carry the trailers in unless reworded.")
disc.append("**Numbers in commit messages that are not issues of this repository.** `#22` (`claude/qd-*-on-main`: \"multidouble's (PR #22\"), `#65` (`wip/qd-mode-1082`: \"multishoot#65\"), `#194` (`wip/hp-adopt-md`: \"nmoinvaz/multidouble#194\"), "
            "`#209` and `#210` (`wip/i1119-relax`: \"multidouble#209\", \"multidouble PRs #209, #210\") are pull requests of the multidouble and multishoot repositories. They are not in the API's list of 967 issues of this repository "
            "and `branches.csv` shows them as `not-in-API-list`. `notes/ISSUE_NUMBERS.md` maps the old numbers #22, #65, #194, #209, #210 to other tasks (#310, #346, #419, #426, #427); those mappings do not apply to these references.")
disc.append("**The issue list has 217 numbers missing** (1184 numbers, 967 returned): `notes/ISSUE_NUMBERS.md` says tasks without comments were made again under new numbers on 2026-11-10. "
            "A `#n` in a commit older than that day can therefore name a task under its old number. The two such numbers on MISSING/PART-adjacent branches, #242 (`wip/i252`, \"Make modecount_wind check every interval of an edge\") and #259 (`wip/i259`, \"Compute modecount_cx's series terms in quad-double\"), "
            "exist as closed issues whose titles fit the branches.")
disc.append("**Local `main`** in the worktree repository is `34fc08e3` (2026-12-02), not origin's `5f6039a5`: a `git cherry main <b>` run there would over-report.")
for i, d in enumerate(disc, 1): w(f"{i}. {d}")

w(open('/home/sprite/out1071/scripts/sec8.txt').read().replace('@MISSING@', str(cnt['MISSING'])))
text = "\n".join(L)
ren = [("## 2. What I did, in order", "## 5. What I did, in order"), ("## 3. Error bars and cross-checks", "## 6. Error bars and cross-checks"),
       ("## 4. MISSING and PART", "## 2. MISSING and PART"), ("## 5. The rest: IN, STALE, SCRATCH", "## 3. The rest: IN, STALE, SCRATCH"),
       ("## 6. Acceptance control (planted)", "## 4. Acceptance control (planted)"),
       ("### 4.1 ", "### 2.1 "), ("### 4.2 ", "### 2.2 "), ("### 4.3 ", "### 2.3 "), ("### 4.4 ", "### 2.4 "), ("### 4.5 ", "### 2.5 "),
       ("### 4.6 ", "### 2.6 "), ("### 4.7 ", "### 2.6 "),
       ("in the tables of sections 4 and 5", "in the tables of sections 2 and 3"), ("see 4.3.", "see 2.3."),
       ("(crosstab in section 3)", "(crosstab in section 6)"), ("**Planted control** (section 6)", "**Planted control** (section 4)"),
       ("each with a main commit named in section 5", "each with a main commit named in section 3")]
for a_, b_ in ren:
    assert a_ in text or a_ == '### 4.6 ', a_
    text = text.replace(a_, b_)
import re as _re2
parts = _re2.split(r'(?m)^(?=## )', text)
pre, secs = parts[0], parts[1:]
secs.sort(key=lambda s: int(_re2.match(r'## (\d+)\.', s).group(1)))
text = pre + "".join(secs)
open('/home/sprite/out1071/REPORT.md', 'w').write(text)
L = [text]
print(len("\n".join(L)), "bytes")
