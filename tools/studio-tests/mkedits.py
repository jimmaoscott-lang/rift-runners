"""Writes FIND/REPLACE blocks from BASE file to TESTED file. mkedits.py BASE TESTED REL OUT TITLE"""
import difflib,sys
base,tested,rel,out,title=sys.argv[1:]
src=open(base,encoding='utf-8').read(); A=src.split('\n'); B=open(tested,encoding='utf-8').read().split('\n')
ops=[list(o[1:]) for o in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if o[0]!='equal']
def grow(o):
    i,j,k,l=o
    while True:
        t='\n'.join(A[i:j])
        if j>i and ('\n'+t+'\n') and src.count(t)==1 and t.strip() and len(t)>25: return [i,j,k,l]
        if i>0: i-=1;k-=1
        if '\n'.join(A[i:j]).strip() and src.count('\n'.join(A[i:j]))==1 and len('\n'.join(A[i:j]))>25: continue
        if j<len(A): j+=1;l+=1
ops=[grow(o) for o in ops]; ops=[o if any(x.strip() for x in B[o[2]:o[3]]) else [o[0]-1,o[1],o[2]-1,o[3]] for o in ops]; m=[] # l>k: never an empty REPLACE
for o in ops:
    if m and o[0]<=m[-1][1]+1: m[-1]=[m[-1][0],max(o[1],m[-1][1]),m[-1][2],max(o[3],m[-1][3])]
    else: m.append(o)
t=f'EDITS FOR {rel}\n{title}\n{len(m)} blocks. Apply them in order. Each FIND appears once in the file.\n'
for n,(i,j,k,l) in enumerate(m,1):
    f='\n'.join(A[i:j]); assert src.count(f)==1,(n,f[:80])
    t+=f'\n===== EDIT {n} =====\n----- FIND this exact text -----\n{f}\n----- REPLACE it with this exact text -----\n'+'\n'.join(B[k:l])+'\n----- END EDIT -----\n'
open(out,'w',encoding='utf-8').write(t); print(rel,len(m),'blocks')
