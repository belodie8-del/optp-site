"""TEST: 3 visual proposals for the "3 façons de travailler ensemble" section of the companies page, same content each
time, on one comparison page in the scratchpad (the real site is not touched).
    python3 make_3facons_variants.py [output.html]"""
import sys
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/trois-facons-variantes.html'
ARR = '<span aria-hidden="true">→</span>'
_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
ICONS = [_I % '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/><path d="M8 10.5h5M10.5 8v5"/>',
         _I % '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/><path d="M7 12l3-3 2 2 4-4"/>',
         _I % '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M8 8V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 13h18M10 13v2h4v-2"/>']
OFFERS = [
 dict(v='Comprendre', name='L’audit managérial', new=True, q='Vous sentez que quelque chose bloque, sans savoir quoi ?',
      why='Pour savoir ce qui ne fonctionne pas dans le management de vos équipes, avant d’agir.',
      facts=['Questionnaire, entretiens et rapport', 'Un plan d’action concret'], price='Sur devis', link=('#audit', 'Découvrir l’audit')),
 dict(v='Former', name='Les formations sur mesure', new=False, q='Vos managers manquent de méthode au quotidien ?',
      why='Pour donner à vos managers une méthode qu’ils appliquent dès le lendemain.',
      facts=['7 programmes, d’une demi-journée à 3 jours', 'Sur site, à distance ou hybride'], price='Sur devis · OPCO possible', link=('#programmes', 'Voir les programmes')),
 dict(v='Outiller', name='Le Winter Pack PME', new=False, q='Chaque manager fait ses entretiens à sa façon ?',
      why='Pour que tous vos managers mènent leurs entretiens avec la même méthode.',
      facts=['8 outils prêts à l’emploi : trames d’entretien, OTO, réunion d’équipe…', 'De 5 à 20 managers'], price='Dès 490 €', link=('https://winterpack.oseprendretaplace.fr/', 'Découvrir le Winter Pack')),
]
HEAD = ('<div class="ctr"><span class="hand">Comment je vous accompagne</span><h2 class="h2">3 façons de travailler ensemble</h2>'
        '<p class="sub">Chaque offre répond à un besoin. Vous pouvez en choisir une, ou les enchaîner : comprendre, former, puis outiller vos managers.</p></div>')

def facts(o): return '<ul>' + ''.join('<li>%s</li>' % f for f in o['facts']) + '</ul>'
def nv(o): return '<span class="nv">Nouveau</span>' if o['new'] else ''
def foot(o, cls): return '<div class="%s"><b>%s</b><a href="%s">%s %s</a></div>' % (cls, o['price'], o['link'][0], o['link'][1], ARR)

# A · le chemin: a dashed route through 3 milestones, no boxes
A = ('<section class="room mint va" id="a"><div class="wrap">' + HEAD + '<ol class="va-l">' + ''.join(
    '<li><div class="va-m"><span class="va-i">%s</span></div><span class="va-n">Étape %d</span><span class="va-v">%s</span><h3>%s %s</h3><p class="va-w">%s</p>%s%s</li>'
    % (ICONS[i], i + 1, o['v'], o['name'], nv(o), o['why'], facts(o), foot(o, 'va-f')) for i, o in enumerate(OFFERS)) + '</ol></div></section>')

# B · l'escalier: 3 steps getting higher, from peach to pine
B = ('<section class="room vb" id="b"><div class="wrap">' + HEAD + '<ol class="vb-l">' + ''.join(
    '<li class="vb-s s%d"><div class="vb-top"><span class="vb-n">%d</span><span class="vb-v">%s</span>%s</div><h3>%s</h3><p class="vb-w">%s</p>%s%s</li>'
    % (i + 1, i + 1, o['v'], nv(o), o['name'], o['why'], facts(o), foot(o, 'vb-f')) for i, o in enumerate(OFFERS)) + '</ol></div></section>')

# C · votre besoin: one row per question, the offer that answers it, and its button
C = ('<section class="room peach vc" id="c"><div class="wrap">' + HEAD + '<div class="vc-l">' + ''.join(
    '<article class="vc-r"><div class="vc-q"><span class="vc-i">%s</span><p>%s</p></div>'
    '<div class="vc-o"><span class="vc-v">%s</span><h3>%s %s</h3><p>%s</p>%s</div>'
    '<div class="vc-p"><b>%s</b><a class="btn %s" href="%s">%s %s</a></div></article>'
    % (ICONS[i], o['q'], o['v'], o['name'], nv(o), o['why'], facts(o), o['price'], 'rdvbtn' if i == 0 else 'soft', o['link'][0], o['link'][1], ARR)
    for i, o in enumerate(OFFERS)) + '</div></div></section>')

