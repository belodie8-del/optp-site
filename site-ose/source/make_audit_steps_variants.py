"""TEST: 3 proposals to give more value to "Comment se déroule l'audit" (the 5 steps of the audit managérial and what the
company receives), on one comparison page in the scratchpad (the real site is not touched).
    python3 make_audit_steps_variants.py [output.html]"""
import sys
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/audit-etapes-variantes.html'
RDV = 'https://calendly.com/eb-formationconsulting/30min'
ARR = '<span aria-hidden="true">→</span>'

def ic(d, sw='1.8'):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>') % (sw, d)
I = dict(
    compass=ic('<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-2.12 6.36-6.36 2.12 2.12-6.36 6.36-2.12z"/>'),
    form=ic('<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/>'),
    chat=ic('<path d="M14 9a2 2 0 0 1-2 2H6l-4 4V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2z"/><path d="M18 9h2a2 2 0 0 1 2 2v11l-4-4h-6a2 2 0 0 1-2-2v-1"/>'),
    report=ic('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M8 18v-2"/><path d="M12 18v-4"/><path d="M16 18v-6"/>'),
    flag=ic('<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>'),
    team=ic('<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'),
    gift=ic('<path d="M20 12v10H4V12"/><path d="M2 7h20v5H2z"/><path d="M12 22V7"/><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7z"/><path d="M12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>'),
    check=ic('<path d="M20 6 9 17l-5-5"/>', '2.6'),
)
# the steps already on the test page; "who" and "get" are derived from each step's own text
STEPS = [
    dict(k='Cadrage', h='Nous fixons le cap.', p='Avec la direction ou les RH : vos objectifs, le périmètre, les managers concernés.',
         who='La direction ou les RH', get='Un cadre clair : objectifs, périmètre, managers concernés.', i='compass'),
    dict(k='Questionnaire', h='Chaque manager répond.', p='Un questionnaire en ligne : style dominant, radar de maturité, points de vigilance.',
         who='Chaque manager', get='Le profil de chaque manager : style, maturité, vigilances.', i='form'),
    dict(k='Entretiens', h='J’écoute le terrain.', p='Des entretiens avec une partie des managers et de leurs collaborateurs.',
         who='Des managers et leurs collaborateurs', get='Ce qui se vit vraiment au quotidien.', i='chat'),
    dict(k='Rapport', h='Je vous montre ce que je vois.', p='Les forces, les points de vigilance et les priorités de votre management.',
         who='Vous', get='Un rapport écrit, avec vos priorités classées.', i='report'),
    dict(k='Plan d’action', h='Nous décidons de la suite.', p='Une restitution, puis un plan d’action : formation sur mesure, ateliers, outils.',
         who='Vous et moi', get='Un plan d’action concret.', i='flag'),
]
RECEIVE = ['Un rapport sur le management de vos équipes', 'Vos priorités, classées', 'Un plan d’action concret, présenté lors d’une restitution']
TITLE = '<div class="ctr"><span class="hand">L’audit, étape par étape</span><h3 class="h3c">Comment se déroule l’audit</h3></div>'
def checks(cls):
    return '<ul class="%s">%s</ul>' % (cls, ''.join('<li>%s%s</li>' % (I['check'], r) for r in RECEIVE))
PRICE = ('<div class="av-pr"><b>Sur devis</b><span>selon le nombre de managers</span>'
         '<a class="btn rdvbtn" href="%s" target="_blank" rel="noopener">Parler de l’audit %s</a></div>') % (RDV, ARR)

# A · Le parcours: a dark panel, 5 cards on a dashed line, each with what you get; the deliverables at the bottom
A = ('<section class="room" id="va"><div class="wrap"><div class="pa">'
     '<div class="pa-hd"><span class="hand">L’audit, étape par étape</span><h3 class="h3c">Comment se déroule l’audit</h3></div><ol class="pa-l">' +
     ''.join('<li class="pa-s"><span class="pa-n">%d</span><div class="pa-c"><span class="pa-ic">%s</span><span class="pa-k">%s</span><h4>%s</h4><p>%s</p>'
             '<p class="pa-g"><span>Vous obtenez</span>%s</p></div></li>' % (n + 1, I[s['i']], s['k'], s['h'], s['p'], s['get'])
             for n, s in enumerate(STEPS)) +
     '</ol><div class="pa-r"><div><p class="pa-rk">Ce que vous recevez</p>' + checks('av-ck') + '</div>' + PRICE + '</div></div></div></section>')

