# many.sh: source it (ROOT, TSX, MAP set), then: one WAVES PLAN h1,h2 FROM TO   (Expert, 95% reader, one roll per seed)
one(){ sd=$(seq -s, $4 $5); n=$(( $5-$4+1 )); echo "$(basename $1 .json) $(basename $2 .json) $(ACC=0.95 SEEDS=$sd $TSX plan.mts $2 expert $3 $1 | grep '^{"diff' | N=$n python3 -c "
import sys,json,os
n=int(os.environ['N'])
print(' '.join(f\"{r['h']}:{r['wins'].split('/')[0]}/{n} a{r['anchorAvg']*8/n:.1f}\" for r in map(json.loads,sys.stdin)))")"; }; export -f one
