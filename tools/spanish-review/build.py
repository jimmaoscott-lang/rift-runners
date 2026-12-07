import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
d = json.load(open('dump.json'))
wb = Workbook()
head = Font(bold=True, color='FFFFFF'); fill = PatternFill('solid', fgColor='1F4E78')
wrap = Alignment(wrap_text=True, vertical='top')
def sheet(ws, cols, widths, rows):
    ws.append(cols)
    for c in ws[1]: c.font = head; c.fill = fill; c.alignment = wrap
    for r in rows: ws.append(r)
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = wrap
    ws.freeze_panes = 'A2'
ws = wb.active; ws.title = 'Start here'
lines = [
 'Rift Runners: Spanish review sheet',
 '',
 'Thank you for helping. Rift Runners is a reading game for students in grades 6 to 12 who are learning to read short English words.',
 'Many of the students speak Spanish at home. Most have family from Mexico or Central America.',
 'The Spanish in this sheet was drafted by a computer and has not been checked by a Spanish speaker.',
 '',
 'What to do',
 '1. Go through the three tabs: Word meanings, Sound tips, Captions.',
 '2. In the "OK?" column type Y if the Spanish is right and sounds natural to a teenager. Type N if it needs a change.',
 '3. If you typed N, write the better Spanish in the "Correction" column.',
 '4. Use the "Comments" column for anything else.',
 '',
 'What to look for',
 '- Wrong meanings, or a meaning a student here would not use (Spain usage in place of Mexican or Central American usage).',
 '- Word meanings with two choices (shown with a slash). Pick the one a teen would know best, or keep both if both are needed.',
 '- Rows marked "cognate": the game tells the student the English and Spanish words are related. Mark N if they are not truly related.',
 '- Anything that sounds childish, stiff or like a machine wrote it.',
 '- Sound tips: do they describe the sound correctly for a Spanish speaker?',
 '',
 'Start with the Word meanings tab. It matters most. Partial work is welcome; send back whatever is done.',
 'Source: game build 82d82d1, December 2026. No student information is in this file.',
]
for l in lines: ws.append([l])
ws['A1'].font = Font(bold=True, size=14); ws['A7'].font = Font(bold=True); ws['A13'].font = Font(bold=True)
ws.column_dimensions['A'].width = 120
doubt = {'dance','chance','much','clip'}
rows = []
for w in d['words']:
    note = []
    if w['word'] in doubt: note.append('Please check: the Spanish shown may not be a true cognate.')
    elif w['cognate']: note.append('Is this a true cognate?')
    if ' / ' in w['es']: note.append('Two meanings: which fits best?')
    rows.append([w['word'], w['enDef'], w['es'], 'cognate' if w['cognate'] else '', ' '.join(note), '', '', '', w['level']])
sheet(wb.create_sheet('Word meanings'), ['English word','English meaning shown','Spanish meaning shown','Marked as','Question','OK? (Y/N)','Correction','Comments','First level'], [14,48,30,10,34,10,30,30,20], rows)
rows = [[t['pattern'], t['en'], t['labelEs'], t['tipEs'], t['bridgeEs'], '', '', ''] for t in d['tips']]
sheet(wb.create_sheet('Sound tips'), ['Spelling pattern','English name','Spanish name','Spanish tip (how to make the sound)','Spanish bridge (closest Spanish sound)','OK? (Y/N)','Correction','Comments'], [12,18,24,55,55,10,40,30], rows)
rows = [[c['where'], c['en'], c['es'], '', '', ''] for c in d['captions']]
sheet(wb.create_sheet('Captions'), ['Where it shows','English','Spanish','OK? (Y/N)','Correction','Comments'], [30,55,55,10,45,30], rows)
wb.save(sys.argv[1])
print(len(d['words']), len(d['tips']), len(d['captions']), sum(1 for c in d['captions'] if not c['en']))
