import json
d = json.load(open('assets/kjv.json', encoding='utf-8'))
books = 'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
assert len(d) == 66 and all(b in d for b in books), 'missing book'
ch = sum(len(d[b]) for b in books)
vs = sum(len(c) for b in books for c in d[b])
empty = [(b, i+1, j+1) for b in books for i, c in enumerate(d[b]) for j, v in enumerate(c) if not str(v).strip()]
print('chapters', ch, '(dapat 1189)')
print('verses', vs, '(dapat 31102)')
print('empty verses', empty[:10])