# B · La feuille de route: a vertical timeline; each step says who takes part and what you get; it ends on the deliverables
B = ('<section class="room" id="vb"><div class="wrap">' + TITLE + '<ol class="pb">' +
     ''.join('<li class="pb-s"><span class="pb-n">%d</span><div class="pb-c"><div><span class="pb-k">%s %s</span><h4>%s</h4><p>%s</p></div>'
             '<dl class="pb-m"><div><dt>Qui participe</dt><dd>%s</dd></div><div><dt>Vous obtenez</dt><dd>%s</dd></div></dl></div></li>'
             % (n + 1, I[s['i']], s['k'], s['h'], s['p'], s['who'], s['get']) for n, s in enumerate(STEPS)) +
     '<li class="pb-s pb-end"><span class="pb-n">' + I['gift'] + '</span><div class="pb-c"><div><span class="pb-k">À la fin de l’audit</span>'
     '<h4>Ce que vous recevez</h4>' + checks('av-ck') + '</div>' + PRICE + '</div></li></ol></div></section>')

# C · Le rapport: the 5 steps on the left, an illustrative preview of the audit report on the right
def radar():
    import math
    def pts(vals, r=46):
        return ' '.join('%.1f,%.1f' % (60 + r * v * math.cos(math.pi / 2 - k * math.pi / 3), 60 - r * v * math.sin(math.pi / 2 - k * math.pi / 3))
                        for k, v in enumerate(vals))
    rings = ''.join('<polygon class="pc-rg" points="%s"/>' % pts([f] * 6) for f in (1 / 3, 2 / 3, 1))
    spokes = ''.join('<line class="pc-rg" x1="60" y1="60" x2="%.1f" y2="%.1f"/>' % (60 + 46 * math.cos(math.pi / 2 - k * math.pi / 3), 60 - 46 * math.sin(math.pi / 2 - k * math.pi / 3)) for k in range(6))
    return '<svg class="pc-rd" viewBox="0 0 120 120" aria-hidden="true">%s%s<polygon class="pc-rv" points="%s"/></svg>' % (rings, spokes, pts([.85, .55, .75, .4, .9, .6]))
SK = lambda *w: ''.join('<span class="pc-sk" style="width:%d%%"></span>' % x for x in w)
C = ('<section class="room mint" id="vc"><div class="wrap">' + TITLE + '<div class="pc"><ol class="pc-l">' +
     ''.join('<li><span class="pc-n">%d</span><div><span class="pc-k">%s</span><h4>%s</h4><p>%s</p></div></li>' % (n + 1, s['k'], s['h'], s['p'])
             for n, s in enumerate(STEPS)) +
     '</ol><figure class="pc-f"><div class="pc-d"><div class="pc-hd"><div><span class="pc-o">Audit managérial</span><b>Rapport</b></div>'
     '<span class="pc-b">Ose prendre ta place</span></div>'
     '<div class="pc-g"><div class="pc-rw">' + radar() + '<span>Radar de maturité</span></div>'
     '<div><p class="pc-t">Vos forces</p>' + SK(92, 74) + '<p class="pc-t">Vos points de vigilance</p>' + SK(86, 62) + '</div></div>'
     '<p class="pc-t">Vos priorités, classées</p><ol class="pc-p">' + ''.join('<li><span>%d</span>%s</li>' % (k, SK(w)) for k, w in ((1, 88), (2, 70), (3, 54))) + '</ol>'
     '<p class="pc-t">Votre plan d’action</p><ul class="pc-a">' + ''.join('<li>%s%s</li>' % (I['check'], t) for t in ('Formation sur mesure', 'Ateliers', 'Outils')) + '</ul>'
     '</div><figcaption>Aperçu illustratif du rapport</figcaption></figure></div>'
     '<div class="pc-r"><div><p class="pa-rk">Ce que vous recevez</p>' + checks('av-ck') + '</div>' + PRICE + '</div></div></section>')

