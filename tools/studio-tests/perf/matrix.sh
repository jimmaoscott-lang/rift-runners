for r in 1 4 6; do for s in mid last bonus1 bonus3; do python3 measure.py $r $s 60 > log_${s}_$r.txt 2>&1; done; done
echo done > matrix.done
