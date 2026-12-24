"""Look-alike lists made by rule (trial, Dec 24). No word list by hand and no look at the test readings.
Rules: V = the short vowel or vowel with r of each main part (prefix and ending left alone) read as another one;
R = a flipped r in per-, pre-, pro-; F = the last sound swapped (root words that end in one consonant); D = a sound dropped (ex- as es-, r or l out of a blend);
T = the word's own two tap choices."""
import json, re, os
ENDS = {'tion','sion','ture','able','ible'}
PRE = {'in','ex','re','pre','per','con','dis','sub','pro','ad','af','un','mis','de','di','e','a','en','im','inter','contra','ter','tra','ni','at','ob','son'}  # son: the weak middle of reasonable
SHORT = 'aeiou'
SWAPF = {'t':'d','d':'t','p':'b','b':'p','m':'n','n':'m','k':'g','g':'k'}
def swaps(t):
    m = re.search(r'(ar|er|ir|or|ur)(?=[^aeiou]|$)', t)
    if m:
        own = {'ir':'er','ur':'er'}.get(m[1], m[1])
        return [t[:m.start()] + r + t[m.end():] for r in ('ar','er','or') if r != own]
    m = re.fullmatch(r'([^aeiou]*)([aeiou])([^aeiouy]+)', t)   # closed, one short vowel
    if m: return [m[1] + v + m[3] for v in SHORT if v != m[2]]
    m = re.fullmatch(r'(per|pre|pro)(.+)', t)   # one tile that holds the prefix too (predic)
    return [m[1] + x for x in swaps(m[2])] if m else []
def make(word, tiles, options, kinds='VRFDT'):
    out = []
    def add(s):
        s = s.lower()
        if s != word and s not in out and re.fullmatch('[a-z]+', s): out.append(s)
    body = [i for i, t in enumerate(tiles) if t not in ENDS]
    main = [i for i in body if tiles[i] not in PRE or len(body) == 1] or body[-1:]
    put = lambda i, x: add(''.join(tiles[:i]) + x + ''.join(tiles[i+1:]))
    if 'V' in kinds:
        for i in main:
            for x in swaps(tiles[i]): put(i, x)
    if 'R' in kinds:
        for i in body:
            f = {'per':'pre','pre':'per','pro':'por'}.get(tiles[i][:3])
            if f: put(i, f + tiles[i][3:])
    if 'F' in kinds and tiles[-1] not in ENDS and re.search(r'([aeiou]|r)[tdpbmnkg]$', word): add(word[:-1] + SWAPF[word[-1]])
    if 'D' in kinds:
        for i in body:
            if tiles[i] == 'ex': put(i, 'es')
        for i in main:
            m = re.match(r'([^aeiou]+?)[rl]([aeiou].*)', tiles[i])
            if m: put(i, m[1] + m[2])
    if 'T' in kinds:
        for o in options: add(o)
    return out
if __name__ == '__main__':
    L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'levels.json')))
    for w in L['w7-l4']:
        if w['kind'] == 'real': print(w['w'], '|'.join(w['tiles']), '->', ' '.join(make(w['w'], [t.lower() for t in w['tiles']], w['options'])))
