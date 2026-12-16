"""TEST: 3 other ways to show « On ne soigne pas sans diagnostic » (doctor / company / audit managérial), asked by Élodie on
16 December (« propose 3 visuels différents »). Same words as the schema on the test page; icons read from make_entreprise_test.py.
One comparison page in the scratchpad; the real site is not touched.
    python3 make_diag_visuals.py [output.html]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/diag-visuels.html'

b = open(os.path.join(HERE, 'make_entreprise_test.py'), encoding='utf-8').read()
ns = {}
exec(b[b.index('def _ic('):b.index('# « On ne soigne pas sans diagnostic »')], ns)   # icon definitions only
IC, CROSS = ns['IC'], ns['CROSS']

# Her words, as on the test page.
MED = ('Chez le médecin', [('thermo', 'Vous êtes fatigué'), ('stetho', 'Il vous examine'), ('rx', 'Le bon traitement')])
SYM = ('team', 'Tensions, départs, managers débordés')
NO_EX, NO_RES, NO_SUB = 'On n’examine pas', 'Une solution au hasard', 'Résultat à très court terme'
OK_EX, OK_RES = 'L’audit managérial', 'Un plan d’action adapté'
COLS = ('Le symptôme', 'L’examen', 'Le traitement')
HEAD = ('<div class="dvh"><span class="hand">L’audit managérial</span><h2 class="h2">On ne soigne pas sans diagnostic.</h2></div>')
o = lambda icon, cls='': '<span class="dv-o %s" aria-hidden="true">%s</span>' % (cls, IC[icon])


def variant_a():
    """Les deux chemins: the doctor as a ribbon, then the company's symptom splits into two paths."""
    med = ''.join('%s<span class="da-mi">%s<b>%s</b></span>' % ('<i aria-hidden="true">→</i>' if i else '', IC[ic], t)
                  for i, (ic, t) in enumerate(MED[1]))
    return ('<div class="da">'
            '<div class="da-med"><span class="da-mk"><span class="da-x" aria-hidden="true">%s</span>%s</span><div class="da-ml">%s</div></div>'
            '<div class="da-sym"><p class="da-k">Dans votre entreprise</p>%s<p class="da-t">%s</p></div>'
            '<div class="da-fork" aria-hidden="true"><span class="v0"></span><span class="h1"></span><span class="h2b"></span><span class="v1"></span><span class="v2"></span></div>'
            '<div class="da-two">'
            '<div class="da-p da-no"><p class="da-pk">Sans diagnostic</p>'
            '<div class="da-s">%s<p class="da-t">%s</p></div><span class="da-ar" aria-hidden="true">↓</span>'
            '<div class="da-s">%s<p class="da-t">%s<span class="da-sub">%s</span></p></div></div>'
            '<div class="da-p da-ok"><p class="da-pk">Avec l’audit managérial</p>'
            '<div class="da-s">%s<p class="da-t">%s</p></div><span class="da-ar" aria-hidden="true">↓</span>'
            '<div class="da-s">%s<p class="da-t">%s</p></div></div>'
            '</div></div>') % (CROSS, MED[0], med, o(SYM[0]), SYM[1],
                               o('search', 'no'), NO_EX, o('dice', 'off'), NO_RES, NO_SUB,
                               o('search', 'on'), OK_EX, o('rx'), OK_RES)


def variant_b():
    """Côte à côte: three cards, each read from top to bottom (symptôme, examen, traitement)."""
    def card(cls, label, items, top=''):
        rows = ''.join('<li class="%s"><span class="db-l">%s</span><div class="db-i">%s<p>%s</p></div></li>' % (st, COLS[i], o(ic, st), t)
                       for i, (ic, t, st) in enumerate(items))
        return '<div class="db-c %s"><p class="db-k">%s%s</p><ol>%s</ol></div>' % (cls, top, label, rows)
    return ('<div class="db">' +
            card('db-med', MED[0], [(ic, t, 'ex' if i == 1 else '') for i, (ic, t) in enumerate(MED[1])],
                 '<span class="db-x" aria-hidden="true">%s</span>' % CROSS) +
            card('db-no', 'Dans votre entreprise', [(SYM[0], SYM[1], ''), ('search', NO_EX, 'no'),
                                                    ('dice', '%s<span class="db-sub">%s</span>' % (NO_RES, NO_SUB), 'off')]) +
            card('db-ok', 'Avec l’audit managérial', [(SYM[0], SYM[1], ''), ('search', OK_EX, 'on'), ('rx', OK_RES, '')]) +
            '</div>')


