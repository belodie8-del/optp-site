"""TEST, round 2: 4 more visual proposals (6 to 9) for the "On ne soigne pas sans diagnostic" block of the companies page,
with far less text and more pictures, on one comparison page in the scratchpad (the real site is not touched).
    python3 make_diagnostic_variants2.py [output.html]"""
import sys
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/diagnostic-variantes-2.html'

def ic(d, sw='1.8'):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>') % (sw, d)
I = dict(
    thermo=ic('<path d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0Z"/><path d="M12 11v6"/>'),
    stetho=ic('<path d="M11 2v2"/><path d="M5 2v2"/><path d="M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1"/><path d="M8 15a6 6 0 0 0 12 0v-3"/><circle cx="20" cy="10" r="2"/>'),
    rx=ic('<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>'),
    team=ic('<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'),
    search=ic('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/><path d="M8 10.5h5M10.5 8v5"/>'),
)
HEAD = ('<div class="ctr"><span class="nv">Nouveau</span><span class="hand">L’audit managérial</span>'
        '<h2 class="h2">On ne soigne pas sans diagnostic.</h2>%s</div>')
STORY = ('Aucun médecin ne vous prescrit un traitement sans vous avoir examiné : il pose d’abord un diagnostic. '
         '<b>Pour vos managers, c’est pareil.</b> Avant de les former, il faut savoir ce qui ne fonctionne pas.')
SUB = '<p class="sub">%s</p>' % STORY
PUNCH = '<p class="pp">Sans diagnostic, une formation traite les symptômes. <em>Avec, elle traite la cause.</em></p>'

# 6 · L'équation: two visual equations, three big icons each, almost no text
def eq_row(label, cls, items):
    cells = []
    for i, (icon, txt, hl) in enumerate(items):
        if i:
            cells.append('<span class="e6-op" aria-hidden="true">%s</span>' % ('+' if i == 1 else '='))
        cells.append('<div class="e6-t%s"><span class="e6-o">%s</span><span class="e6-x">%s</span></div>' % (' hl' if hl else '', I[icon], txt))
    return '<div class="e6-r %s"><p class="e6-k">%s</p><div class="e6-q">%s</div></div>' % (cls, label, ''.join(cells))
V6 = ('<section class="room" id="v6"><div class="wrap">' + HEAD % SUB + '<div class="e6">' +
      eq_row('Chez le médecin', 'med', [('thermo', 'Vous êtes fatigué', False), ('stetho', 'Il vous examine', False), ('rx', 'Le bon traitement', False)]) +
      eq_row('Dans votre entreprise', 'ent', [('team', 'Tensions, départs, managers débordés', False), ('search', 'L’audit managérial', True), ('rx', 'Le plan d’action', False)]) +
      '</div>' + PUNCH + '</div></section>')

# 7 · En images: the doctor story drawn in 3 pictures, and the same 3 pictures in your company, aligned
def person(cx, cy, cls):
    return ('<circle class="%s" cx="%d" cy="%d" r="10"/><path class="%s" d="M%d %d v-14 a17 17 0 0 1 34 0 v14 z"/>'
            % (cls, cx, cy, cls, cx - 17, cy + 44))
def svg(inner):
    return '<svg class="i7" viewBox="0 0 160 120" aria-hidden="true">%s</svg>' % inner
