# bump213: bit checks of 213ce8e13 (hp on multidouble 7.3.0, multishoot 7.1.0), stopped

Machine dh370 (Fedora, i7-8700, avx2). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1236.
Build: worktree of 213ce8e13, low-memory recipe, build.log (start 15:21, end 15:35 UTC, 14 min 32 s, max RSS of the largest process 4.9 GB).
Stopped 2026-12-10 17:20 UTC on t5's order (17:19 UTC): crate bumps no longer get bit checks on our machines (AGENTS.md 9489757e2); main's daa89a61a has the same hp/src and Cargo files.
Seven of nine checks ran and finished; block_pivot was killed after 150 s (by its own pid); block_link did not start. exit_codes.txt has the seven.
The references are from raw main d439e4905 (script run_bump213.sh in the work directory, copied here).