ARROW = ('<svg class="dc-sh" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'
         '<polygon class="dc-w" points="1,1 90,1 99,50 90,99 1,99 10,50" vector-effect="non-scaling-stroke"/>'
         '<polygon class="dc-n" points="1,1 50,10 99,1 99,90 50,99 1,90" vector-effect="non-scaling-stroke"/></svg>')


def variant_c():
    """La pièce manquante: each line is a chain of three arrows; in the company the middle one is missing."""
    def row(cls, label, items):
        segs = ''.join('<div class="dc-g %s">%s<div class="dc-in">%s<p>%s</p></div></div>' % (st, ARROW, o(ic, st), t)
                       for ic, t, st in items)
        return '<div class="dc-r %s"><p class="dc-k">%s</p><div class="dc-q">%s</div></div>' % (cls, label, segs)
    return ('<div class="dc"><div class="dc-h" aria-hidden="true"><span></span><div><span>%s</span><span class="dc-he">%s</span><span>%s</span></div></div>' % COLS +
            row('dc-med', '<span class="dc-x" aria-hidden="true">%s</span>%s' % (CROSS, MED[0]),
                [(ic, t, 'ex' if i == 1 else '') for i, (ic, t) in enumerate(MED[1])]) +
            row('dc-no', 'Dans votre entreprise', [(SYM[0], SYM[1], ''), ('search', NO_EX, 'no'),
                                                   ('dice', '%s<span class="dc-sub">%s</span>' % (NO_RES, NO_SUB), 'off')]) +
            row('dc-ok', 'Avec l’audit managérial', [(SYM[0], SYM[1], ''), ('search', OK_EX, 'on'), ('rx', OK_RES, '')]) +
            '</div>')