CHECK = '<path class="w" d="M-6 0 l4 4 8-8" transform="translate(%d %d)"/>'
SC = dict(
    m1=svg(person(64, 46, 'f-em') + '<text class="f-mu hw" x="38" y="30">Zz</text>'
           '<rect class="f-wh st" x="104" y="26" width="12" height="52" rx="6"/><rect class="f-em" x="108" y="44" width="4" height="36"/>'
           '<circle class="f-em" cx="110" cy="84" r="9"/>'),
    m2=svg(person(52, 46, 'f-em') + person(110, 40, 'f-pi') + '<path class="w2" d="M110 62 v8 M106 66 h8"/>'
           '<path class="ln" d="M100 58 C 92 82, 74 86, 64 74"/><circle class="f-ink" cx="64" cy="74" r="4.5"/>'),
    m3=svg('<rect class="f-wh st" x="46" y="12" width="68" height="94" rx="7"/><text class="f-pi rxt" x="56" y="40">Rx</text>'
           '<path class="ln2" d="M56 56 H102 M56 68 H102 M56 80 H88"/><circle class="f-em" cx="112" cy="98" r="14"/>' + CHECK % (112, 98)),
    e1=svg(person(46, 58, 'f-te') + person(80, 52, 'f-pi') + person(114, 58, 'f-te') +
           '<path class="f-em" d="M86 4 L72 26 H82 L76 44 L94 18 H84 L90 4 Z"/><path class="f-em" d="M40 26 l-6 10 h5 l-3 8 9-12 h-5 l3-6z"/>'),
    e2=svg(person(46, 58, 'f-te') + person(80, 52, 'f-pi') + person(114, 58, 'f-te') +
           '<circle class="lens" cx="80" cy="62" r="34"/><path class="hdl" d="M104 86 L126 108"/>'),
    e3=svg('<rect class="f-wh stp" x="46" y="14" width="68" height="94" rx="8"/><rect class="f-pi" x="66" y="8" width="28" height="13" rx="4"/>'
           + ''.join('<circle class="f-em" cx="62" cy="%d" r="7"/>' % y + CHECK % (62, y) + '<path class="ln2" d="M76 %d H102"/>' % y for y in (44, 66, 88))),
)
def v7_row(label, cls, cells):
    return ('<p class="v7-k %s">%s</p>' % (cls, label) + ''.join(
        '<figure class="v7-f %s%s">%s<figcaption>%s</figcaption></figure>' % (cls, ' hl' if hl else '', SC[k], cap) for k, cap, hl in cells))
V7 = ('<section class="room mint" id="v7"><div class="wrap">' + HEAD % SUB + '<div class="v7">'
      '<span></span><p class="v7-h">1 · Les symptômes</p><p class="v7-h">2 · Le diagnostic</p><p class="v7-h">3 · Le traitement</p>' +
      v7_row('Chez le médecin', 'med', [('m1', 'Vous êtes fatigué.', False), ('m2', 'Il vous examine et pose un diagnostic.', False), ('m3', 'Il prescrit ce dont vous avez besoin.', False)]) +
      v7_row('Dans votre entreprise', 'ent', [('e1', 'Tensions, départs, managers débordés.', False), ('e2', 'L’audit managérial.', True), ('e3', 'Le plan d’action.', False)]) +
      '</div>' + PUNCH + '</div></section>')

# 8 · L'électrocardiogramme: a heart monitor; an irregular trace (symptoms), the audit as a magnifying glass, then a steady trace
ECG = ('<svg class="e8-s" viewBox="0 0 1000 200" preserveAspectRatio="none" aria-hidden="true">'
       '<path class="bad" d="M0 110 H50 L62 110 L72 50 L84 170 L94 110 H124 L132 84 L140 140 L148 110 H176 L188 28 L200 186 L212 110 H240 L248 92 L256 132 L264 110 H330"/>'
       '<path class="mid" d="M330 110 H600"/>'
       '<path class="good" d="M600 110 H640 L650 110 L660 62 L670 150 L680 110 H760 L770 62 L780 150 L790 110 H880 L890 62 L900 150 L910 110 H1000"/></svg>')
V8 = ('<section class="room" id="v8"><div class="wrap">' + HEAD % SUB +
      '<div class="e8"><p class="e8-top"><span>Comme chez le médecin</span><span class="e8-live">Votre management</span></p>'
      '<div class="e8-sc">' + ECG + '<span class="e8-lens">' + I['search'] + '</span></div>'
      '<div class="e8-l"><div class="z1"><p class="e8-n">1 · Les symptômes</p><ul><li>Tensions</li><li>Départs</li><li>Entretiens bâclés</li><li>Managers débordés</li></ul></div>'
      '<div class="z2"><p class="e8-n">2 · Le diagnostic</p><p class="e8-b">L’audit managérial</p></div>'
      '<div class="z3"><p class="e8-n">3 · Le traitement</p><p class="e8-b">Le plan d’action</p><p class="e8-p">La bonne formation, pour les bons managers, sur les bons sujets.</p></div></div>'
      '</div>' + PUNCH + '</div></section>')

