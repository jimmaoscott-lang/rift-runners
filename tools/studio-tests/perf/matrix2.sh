for r in 1 4 6; do for s in last bonus3; do python3 measure.py $r $s 60 _fix > logfix_${s}_$r.txt 2>&1; done; done
echo done > matrix2.done
