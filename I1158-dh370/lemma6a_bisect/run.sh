#!/bin/bash
# lemma 6a on the stored box at the commit before the la switch (618697c8) and at it (1f88b37a), and at main with the stored box
export OPENBLAS_NUM_THREADS=1
for c in 618697c8 1f88b37a; do
  cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/l6a_$c/solver/proof || exit 9
  cp /home/nathan/Source/choptuik-1158/solver/proof/lemma6_path_box_1e-9.json . 2>/dev/null
  nice -n 10 /home/nathan/Source/venv-i800/bin/python lemma6_jump.py --box=lemma6_path_box_1e-9.json --json=/home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/jump_stored_box_$c.json > /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/jump_stored_box_$c.log 2>&1
  echo "$c exit $?" >> /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/exits.txt
done
cd /home/nathan/Source/choptuik-1158/solver/proof
nice -n 10 /home/nathan/Source/venv-i800/bin/python lemma6_jump.py --box=lemma6_path_box_1e-9.json --json=/home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/jump_stored_box_main.json > /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/jump_stored_box_main.log 2>&1
echo "main exit $?" >> /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/exits.txt
touch /home/nathan/Source/choptuik-large-d-raw/I1158-dh370/lemma6a_bisect/done.txt
