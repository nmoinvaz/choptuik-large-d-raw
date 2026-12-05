# I1071-dh170/qdh_assessment: lists behind the assessment of the quad-double horizon family (#1071, last stack)

Machine: dh170, Linux x86-64. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1071. Date: 5 Dec 2026 (UTC).
Code repository at main 3646928c; tips claude/qd-mac-on-main b7fa1eb2 and wip/t101-mac 0129a65a. Read-only git, no build.

| file | what |
|---|---|
| `commands.sh` | the git commands, in order |
| `commits.txt` | the 45 non-merge commits not on main: hash, date, subject, code files, number of data files |
| `merge_tree_claude_qd-mac-on-main.txt`, `merge_tree_wip_t101-mac.txt` | `git merge-tree --write-tree --name-only` against main: 7 and 8 conflicted files |
| `data_added_by_branch.txt` | the 648 files under hp/data that the branch adds (570 are byte-identical to raw-repository files) |
| `data_only_on_branches.txt` | the 78 of them that are in neither the raw repository nor main (0.89 MB) |
