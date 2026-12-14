"""TEST, round 3: versions 6 to 9 of the "On ne soigne pas sans diagnostic" block, each in two variants:
A shows only the right way (nothing negative), B also shows what happens in the company without a diagnosis.
One comparison page in the scratchpad (the real site is not touched).
    python3 make_diagnostic_variants3.py [output.html]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_diagnostic_variants2 as r2
from make_diagnostic_variants2 import ic, I, HEAD, SUB, person, svg, SC, ECG, page, lab

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/diagnostic-variantes-3.html'
PUNCH_A = '<p class="pp">D’abord le diagnostic. <em>Ensuite, la bonne formation.</em></p>'
PUNCH_B = r2.PUNCH
I['question'] = ic('<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>')
I['dice'] = ic('<rect x="3" y="3" width="18" height="18" rx="4"/>' + ''.join(
    '<circle cx="%s" cy="%s" r="1.3" fill="currentColor"/>' % xy for xy in ((8.5, 8.5), (15.5, 15.5), (12, 12), (15.5, 8.5), (8.5, 15.5))))

def sec(id_, bg, inner, punch):
    return '<section class="room%s" id="%s"><div class="wrap">%s%s%s</div></section>' % (bg, id_, HEAD % SUB, inner, punch)
def tag(t):
    return '<span class="tg">%s</span>' % t if t else ''

# 6 · L'équation
def eq_row(label, cls, items, t=''):
    cells = []
    for i, (icon, txt, st) in enumerate(items):
        if i:
            cells.append('<span class="e6-op" aria-hidden="true">%s</span>' % ('+' if i == 1 else '='))
        cells.append('<div class="e6-t %s"><span class="e6-o">%s</span><span class="e6-x">%s</span></div>' % (st, I[icon], txt))
    return '<div class="e6-r %s"><p class="e6-k">%s%s</p><div class="e6-q">%s</div></div>' % (cls, label, tag(t), ''.join(cells))
MED6 = eq_row('Chez le médecin', 'med', [('thermo', 'Vous êtes fatigué', ''), ('stetho', 'Il vous examine', ''), ('rx', 'Le bon traitement', '')])
ENT6 = [('team', 'Tensions, départs, managers débordés', ''), ('search', 'L’audit managérial', 'hl'), ('rx', 'Le plan d’action', '')]
NO6 = [('team', 'Tensions, départs, managers débordés', ''), ('question', 'Pas de diagnostic', 'no'), ('dice', 'Une formation au hasard', 'no')]
V6A = sec('v6a', '', '<div class="e6">' + MED6 + eq_row('Dans votre entreprise', 'ent', ENT6) + '</div>', PUNCH_A)
V6B = sec('v6b', '', '<div class="e6">' + MED6 + eq_row('Dans votre entreprise', 'nod', NO6, 'Sans diagnostic') +
          eq_row('Dans votre entreprise', 'ent', ENT6, 'Avec l’audit') + '</div>', PUNCH_B)

# 7 · En images
def dice(x, y, s, rot):
    dots = ''.join('<circle class="f-mu" cx="%.1f" cy="%.1f" r="%.1f"/>' % (x + s * a, y + s * b, s * .085)
                   for a, b in ((.27, .27), (.73, .73), (.5, .5), (.73, .27), (.27, .73)))
    return ('<g transform="rotate(%d %d %d)"><rect class="f-wh stg" x="%d" y="%d" width="%d" height="%d" rx="%d"/>%s</g>'
            % (rot, x + s // 2, y + s // 2, x, y, s, s, s // 5, dots))
SC['e2x'] = svg(person(46, 58, 'f-gr') + person(80, 52, 'f-gr') + person(114, 58, 'f-gr') + '<text class="qm" x="80" y="31" text-anchor="middle">?</text>')
SC['e3x'] = svg(dice(30, 42, 48, -12) + dice(86, 30, 44, 14))
def v7_row(label, cls, cells, t=''):
    return ('<p class="v7-k %s">%s%s</p>' % (cls, label, tag(t)) + ''.join(
        '<figure class="v7-f %s %s">%s<figcaption>%s</figcaption></figure>' % (cls, st, SC[k], cap) for k, cap, st in cells))
HEAD7 = '<span></span><p class="v7-h">1 · Les symptômes</p><p class="v7-h">2 · Le diagnostic</p><p class="v7-h">3 · Le traitement</p>'
MED7 = v7_row('Chez le médecin', 'med', [('m1', 'Vous êtes fatigué.', ''), ('m2', 'Il vous examine et pose un diagnostic.', ''), ('m3', 'Il prescrit ce dont vous avez besoin.', '')])
ENT7 = [('e1', 'Tensions, départs, managers débordés.', ''), ('e2', 'L’audit managérial.', 'hl'), ('e3', 'Le plan d’action.', '')]
NO7 = [('e1', 'Tensions, départs, managers débordés.', ''), ('e2x', 'Pas de diagnostic.', 'no'), ('e3x', 'Une formation au hasard.', 'no')]
V7A = sec('v7a', ' mint', '<div class="v7">' + HEAD7 + MED7 + v7_row('Dans votre entreprise', 'ent', ENT7) + '</div>', PUNCH_A)
V7B = sec('v7b', ' mint', '<div class="v7">' + HEAD7 + MED7 + v7_row('Dans votre entreprise', 'ent nod', NO7, 'Sans diagnostic') +
          v7_row('Dans votre entreprise', 'ent', ENT7, 'Avec l’audit') + '</div>', PUNCH_B)

# 8 · L'électrocardiogramme
ECG_NO = ('<svg class="e8-s" viewBox="0 0 1000 200" preserveAspectRatio="none" aria-hidden="true">'
          '<path class="bad" d="M0 110 H50 L62 110 L72 50 L84 170 L94 110 H124 L132 84 L140 140 L148 110 H176 L188 28 L200 186 L212 110 H240 L248 92 L256 132 L264 110 H330"/>'
          '<path class="mid" d="M330 110 H600"/>'
          '<path class="bad" d="M600 110 H630 L640 70 L650 160 L660 110 H700 L710 40 L722 176 L734 110 H780 L790 90 L798 136 L806 110 H850 L862 52 L874 168 L886 110 H930 L938 92 L946 130 L954 110 H1000"/></svg>')
LABELS8 = ('<div class="e8-l"><div class="z1"><p class="e8-n">1 · Les symptômes</p><ul><li>Tensions</li><li>Départs</li><li>Entretiens bâclés</li><li>Managers débordés</li></ul></div>'
           '<div class="z2"><p class="e8-n">2 · Le diagnostic</p><p class="e8-b">L’audit managérial</p></div>'
           '<div class="z3"><p class="e8-n">3 · Le traitement</p><p class="e8-b">Le plan d’action</p><p class="e8-p">La bonne formation, pour les bons managers, sur les bons sujets.</p></div></div>')
def monitor(left, trace, marker, labels, cls=''):
    return ('<div class="e8 %s"><p class="e8-top"><span>%s</span><span class="e8-live">Votre management</span></p>'
            '<div class="e8-sc">%s%s</div>%s</div>') % (cls, left, trace, marker, labels)
LENS = '<span class="e8-lens">' + I['search'] + '</span>'
V8A = sec('v8a', '', monitor('Comme chez le médecin', ECG, LENS, LABELS8), PUNCH_A)
V8B = sec('v8b', '', monitor('Sans diagnostic', ECG_NO, '<span class="e8-lens e8-dice">' + I['dice'] + '</span>',
                             '<div class="e8-l"><div class="z1"><p class="e8-n">1 · Les symptômes</p><p class="e8-p">Tensions, départs, managers débordés.</p></div>'
                             '<div class="z2"><p class="e8-n">2 · Pas de diagnostic</p><p class="e8-b">Une formation au hasard</p></div>'
                             '<div class="z3"><p class="e8-n">3 · Le résultat</p><p class="e8-b">Elle traite les symptômes.</p></div></div>', 'e8-no') +
          monitor('Avec l’audit managérial', ECG, LENS, LABELS8), PUNCH_B)

# 9 · La notice
BOX = ('<div class="n9-box" aria-hidden="true"><div class="n9-top"></div><div class="n9-face"><span class="n9-brand">Ose prendre ta place</span>'
       '<b>Formation<br>management</b><span class="n9-sub">Pour vos managers</span><span class="n9-band">À prendre après diagnostic</span></div></div>')
DL = ('<div><dt>Indications</dt><dd>Tensions, départs, entretiens bâclés, managers débordés.</dd></div>'
      '<div><dt>Avant de prendre</dt><dd><b>L’audit managérial :</b> un questionnaire pour chaque manager, des entretiens, l’analyse de vos pratiques.</dd></div>'
      '<div><dt>Posologie</dt><dd><b>Le plan d’action :</b> la bonne formation, pour les bons managers, sur les bons sujets.</dd></div>')
V9A = sec('v9a', ' peach', '<div class="n9">' + BOX + '<div class="n9-paper"><p class="n9-t">Notice</p><dl>' + DL + '</dl>'
          '<p class="n9-w ok"><span>✓</span>Comme chez le médecin : d’abord l’examen, ensuite l’ordonnance.</p></div></div>', PUNCH_A)
V9B = sec('v9b', ' peach', '<div class="n9">' + BOX + '<div class="n9-paper"><p class="n9-t">Notice</p><dl>' + DL +
          '<div><dt>Contre-indications</dt><dd>Une formation choisie au hasard, sans savoir ce qui ne fonctionne pas.</dd></div></dl>'
          '<p class="n9-w"><span>!</span>Ne pas prendre sans diagnostic. Comme chez le médecin : pas d’ordonnance sans examen.</p></div></div>', PUNCH_B)

r2.CSS += '''
.tg{display:block;margin-top:8px;font-family:var(--body);font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--teal);}
/* 6 B */
.e6-r.nod{background:transparent;border:2px dashed rgba(8,80,85,.3);}
.e6-r.nod .e6-k,.e6-r.nod .tg,.e6-r.nod .e6-op{color:var(--muted);}
.e6-r.nod .e6-o{color:var(--teal);}
.e6-t.no .e6-o{background:transparent;border:3px dashed rgba(8,80,85,.35);color:var(--muted);box-shadow:none;}
.e6-t.no .e6-x{color:var(--muted);}
/* 7 B */
.v7-k.nod,.v7-k.nod .tg{color:var(--muted);}
.v7-f.no .i7{background:transparent;outline:2px dashed rgba(8,80,85,.3);outline-offset:-2px;}
.v7-f.no figcaption{color:var(--muted);}
.i7 .f-gr{fill:rgba(8,80,85,.22);} .i7 .qm{font-family:var(--display);font-size:38px;fill:var(--muted);}
.i7 .stg{stroke:rgba(8,80,85,.4);stroke-width:2.5;}
/* 8 B */
.e8 + .e8{margin-top:18px;}
.e8.e8-no{background-color:var(--ink);box-shadow:none;}
.e8-no .e8-live{color:var(--on-pine-soft);} .e8-no .e8-live::before{background:var(--on-pine-soft);}
.e8-no .e8-s .bad{stroke:rgba(255,140,66,.75);}
.e8-lens.e8-dice{color:var(--muted);box-shadow:0 0 0 6px rgba(255,255,255,.35);}
.e8-no .z2 .e8-b{color:#fff;} .e8-no .z3 .e8-b{color:var(--ember);}
/* 9 */
.n9-w.ok span{background:#7FE0C8;}
@media (max-width:860px){ .v7-k .tg{display:inline-block;margin:0 0 0 8px;vertical-align:middle;} .e6-k .tg{margin-top:4px;} }
'''

if __name__ == '__main__':
    body = ('<main>' + lab('6 · A', 'L’équation, sans rien de négatif') + V6A + lab('6 · B', 'L’équation, avec le cas sans diagnostic') + V6B +
            lab('7 · A', 'En images, sans rien de négatif') + V7A + lab('7 · B', 'En images, avec le cas sans diagnostic') + V7B +
            lab('8 · A', 'L’électrocardiogramme, sans rien de négatif') + V8A + lab('8 · B', 'L’électrocardiogramme, avec le cas sans diagnostic') + V8B +
            lab('9 · A', 'La notice, sans rien de négatif') + V9A + lab('9 · B', 'La notice, avec le cas sans diagnostic') + V9B + '</main>')
    open(OUT, 'w', encoding='utf-8').write(page('Diagnostic · versions A et B', body))
    print('ok', OUT)
