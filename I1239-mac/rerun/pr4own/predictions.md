# PR 4 rerun on its own build (ce73e5ba8, rebased on main 0c3698db6 with multidouble 7.3.0, multishoot 7.1.0)

Written before the build. The rerun of PR 4 on the stack's top build stopped: PR 4's driver.py reads newton_loop's
observer tuple as 4 values and PR 5's kernel gives 5 (`../pr4/tuple_probe.log`: ValueError, too many values to
unpack), so every handover to Newton failed there (`../pr4/lm.log`, delta: no handover, 3 LM records). On PR 4's own
build the predictions are the first run's: lm_check delta within the bound (2 LM steps then Newton, dDelta 0), far
exit 1 by the Python loop's stall (rust converged to the stored root); mutate_jac and mutate_state exit 1;
pinned_route as before.
