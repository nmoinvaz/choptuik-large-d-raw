"""verbose.py ARGS: form_s.py ARGS with every Newton step of every solve printed (newton_o_s's verbose, which release_ls
turns off). The numbers are form_s.py's own."""
import sys

import form_s

solve = form_s.newton_o_s


def loud(*args, **kw):
    kw["verbose"] = True
    return solve(*args, **kw)


form_s.newton_o_s = loud
sys.exit(form_s.main())
