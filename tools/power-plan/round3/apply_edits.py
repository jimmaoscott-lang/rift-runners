import sys,re
def apply(path, edits):
    s=open(path).read(); t=open(edits).read()
    blocks=re.findall(r'----- FIND this exact text[^\n]*\n(.*?)\n----- REPLACE it with this exact text -----\n(.*?)\n----- END EDIT -----', t, re.S)
    for f,r in blocks:
        assert s.count(f)==1,(path,f[:80]); s=s.replace(f,r)
    open(path,'w').write(s); print(path,len(blocks))
apply(sys.argv[1],sys.argv[2])
