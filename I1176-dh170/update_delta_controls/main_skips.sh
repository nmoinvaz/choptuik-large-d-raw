cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/wt_main/hp
for m in chain projector qd_neighbours one_sided cut_qd cut_pinned; do
  nice -n 10 ~/Source/choptuik-1169-bump-venv/bin/python export_delta_all.py ~/Source/raw-pinned --verify --mutate=$m > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/main_skip_$m.log 2>&1
  echo "$m exit $? : $(tail -1 /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/main_skip_$m.log | cut -c1-160)" >> /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/main_skips.out
done
echo done >> /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/main_skips.out
