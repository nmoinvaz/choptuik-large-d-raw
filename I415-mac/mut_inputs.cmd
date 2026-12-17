# from solver/proof/ of choptuik-large-d at 2955545e; RAW = a clone of choptuik-large-d-raw; C = the common arguments:
# C = --M=5 --h=1e-18 --x=2.71857918921174241298383648012843280883,0.99922840320656778341382852244561290493,0.14920357491144750568385993252030607895,0.01471905249025135288037099322184756733,0.00840534690576166107173716067740959800,0.00147034518159157802673581431742815600 --runsdir=RAW/I38-macm3/lemma6b1_runs_M5_cert --inputs=RAW/I39-mac/disc_inputs
# Each must fail (exit 3), with the reason given; written before the runs.
python3 lemma6b1_cover_M.py recheck $C --mutate=drop:9,5 --only=9 --discs=5     # no inputs for disc (9, 5)
python3 lemma6b1_cover_M.py recheck $C --mutate=centre:0,10 --only=0 --discs=10  # its centre ball does not contain its centre
python3 lemma6b1_cover_M.py recheck $C --mutate=w:17,3 --only=17 --discs=3      # its w ball does not contain W0 (p^_1 +- h)
python3 lemma6b1_cover_M.py recheck $C --mutate=box0:0 --only=0 --discs=0       # disc 0's box does not contain the ray's set
python3 lemma6b1_cover_M.py recheck $C --mutate=lam:17,3 --only=17 --discs=3    # Lam is not the stored one