CSS = '''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.h3c{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.15;color:var(--ink);text-wrap:balance;}
.av-ck{list-style:none;margin:0;padding:0;display:grid;gap:10px;}
.av-ck li{display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:1.45;}
.av-ck svg{flex:none;width:22px;height:22px;padding:4px;margin-top:1px;border-radius:50%;background:var(--teal);color:#fff;}
.av-pr{display:flex;flex-direction:column;align-items:flex-start;gap:4px;}
.av-pr b{font-family:var(--display);font-weight:400;font-size:32px;line-height:1.1;}
.av-pr > span{font-size:15px;color:var(--muted);margin-bottom:10px;}
.av-pr .btn{width:auto;}
/* A */
.pa{padding:clamp(28px,4vw,52px);border-radius:34px;background-color:var(--pine);color:#fff;
  background-image:radial-gradient(circle at 88% 0%,rgba(255,140,66,.2),transparent 42%);box-shadow:0 34px 60px -36px rgba(8,80,85,.9);}
.pa-hd{text-align:center;} .pa-hd .hand{color:var(--ember);} .pa-hd .h3c{color:#fff;}
.pa-l{list-style:none;margin:40px 0 0;padding:0;position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;}
.pa-l::before{content:"";position:absolute;left:10%;right:10%;top:27px;border-top:2px dashed rgba(255,255,255,.3);}
.pa-s{position:relative;display:flex;flex-direction:column;align-items:center;gap:14px;}
.pa-n{position:relative;z-index:1;display:grid;place-items:center;flex:none;width:56px;height:56px;border-radius:50%;background:var(--ember);color:#2B1304;font-family:var(--display);font-size:24px;}
.pa-s:last-child .pa-n{background:#fff;}
.pa-c{flex:1;width:100%;display:flex;flex-direction:column;gap:8px;padding:20px 18px;border-radius:22px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.14);}
.pa-ic{display:block;width:34px;height:34px;color:var(--ember);} .pa-ic svg{width:100%;height:100%;}
.pa-k{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember);}
.pa-c h4{margin:0;font-family:var(--display);font-weight:400;font-size:21px;line-height:1.15;color:#fff;}
.pa-c p{margin:0;font-size:14.5px;line-height:1.5;color:var(--on-pine);}
.pa-c .pa-g{min-height:104px;margin-top:auto;padding-top:12px;border-top:1.5px dashed rgba(255,255,255,.2);font-weight:700;color:#fff;}
.pa-g span{display:block;margin-bottom:3px;font-size:11.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--on-pine-soft);}
.pa-r,.pc-r{margin-top:30px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px 40px;align-items:center;padding:28px 32px;border-radius:26px;background:#fff;color:var(--ink);}
.pa-rk{margin:0 0 12px;font-family:var(--display);font-size:24px;color:var(--pine);}
/* B */
.pb{list-style:none;max-width:980px;margin:44px auto 0;padding:0;position:relative;display:grid;gap:18px;}
.pb-s:not(:last-child)::before{content:"";position:absolute;left:30px;top:64px;bottom:-18px;border-left:3px dashed rgba(180,86,31,.4);}
.pb-s{position:relative;display:grid;grid-template-columns:64px minmax(0,1fr);gap:22px;align-items:start;}
.pb-n{position:relative;z-index:1;display:grid;place-items:center;width:64px;height:64px;border-radius:50%;background:#fff;border:3px solid var(--ember);font-family:var(--display);font-size:26px;color:var(--ember-ink);}
.pb-n svg{width:28px;height:28px;}
.pb-c{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:14px 28px;align-items:center;padding:22px 26px;border-radius:24px;background:#fff;border:2px solid var(--line);box-shadow:0 18px 30px -26px rgba(8,80,85,.6);}
.pb-k{display:flex;align-items:center;gap:8px;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.pb-k svg{width:20px;height:20px;}
.pb-c h4{margin:6px 0 4px;font-family:var(--display);font-weight:400;font-size:24px;line-height:1.15;color:var(--ink);}
.pb-c p{margin:0;font-size:15.5px;line-height:1.55;color:var(--ink);}
.pb-m{margin:0;display:grid;gap:10px;padding:14px 16px;border-radius:16px;background:var(--mint);}
.pb-m dt{font-size:11.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--teal);}
.pb-m dd{margin:2px 0 0;font-weight:700;font-size:15px;line-height:1.4;color:var(--ink);}
.pb-s.pb-end .pb-n{background:var(--pine);border-color:var(--pine);color:var(--ember);}
.pb-s.pb-end .pb-c{background:var(--pine);border-color:var(--pine);color:#fff;grid-template-columns:minmax(0,1fr) auto;padding:28px 30px;box-shadow:0 30px 50px -30px rgba(8,80,85,.9);}
.pb-s.pb-end .pb-k{color:var(--ember);} .pb-s.pb-end h4{color:#fff;margin-bottom:14px;}
.pb-s.pb-end .av-ck li{color:#fff;} .pb-s.pb-end .av-ck svg{background:var(--ember);color:#2B1304;}
.pb-s.pb-end .av-pr b{color:#fff;} .pb-s.pb-end .av-pr > span{color:var(--on-pine-soft);}
/* C */
.pc{margin-top:44px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:start;}
.pc-l{list-style:none;margin:0;padding:0;display:grid;}
.pc-l li{display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;padding:18px 0;border-bottom:1.5px dashed rgba(8,80,85,.2);}
.pc-l li:first-child{padding-top:0;}
.pc-n{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:var(--ember);color:#fff;font-family:var(--display);font-size:22px;}
.pc-l li:last-child .pc-n{background:var(--pine);}
.pc-k{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.pc-l h4{margin:4px 0;font-family:var(--display);font-weight:400;font-size:22px;line-height:1.15;color:var(--ink);}
.pc-l p{margin:0;font-size:15px;line-height:1.5;color:var(--ink);}
.pc-f{margin:0;position:sticky;top:96px;}
.pc-f figcaption{margin-top:14px;text-align:center;font-size:13px;color:var(--muted);}
.pc-d{padding:30px 32px 32px;border-radius:12px;background:#fff;box-shadow:0 34px 60px -32px rgba(8,80,85,.75);transform:rotate(1.2deg);}
.pc-hd{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;padding-bottom:14px;margin-bottom:18px;border-bottom:4px double var(--pine);}
.pc-o{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal);}
.pc-hd b{font-family:var(--display);font-weight:400;font-size:32px;line-height:1.1;color:var(--ink);}
.pc-b{font-family:var(--hand);font-weight:700;font-size:20px;color:var(--ember-ink);}
.pc-g{display:grid;grid-template-columns:130px minmax(0,1fr);gap:20px;align-items:center;margin-bottom:6px;}
.pc-rw{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:11.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--teal);text-align:center;}
.pc-rd{width:120px;height:120px;}
.pc-rd .pc-rg{fill:none;stroke:rgba(8,80,85,.18);stroke-width:1;} .pc-rd .pc-rv{fill:rgba(255,140,66,.3);stroke:var(--ember);stroke-width:2;}
.pc-t{margin:14px 0 8px;font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--ember-ink);}
.pc-g .pc-t:first-child{margin-top:0;}
.pc-sk{display:block;height:9px;margin-bottom:7px;border-radius:9px;background:rgba(8,80,85,.1);}
.pc-p{list-style:none;margin:0;padding:0;display:grid;gap:8px;}
.pc-p li{display:grid;grid-template-columns:24px minmax(0,1fr);gap:10px;align-items:center;}
.pc-p li span:first-child{display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--pine);color:#fff;font-size:12px;font-weight:800;}
.pc-p .pc-sk{margin:0;}
.pc-a{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px;}
.pc-a li{display:flex;align-items:center;gap:6px;padding:7px 12px;border-radius:999px;background:var(--mint);font-weight:700;font-size:14px;color:var(--pine);}
.pc-a svg{width:16px;height:16px;color:var(--teal);}
@media (max-width:1020px){
  .pa-l{grid-template-columns:minmax(0,1fr);gap:16px;}
  .pa-l::before{display:none;}
  .pa-s{flex-direction:row;align-items:flex-start;}
  .pa-s:not(:last-child)::after{content:"";position:absolute;left:27px;top:56px;bottom:-16px;border-left:2px dashed rgba(255,255,255,.3);}
  .pa-c .pa-g{min-height:0;}
}
@media (max-width:860px){
  .pa-r,.pc-r{grid-template-columns:minmax(0,1fr);padding:24px 22px;}
  .pa{padding:32px 16px 16px;border-radius:28px;}
  .pa-s{gap:10px;} .pa-n{width:40px;height:40px;font-size:19px;}
  .pa-s:not(:last-child)::after{left:19px;top:40px;}
  .pa-c{padding:18px 16px;} .pa-ic{width:28px;height:28px;}
  .pb-s:not(:last-child)::before{left:20px;top:44px;}
  .pb-s{grid-template-columns:44px minmax(0,1fr);gap:14px;}
  .pb-n{width:44px;height:44px;font-size:20px;border-width:2.5px;} .pb-n svg{width:22px;height:22px;}
  .pb-c,.pb-s.pb-end .pb-c{grid-template-columns:minmax(0,1fr);padding:20px 18px;}
  .pc{grid-template-columns:minmax(0,1fr);gap:40px;}
  .pc-f{position:static;} .pc-d{transform:none;padding:24px 20px;}
  .pc-g{grid-template-columns:minmax(0,1fr);justify-items:center;} .pc-g > div:last-child{width:100%;}
}
'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>Audit · 3 visuels des étapes</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Proposition %s</b><span>%s</span></div>' % (k, t)
body = ('<main>' + lab('A', 'Le parcours : un bandeau foncé, 5 cartes et ce que vous obtenez à chaque étape') + A +
        lab('B', 'La feuille de route : qui participe et ce que vous obtenez, étape par étape') + B +
        lab('C', 'Le rapport : les étapes, et un aperçu du rapport que vous recevez') + C + '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT)