# 9 · La notice: a medicine box "Formation" with its leaflet; the warning says it all
V9 = ('<section class="room peach" id="v9"><div class="wrap">' + HEAD % SUB + '<div class="n9">'
      '<div class="n9-box" aria-hidden="true"><div class="n9-top"></div><div class="n9-face"><span class="n9-brand">Ose prendre ta place</span>'
      '<b>Formation<br>management</b><span class="n9-sub">Pour vos managers</span><span class="n9-band">À prendre après diagnostic</span></div></div>'
      '<div class="n9-paper"><p class="n9-t">Notice</p><dl>'
      '<div><dt>Indications</dt><dd>Tensions, départs, entretiens bâclés, managers débordés.</dd></div>'
      '<div><dt>Avant de prendre</dt><dd><b>L’audit managérial :</b> un questionnaire pour chaque manager, des entretiens, l’analyse de vos pratiques.</dd></div>'
      '<div><dt>Posologie</dt><dd><b>Le plan d’action :</b> la bonne formation, pour les bons managers, sur les bons sujets.</dd></div>'
      '</dl><p class="n9-w"><span>!</span>Ne pas prendre sans diagnostic. Comme chez le médecin : pas d’ordonnance sans examen.</p></div>'
      '</div>' + PUNCH + '</div></section>')