CSS = '''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.nv{display:inline-block;vertical-align:middle;margin-left:6px;padding:4px 10px;border-radius:999px;background:var(--ember);color:#2B1304;font-family:var(--body);font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;}
/* A */
.va-l{list-style:none;margin:56px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:34px;position:relative;}
.va-l::before{content:"";position:absolute;left:16%;right:16%;top:44px;border-top:3px dashed rgba(180,86,31,.45);}
.va-l li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;}
.va-m{display:grid;place-items:center;width:88px;height:88px;border-radius:50%;background:#fff;box-shadow:0 0 0 10px var(--mint),0 18px 30px -18px rgba(8,80,85,.6);margin-bottom:10px;position:relative;z-index:1;}
.va-l li:first-child .va-m{background:var(--pine);}
.va-i{width:40px;height:40px;color:var(--ember-ink);} .va-l li:first-child .va-i{color:var(--ember);} .va-i svg{width:100%;height:100%;}
.va-n{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);}
.va-v{font-family:var(--hand);font-weight:700;font-size:30px;line-height:1;color:var(--ember-ink);}
.va h3{margin:4px 0 0;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.15;}
.va-w{margin:0;max-width:30ch;font-weight:700;color:var(--pine);line-height:1.5;}
.va ul{list-style:none;margin:2px 0 0;padding:0;display:grid;gap:4px;font-size:15px;color:var(--muted);}
.va-f{margin-top:8px;display:flex;flex-direction:column;align-items:center;gap:4px;}
.va-f b{font-weight:800;font-size:15px;} .va-f a{font-weight:800;color:var(--ember-ink);text-decoration:none;}
/* B */
.vb-l{list-style:none;margin:56px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;align-items:end;}
.vb-s{display:flex;flex-direction:column;gap:10px;padding:28px 26px 24px;border-radius:26px 26px 10px 10px;}
.vb-s.s1{background:var(--peach2);min-height:390px;} .vb-s.s2{background:var(--mint);min-height:440px;} .vb-s.s3{background:var(--pine);color:#fff;min-height:490px;}
.vb-top{display:flex;align-items:center;gap:12px;flex-wrap:wrap;}
.vb-n{font-family:var(--display);font-size:54px;line-height:1;color:var(--ember-ink);} .s3 .vb-n{color:var(--ember);}
.vb-v{font-family:var(--hand);font-weight:700;font-size:30px;line-height:1;color:var(--pine);} .s3 .vb-v{color:#fff;}
.vb h3{margin:6px 0 0;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.15;} .s3 h3{color:#fff;}
.vb-w{margin:0;font-weight:700;color:var(--pine);line-height:1.5;} .s3 .vb-w{color:#fff;}
.vb ul{margin:0;padding-left:18px;display:grid;gap:4px;font-size:15px;color:var(--muted);} .s3 ul{color:var(--on-pine-soft);}
.vb-f{margin-top:auto;padding-top:14px;border-top:1.5px dashed rgba(8,80,85,.2);display:flex;flex-direction:column;gap:4px;}
.s3 .vb-f{border-top-color:rgba(255,255,255,.25);}
.vb-f b{font-weight:800;font-size:15px;} .vb-f a{font-weight:800;color:var(--ember-ink);text-decoration:none;} .s3 .vb-f a{color:var(--ember);}
/* C */
.vc-l{margin-top:48px;display:grid;gap:16px;}
.vc-r{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.3fr) minmax(0,.6fr);gap:28px;align-items:center;padding:26px 30px;border-radius:26px;background:#fff;border:2px solid var(--line);box-shadow:0 22px 36px -32px rgba(8,80,85,.6);}
.vc-r:first-child{border-color:var(--pine);}
.vc-q{display:flex;gap:14px;align-items:flex-start;}
.vc-i{flex:none;display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:var(--peach);color:var(--ember-ink);padding:10px;} .vc-i svg{width:100%;height:100%;}
.vc-q p{margin:0;font-family:var(--display);font-size:22px;line-height:1.25;color:var(--pine);}
.vc-v{font-family:var(--hand);font-weight:700;font-size:24px;line-height:1;color:var(--ember-ink);}
.vc-o h3{margin:4px 0 6px;font-family:var(--display);font-weight:400;font-size:24px;line-height:1.15;}
.vc-o p{margin:0 0 6px;color:var(--ink);line-height:1.5;}
.vc-o ul{margin:0;padding-left:18px;display:grid;gap:2px;font-size:14.5px;color:var(--muted);}
.vc-p{display:flex;flex-direction:column;align-items:flex-start;gap:10px;}
.vc-p b{font-weight:800;font-size:15px;} .vc-p .btn{width:auto;padding:12px 18px;font-size:14.5px;}
@media (max-width:900px){
  .va-l{grid-template-columns:minmax(0,1fr);gap:40px;} .va-l::before{display:none;}
  .vb-l{grid-template-columns:minmax(0,1fr);} .vb-s.s1,.vb-s.s2,.vb-s.s3{min-height:0;} .vb-s.s2{margin-left:18px;} .vb-s.s3{margin-left:36px;}
  .vc-r{grid-template-columns:minmax(0,1fr);gap:16px;}
}
'''
s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>3 façons · 3 visuels</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Proposition %s</b><span>%s</span></div>' % (k, t)
body = ('<main>' + lab('A', 'Le chemin : une frise qui relie les 3 étapes') + A + lab('B', 'L’escalier : 3 marches qui montent') + B +
        lab('C', 'Votre besoin : une question, une réponse') + C + '</main>')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT)