CSS = r'''
html.oa .oa-r{opacity:1!important;translate:0 0!important;}
:root{--red:#D2342A;--red-l:#FDECEA;}
.vlab{max-width:1160px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{display:block;margin-top:8px;color:var(--muted);font-size:15px;}
.dvh .h2{max-width:none;}
.dv-o{position:relative;display:grid;place-items:center;flex:none;width:78px;height:78px;padding:19px;border-radius:50%;background:#fff;color:var(--teal);box-shadow:0 16px 28px -20px rgba(8,80,85,.7);}
.dv-o svg{display:block;width:100%;height:100%;}
.dv-o.no{background:var(--red-l);border:3px dashed var(--red);color:rgba(210,52,42,.5);box-shadow:none;}
.dv-o.no::after{content:"";position:absolute;left:6px;right:6px;top:50%;height:5px;margin-top:-2.5px;border-radius:3px;background:var(--red);transform:rotate(-45deg);}
.dv-o.on{background:var(--pine);color:var(--ember);box-shadow:0 0 0 6px rgba(255,140,66,.35),0 16px 28px -16px rgba(8,80,85,.9);}
.dv-o.off{background:var(--red-l);border:3px dashed var(--red);color:var(--red);box-shadow:none;}
.dv-o.ex{background:#fff;color:var(--ember-ink);border:2px solid var(--ember);box-shadow:0 0 0 6px rgba(255,140,66,.3);}

/* ---- A · les deux chemins */
.da{max-width:960px;margin:40px auto 0;display:flex;flex-direction:column;align-items:center;}
.da-med{display:flex;align-items:center;gap:22px;flex-wrap:wrap;justify-content:center;padding:16px 26px;border-radius:999px;background:var(--peach);border:1.5px solid rgba(180,86,31,.25);}
.da-mk{display:flex;align-items:center;gap:10px;font-family:var(--hand);font-weight:700;font-size:26px;color:var(--ember-ink);}
.da-x{display:block;width:32px;height:32px;padding:7px;border-radius:9px;background:var(--ember);color:#fff;} .da-x svg{display:block;width:100%;height:100%;}
.da-ml{display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:center;}
.da-mi{display:inline-flex;align-items:center;gap:8px;color:var(--ember-ink);} .da-mi svg{width:24px;height:24px;flex:none;}
.da-mi b{font-family:var(--hand);font-weight:700;font-size:23px;line-height:1;color:var(--ink);}
.da-ml i{font-style:normal;font-weight:800;color:var(--ember-ink);}
.da-sym{margin-top:40px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;}
.da-k{margin:0;font-family:var(--hand);font-weight:700;font-size:32px;line-height:1;color:var(--teal);}
.da-t{margin:0;font-weight:800;font-size:16.5px;line-height:1.35;color:var(--ink);max-width:22ch;}
.da-fork{position:relative;width:100%;max-width:820px;height:64px;margin-top:18px;}
.da-fork span{position:absolute;display:block;}
.da-fork .v0{left:50%;top:0;height:50%;border-left:3px solid var(--line);margin-left:-1.5px;}
.da-fork .h1{left:24.3%;right:50%;top:50%;border-top:3px dashed var(--red);}
.da-fork .h2b{left:50%;right:24.3%;top:50%;border-top:3px solid var(--teal);}
.da-fork .v1{left:24.3%;top:50%;bottom:0;border-left:3px dashed var(--red);margin-left:-1.5px;}
.da-fork .v2{left:75.7%;top:50%;bottom:0;border-left:3px solid var(--teal);margin-left:-1.5px;}
.da-two{width:100%;max-width:820px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;}
.da-p{display:flex;flex-direction:column;align-items:center;gap:12px;padding:26px 20px 30px;border-radius:30px;text-align:center;min-width:0;}
.da-no{background:#fff;border:2px dashed rgba(210,52,42,.45);}
.da-ok{background:var(--mint);}
.da-pk{margin:0 0 6px;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;}
.da-no .da-pk{color:var(--red);} .da-ok .da-pk{color:var(--pine);}
.da-s{display:flex;flex-direction:column;align-items:center;gap:10px;}
.da-ar{font-family:var(--display);font-size:30px;line-height:1;}
.da-no .da-ar,.da-no .da-t{color:var(--red);} .da-ok .da-ar{color:var(--ember-ink);} .da-ok .da-t{color:var(--pine);}
.da-sub{display:block;margin-top:6px;padding-top:6px;border-top:1.5px dashed rgba(210,52,42,.4);font-weight:700;font-size:14.5px;}
@media (max-width:640px){.da-med{border-radius:24px;padding:14px 16px;gap:10px;} .da-mk{font-size:23px;} .da-mi b{font-size:20px;}
  .da-two{gap:10px;} .da-p{padding:20px 10px 22px;border-radius:22px;} .da-pk{font-size:10.5px;letter-spacing:.08em;} .da-t{font-size:14.5px;}
  .da-p .dv-o{width:64px;height:64px;padding:16px;} .da-sub{font-size:13px;} .da-fork{height:48px;max-width:none;}
  .da-ml{flex-direction:column;gap:2px;} .da-ml i{transform:rotate(90deg);}}

/* ---- B · côte à côte */
.db{max-width:1060px;margin:40px auto 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:stretch;}
.db-c{display:flex;flex-direction:column;padding:26px 24px 28px;border-radius:28px;min-width:0;}
.db-k{margin:0 0 18px;display:flex;align-items:center;justify-content:center;gap:10px;min-height:64px;text-align:center;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1.05;}
.db-x{display:block;flex:none;width:34px;height:34px;padding:7px;border-radius:10px;background:var(--ember);color:#fff;} .db-x svg{display:block;width:100%;height:100%;}
.db-c ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:0;flex:1;}
.db-c li{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 0;text-align:center;}
.db-c li + li{border-top:1.5px dashed rgba(8,80,85,.15);}
.db-l{font-size:11.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);}
.db-i{display:flex;flex-direction:column;align-items:center;gap:10px;}
.db-i p{margin:0;font-weight:800;font-size:16px;line-height:1.35;color:var(--ink);}
.db-sub{display:block;margin-top:6px;padding-top:6px;border-top:1.5px dashed rgba(210,52,42,.4);font-weight:700;font-size:14px;}
.db-med{background:#fff;border-top:10px solid var(--ember);border-radius:12px;background-image:repeating-linear-gradient(transparent 0 35px,rgba(8,80,85,.07) 35px 36px);box-shadow:0 18px 40px -30px rgba(29,42,40,.45);}
.db-med .db-k{color:var(--ember-ink);} .db-med .dv-o:not(.ex){background:var(--peach);color:var(--ember-ink);box-shadow:none;border:2px solid rgba(180,86,31,.25);}
.db-med .db-i p{font-family:var(--hand);font-weight:700;font-size:23px;line-height:1.1;}
.db-no{background:#fff;border:2px dashed rgba(210,52,42,.45);}
.db-no .db-k{color:var(--ember-ink);} .db-no li.no p,.db-no li.off p{color:var(--red);} .db-no li.no p{font-family:var(--display);font-weight:400;font-size:20px;}
.db-no li.no .db-l{color:var(--red);}
.db-ok{background:var(--mint);box-shadow:0 0 0 3px var(--teal) inset;}
.db-ok .db-k{color:var(--teal);} .db-ok li.on p{color:var(--pine);} .db-ok li.on .db-l{color:var(--pine);}
@media (max-width:900px){.db{grid-template-columns:minmax(0,1fr);max-width:460px;} .db-k{min-height:0;}
  .db-c li{align-items:stretch;text-align:left;gap:8px;} .db-l{font-size:10.5px;}
  .db-i{flex-direction:row;flex:1;gap:12px;min-width:0;} .db-i p{flex:1;min-width:0;} .db-c .dv-o{width:58px;height:58px;padding:14px;}
  .db-med .db-i p{font-size:21px;}}

/* ---- C · la pièce manquante */
.dc{max-width:1060px;margin:40px auto 0;display:grid;gap:22px;}
.dc-h,.dc-r{display:grid;grid-template-columns:170px minmax(0,1fr);align-items:center;gap:20px;}
.dc-h > div,.dc-q{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;}
.dc-h > div span{text-align:center;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);}
.dc-h .dc-he{justify-self:center;padding:7px 16px;border-radius:999px;background:var(--ember);color:#2B1304;}
.dc-k{margin:0;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1.05;color:var(--teal);}
.dc-x{display:block;width:36px;height:36px;margin-bottom:8px;padding:8px;border-radius:10px;background:var(--ember);color:#fff;} .dc-x svg{display:block;width:100%;height:100%;}
.dc-med .dc-k,.dc-no .dc-k{color:var(--ember-ink);}
.dc-g{position:relative;min-height:118px;margin-left:-14px;filter:drop-shadow(0 12px 16px rgba(8,80,85,.14));}
.dc-g:first-child{margin-left:0;}
.dc-sh{position:absolute;inset:0;width:100%;height:100%;overflow:visible;}
.dc-sh polygon{fill:#fff;stroke:rgba(8,80,85,.18);stroke-width:1.5;} .dc-n{display:none;}
.dc-in{position:relative;display:flex;align-items:center;gap:12px;height:100%;padding:16px 34px 16px 30px;}
.dc-g:first-child .dc-in{padding-left:20px;}
.dc-in p{margin:0;min-width:0;font-weight:800;font-size:15px;line-height:1.3;color:var(--ink);}
.dc-in .dv-o{width:62px;height:62px;padding:15px;}
.dc-med .dc-sh polygon{fill:var(--peach);stroke:rgba(180,86,31,.3);} .dc-med .dc-in p{font-family:var(--hand);font-weight:700;font-size:22px;line-height:1.05;}
.dc-med .dv-o:not(.ex){background:#fff;color:var(--ember-ink);box-shadow:none;}
.dc-g.no{filter:none;} .dc-g.no .dc-sh polygon{fill:rgba(253,236,234,.6);stroke:var(--red);stroke-width:2.5;stroke-dasharray:7 6;}
.dc-g.no p{font-family:var(--display);font-weight:400;font-size:19px;color:var(--red);}
.dc-g.off .dc-sh polygon{fill:var(--red-l);stroke:rgba(210,52,42,.4);} .dc-g.off p{color:var(--red);}
.dc-sub{display:block;margin-top:5px;padding-top:5px;border-top:1.5px dashed rgba(210,52,42,.4);font-weight:700;font-size:13px;}
.dc-ok .dc-sh polygon{fill:#fff;} .dc-g.on .dc-sh polygon{fill:var(--pine);stroke:var(--pine);} .dc-g.on p{color:#fff;}
.dc-g.on .dv-o{box-shadow:0 0 0 4px rgba(255,140,66,.5);}
.dc-ok{padding:14px 0;border-radius:24px;background:var(--mint);box-shadow:0 0 0 14px var(--mint);}
@media (max-width:900px){.dc{max-width:420px;gap:30px;} .dc-h{display:none;} .dc-r{grid-template-columns:minmax(0,1fr);gap:10px;} .dc-k{text-align:center;font-size:27px;} .dc-x{margin:0 auto 6px;}
  .dc-q{grid-template-columns:minmax(0,1fr);} .dc-g{margin-left:0;margin-top:-12px;min-height:96px;} .dc-g:first-child{margin-top:0;}
  .dc-w{display:none;} .dc-n{display:inline;} .dc-in,.dc-g:first-child .dc-in{padding:24px 22px 26px;} .dc-g:first-child .dc-in{padding-top:16px;}
  .dc-ok{padding:12px;margin-inline:-12px;box-shadow:none;}}
'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = re.sub(r'<title>[^<]*</title>', '<title>Visuels du diagnostic</title>', head, count=1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Visuel %s</b><span>%s</span></div>' % (k, t)
box = lambda id_, inner: '<section class="room" id="%s"><div class="wrap">%s%s</div></section>' % (id_, HEAD, inner)
body = ('<main>' +
        lab('1', 'Les deux chemins : le médecin en bandeau, puis dans votre entreprise, le même symptôme mène à deux résultats') + box('da', variant_a()) +
        lab('2', 'Côte à côte : trois fiches qui se lisent de haut en bas') + box('db', variant_b()) +
        lab('3', 'La pièce manquante : chaque ligne est une chaîne de trois flèches, et dans votre entreprise celle du milieu manque') + box('dc', variant_c()) +
        '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT)