CSS = '''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.nv{display:inline-block;margin-bottom:6px;padding:5px 12px;border-radius:999px;background:var(--ember);color:#2B1304;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;}
.pp{max-width:780px;margin:48px auto 0;text-align:center;font-family:var(--display);font-size:clamp(24px,2.6vw,32px);line-height:1.3;color:var(--pine);text-wrap:balance;}
.pp em{font-style:normal;color:var(--ember-ink);}
.ctr .sub{max-width:760px;} .ctr .sub b{color:var(--pine);}
/* 6 */
.e6{max-width:1000px;margin:44px auto 0;display:grid;gap:22px;}
.e6-r{display:grid;grid-template-columns:190px minmax(0,1fr);align-items:center;gap:20px;padding:26px 30px;border-radius:30px;background:var(--peach);}
.e6-r.ent{background:var(--mint);}
.e6-k{margin:0;font-family:var(--hand);font-weight:700;font-size:32px;line-height:1.05;color:var(--ember-ink);}
.e6-r.ent .e6-k{color:var(--teal);}
.e6-q{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1fr);align-items:start;gap:10px;}
.e6-t{display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;}
.e6-o{display:block;width:104px;height:104px;padding:26px;border-radius:50%;background:#fff;color:var(--ember-ink);box-shadow:0 18px 30px -20px rgba(8,80,85,.7);}
.e6-r.ent .e6-o{color:var(--teal);}
.e6-t.hl .e6-o{background:var(--pine);color:var(--ember);box-shadow:0 0 0 6px rgba(255,140,66,.35),0 18px 30px -16px rgba(8,80,85,.9);}
.e6-o svg{width:100%;height:100%;}
.e6-x{font-weight:800;font-size:16px;line-height:1.35;color:var(--ink);}
.e6-t.hl .e6-x{color:var(--pine);}
.e6-op{align-self:start;margin-top:30px;font-family:var(--display);font-size:46px;line-height:1;color:var(--ember-ink);}
/* 7 */
.v7{max-width:1080px;margin:44px auto 0;display:grid;grid-template-columns:150px repeat(3,minmax(0,1fr));gap:14px 26px;align-items:start;}
.v7-k{align-self:center;}
.v7-h{margin:0;text-align:center;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);}
.v7-k{margin:0;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1.05;color:var(--ember-ink);}
.v7-k.ent{color:var(--teal);}
.v7-f{position:relative;margin:0;display:flex;flex-direction:column;gap:10px;}
.v7-f .i7{display:block;width:100%;height:auto;aspect-ratio:4/3;border-radius:24px;background:var(--peach);}
.v7-f.ent .i7{background:#fff;}
.v7-f.hl .i7{background:#fff;box-shadow:0 0 0 4px var(--pine),0 24px 36px -22px rgba(8,80,85,.9);}
.v7-f figcaption{text-align:center;font-weight:800;font-size:15.5px;line-height:1.35;color:var(--ink);}
.v7-f.hl figcaption{color:var(--pine);}
.v7-f + .v7-f::before{content:"→";position:absolute;left:-23px;top:calc(50% - 30px);width:20px;text-align:center;font-weight:800;font-size:18px;color:var(--ember-ink);}
.i7 .f-em{fill:var(--ember);} .i7 .f-pi{fill:var(--pine);} .i7 .f-te{fill:var(--teal);} .i7 .f-wh{fill:#fff;} .i7 .f-ink{fill:var(--ink);} .i7 .f-mu{fill:var(--muted);}
.i7 .st{stroke:var(--ink);stroke-width:2.5;} .i7 .stp{stroke:var(--pine);stroke-width:3;}
.i7 .hw{font-family:var(--hand);font-weight:700;font-size:22px;} .i7 .rxt{font-family:var(--display);font-size:22px;}
.i7 .ln{fill:none;stroke:var(--ink);stroke-width:2.5;stroke-linecap:round;}
.i7 .ln2{fill:none;stroke:rgba(8,80,85,.35);stroke-width:3;stroke-linecap:round;}
.i7 .w{fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;}
.i7 .w2{fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;}
.i7 .lens{fill:rgba(255,255,255,.35);stroke:var(--pine);stroke-width:6;} .i7 .hdl{stroke:var(--pine);stroke-width:10;stroke-linecap:round;}
/* 8 */
.e8{max-width:1080px;margin:44px auto 0;padding:24px clamp(18px,3vw,34px) 30px;border-radius:30px;background-color:var(--pine);color:#fff;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:28px 28px;
  box-shadow:0 30px 50px -30px rgba(8,80,85,.9);}
.e8-top{display:flex;justify-content:space-between;gap:12px;margin:0 0 6px;font-family:var(--hand);font-weight:700;font-size:24px;line-height:1;color:var(--on-pine-soft);}
.e8-live{color:var(--ember);}
.e8-live::before{content:"";display:inline-block;width:10px;height:10px;margin-right:8px;border-radius:50%;background:var(--ember);vertical-align:middle;}
.e8-sc{position:relative;}
.e8-s{display:block;width:100%;height:clamp(110px,16vw,200px);overflow:visible;}
.e8-s path{fill:none;stroke-width:4;stroke-linejoin:round;stroke-linecap:round;vector-effect:non-scaling-stroke;}
.e8-s .bad{stroke:var(--ember);} .e8-s .mid{stroke:rgba(255,255,255,.35);stroke-dasharray:8 8;} .e8-s .good{stroke:#7FE0C8;}
.e8-lens{position:absolute;left:46.5%;top:55%;transform:translate(-50%,-50%);display:block;width:clamp(64px,9vw,104px);height:clamp(64px,9vw,104px);padding:clamp(12px,1.8vw,22px);border-radius:50%;background:#fff;color:var(--pine);box-shadow:0 0 0 6px var(--ember),0 18px 30px -14px rgba(0,0,0,.6);}
.e8-lens svg{width:100%;height:100%;}
.e8-l{display:grid;grid-template-columns:33fr 27fr 40fr;gap:18px;margin-top:18px;padding-top:18px;border-top:1.5px dashed rgba(255,255,255,.22);}
.e8-l p{margin:0;}
.e8-n{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--on-pine-soft);margin-bottom:10px!important;}
.e8-l ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px;}
.e8-l li{padding:6px 12px;border-radius:999px;border:2px solid var(--ember);color:#fff;font-weight:700;font-size:14px;}
.e8-b{font-family:var(--display);font-size:24px;line-height:1.15;color:#fff;}
.z2{text-align:center;} .z2 .e8-b{color:var(--ember);}
.z3 .e8-b{color:#7FE0C8;}
.e8-p{margin-top:6px!important;font-size:15px;line-height:1.5;color:var(--on-pine);}
/* 9 */
.n9{max-width:1040px;margin:44px auto 0;display:grid;grid-template-columns:minmax(0,.75fr) minmax(0,1.25fr);gap:52px;align-items:center;}
.n9-box{justify-self:center;width:min(100%,280px);transform:rotate(-4deg);}
.n9-top{height:26px;margin:0 10px;border-radius:8px 8px 0 0;background:#f3e2d4;}
.n9-face{position:relative;display:flex;flex-direction:column;gap:8px;padding:28px 26px 0;min-height:330px;border-radius:10px;background:#fff;box-shadow:0 30px 50px -28px rgba(8,80,85,.75);overflow:hidden;}
.n9-brand{font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--teal);}
.n9-face b{font-family:var(--display);font-weight:400;font-size:34px;line-height:1.08;color:var(--ink);}
.n9-sub{font-size:14px;color:var(--muted);}
.n9-face::before{content:"";position:absolute;right:-30px;top:30px;width:120px;height:120px;border-radius:50%;background:var(--mint);}
.n9-face > *{position:relative;}
.n9-band{margin:auto -26px 0;padding:16px 26px;background:var(--ember);color:#2B1304;font-weight:800;font-size:15px;letter-spacing:.06em;text-transform:uppercase;}
.n9-paper{padding:30px 34px;border-radius:14px;background:#fff;box-shadow:0 30px 50px -32px rgba(8,80,85,.7);}
.n9-t{margin:0 0 6px;font-size:12.5px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--teal);}
.n9-paper dl{margin:0;}
.n9-paper dl > div{padding:14px 0;border-bottom:1.5px dashed rgba(8,80,85,.2);}
.n9-paper dt{font-family:var(--hand);font-weight:700;font-size:25px;line-height:1;color:var(--ember-ink);margin-bottom:6px;}
.n9-paper dd{margin:0;font-size:16px;line-height:1.5;color:var(--ink);}
.n9-paper dd b{color:var(--pine);}
.n9-w{display:flex;align-items:center;gap:14px;margin:18px 0 0;padding:14px 16px;border-radius:14px;background:var(--pine);color:#fff;font-weight:700;font-size:15.5px;line-height:1.45;}
.n9-w span{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ember);color:#2B1304;font-weight:800;font-size:18px;}
@media (max-width:860px){
  .e6-r{grid-template-columns:minmax(0,1fr);gap:14px;padding:22px 16px 24px;}
  .e6-k{text-align:center;font-size:28px;}
  .e6-q{gap:4px;} .e6-o{width:76px;height:76px;padding:19px;} .e6-op{margin-top:18px;font-size:32px;} .e6-x{font-size:13.5px;}
  .v7{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px 12px;}
  .v7 > span{display:none;}
  .v7-h{font-size:10.5px;letter-spacing:.06em;}
  .v7-k{grid-column:1 / -1;margin-top:14px;text-align:center;font-size:26px;}
  .v7-f .i7{border-radius:16px;} .v7-f figcaption{font-size:12.5px;}
  .v7-f + .v7-f::before{display:none;}
  .e8-top{font-size:19px;}
  .e8-l{grid-template-columns:minmax(0,1fr);gap:18px;}
  .z2{text-align:left;}
  .n9{grid-template-columns:minmax(0,1fr);gap:40px;max-width:560px;}
  .n9-box{width:min(100%,240px);} .n9-face{min-height:270px;} .n9-face b{font-size:30px;}
  .n9-paper{padding:24px 20px;}
}
'''
def page(title, body):
    s = open(SRC, encoding='utf-8').read()
    head = s[:s.index('<header')]
    head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>%s</title>' % title, 1)
    i = head.rindex('</style>')
    return head[:i] + CSS + head[i:] + fix(body)

def fix(body):
    return body.replace(' :', '\u00a0:').replace(' ?', '\u00a0?').replace('« ', '«\u00a0').replace(' »', '\u00a0»')

lab = lambda k, t: '<div class="vlab"><b>Version %s</b><span>%s</span></div>' % (k, t)

if __name__ == '__main__':
    body = ('<main>' + lab('6', 'L’équation : 3 images, presque pas de texte') + V6 +
            lab('7', 'En images : l’histoire dessinée, chez le médecin et chez vous') + V7 +
            lab('8', 'L’électrocardiogramme : un rythme agité, l’audit, un rythme régulier') + V8 +
            lab('9', 'La notice : « Ne pas prendre sans diagnostic »') + V9 + '</main>')
    open(OUT, 'w', encoding='utf-8').write(page('Diagnostic · 4 autres visuels', body))
    print('ok', OUT)
