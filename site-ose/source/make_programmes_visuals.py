"""TEST: 4 other ways to show the training programmes of the « Entreprises » page, asked by Élodie (« tu aurais d'autres
visuels à me proposer ? »). Every version is built from blocks that already exist on formations.html, so it stays
coherent with her site: the module cards (.md), the « Parcours complet » card (.oc), the option cards (.pk) and the
numbered circles of « Les étapes » (.stp-n). The programmes are read from make_entreprise_test.py, unchanged.
One comparison page in the scratchpad; the real site is not touched.
    python3 make_programmes_visuals.py [output.html]"""
import ast, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/programmes-visuels.html'

b = open(os.path.join(HERE, 'make_entreprise_test.py'), encoding='utf-8').read()
PROGRAMMES = ast.literal_eval(re.search(r'^PROGRAMMES = (\[.*?^\])', b, re.S | re.M).group(1))
RDV_CONTACT = 'https://oseprendretaplace.fr/contact'
CHK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7.5 12.5l3 3 6-6.5"/></svg>'
CHV = '<svg class="md-chv" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
ARR = '<span aria-hidden="true">→</span>'
# flat list: (group, title, duration, public, objectives)
FLAT = [(g, t, d, p, o) for g, ps in PROGRAMMES for (t, d, p, o) in ps]
TT = 'Travail temporaire'
HEAD = ('<div class="ctr"><span class="hand">Formations sur mesure</span><h2 class="h2">Des programmes construits pour vos managers</h2>'
        '<p class="sub">Chaque programme part de vos situations réelles. Voici ceux que j’anime déjà, à adapter à votre contexte.</p></div>')
li = lambda items, cls: '<ul class="%s">' % cls + ''.join('<li>%s<span>%s</span></li>' % (CHK, i) for i in items) + '</ul>'
foot = lambda cls='pv-f': ('<div class="%s"><span>Sur devis</span><a href="%s">Demander le programme %s</a></div>' % (cls, RDV_CONTACT, ARR))
short = lambda d: d.split(' · ')[0]           # « 2 jours · 14 h » -> « 2 jours »
days = lambda d: {'2 jours': '2 j', '3 jours': '3 j', 'Une demi-journée': '½ j'}.get(short(d), short(d))

# A · Comme les modules: the module cards of formations.html (top border, big number, objectives folded away)
def card_md(n, g, t, d, p, o, side):
    return ('<article class="md %s"><div class="md-top"><div class="md-h"><span class="md-n">%02d</span><div><span class="md-k">%s</span>'
            '<h3>%s</h3><p class="md-t">%s</p></div></div><p class="md-d"><b>Pour qui :</b> %s</p></div>'
            '<details class="md-dt"><summary><span>Les objectifs</span><span class="md-c">%d</span>%s</summary>%s</details>%s</article>'
            % (side, n, d, t, g, p, len(o), CHV, li(o, 'md-l'), foot()))
def variant_a():
    left = [x for x in FLAT if x[0] != TT]; right = [x for x in FLAT if x[0] == TT]
    col = lambda pill, side, items, start: ('<div class="mds-c"><p class="mdg-t %s">%s</p>' % (side, pill) +
                                            ''.join(card_md(start + i, *x, side) for i, x in enumerate(items)) + '</div>')
    return ('<div class="mds">' + col('<b>Tous secteurs</b>', 'ga', left, 1) +
            col('<b>Travail temporaire</b>', 'gb', right, len(left) + 1) + '</div>')

# B · Le parcours en avant: the two programmes that follow each other in the pine « Parcours complet » card,
# the three others as option cards
def variant_b():
    (g1, t1, d1, p1, o1), (g2, t2, d2, p2, o2) = FLAT[0], FLAT[1]
    step = lambda g, t, d, p, o, n: ('<div class="pb-s"><span class="pb-n">%d</span><span class="trk-k">%s · %s</span><h3>%s</h3>'
                                     '<p class="oc-w">Pour qui : %s</p>%s</div>' % (n, g, d, t, p, li(o, 'oc-l')))
    feat = ('<article class="oc pb-oc">' + step(g1, t1, d1, p1, o1, 1) + '<span class="pb-x" aria-hidden="true">→</span>' +
            step(g2, t2, d2, p2, o2, 2) + '<div class="pb-f">' + foot('pb-ff') + '</div></article>')
    pk = lambda g, t, d, p, o: ('<article class="pk"><span class="trk-k">%s</span><h3>%s</h3><p class="pk-n">%s</p>'
                                '<p class="pk-w">Pour qui : %s</p>%s%s</article>' % (d, t, g, p, li(o, 'pk-l'), foot('pk-f pv-pk')))
    return feat + '<div class="pks pb-pks">' + ''.join(pk(*x) for x in FLAT[2:]) + '</div>'

# C · Par public: the group names become tabs, one group visible at a time
def variant_c():
    tabs = ''.join('<button type="button" role="tab" id="pc-t%d" aria-controls="pc-p%d" aria-selected="%s" tabindex="%d">%s</button>'
                   % (i, i, 'true' if i == 0 else 'false', 0 if i == 0 else -1, g) for i, (g, ps) in enumerate(PROGRAMMES))
    row = lambda t, d, p, o: ('<article class="pc-c"><div class="pc-a"><span class="trk-k">%s</span><h3>%s</h3><p class="pc-p"><b>Pour qui :</b> %s</p>%s</div>'
                              '<div class="pc-b"><p class="pc-k">Les objectifs</p>%s</div></article>' % (d, t, p, foot(), li(o, 'pk-l')))
    panels = ''.join('<div class="pc-pn" role="tabpanel" id="pc-p%d" aria-labelledby="pc-t%d"%s>%s</div>'
                     % (i, i, '' if i == 0 else ' hidden', ''.join(row(*x) for x in ps)) for i, (g, ps) in enumerate(PROGRAMMES))
    return '<div class="pc"><div class="pc-tl" role="tablist" aria-label="Choisir un public">' + tabs + '</div>' + panels + '</div>'

# D · La liste courte: one line per programme with its duration in a numbered circle, objectives on demand
def variant_d():
    rows = ''.join('<li class="pd-r%s"><span class="stp-n pd-n">%s</span><div class="pd-m"><span class="trk-k">%s · %s</span><h3>%s</h3>'
                   '<p>%s</p><details class="pd-dt"><summary>Voir les objectifs %s</summary>%s</details></div>'
                   '<a class="pd-a" href="%s">Demander le programme %s</a></li>'
                   % (' tt' if g == TT else '', days(d), g, d, t, p, CHV, li(o, 'pk-l'), RDV_CONTACT, ARR) for g, t, d, p, o in FLAT)
    return '<ol class="pd">' + rows + '</ol>'

CSS = r'''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
main > .room{padding-block:clamp(56px,7vw,96px);}
.pv-f{margin-top:16px;padding-top:14px;border-top:1.5px dashed var(--line);display:flex;justify-content:space-between;align-items:center;gap:10px 16px;flex-wrap:wrap;}
.pv-f span,.pv-pk span{font-weight:800;color:var(--ink);}
.pv-f a,.pv-pk a,.pd-a{font-weight:800;color:var(--ember-ink);text-decoration:none;}
.pv-f a:hover,.pv-pk a:hover,.pd-a:hover{text-decoration:underline;}
.md-d b{color:var(--pine);} .md.gb .md-d b{color:var(--ember-ink);}
.md .md-k{color:var(--teal);} .md.gb .md-k{color:var(--ember-ink);}
/* B */
.pb-oc{grid-template-columns:minmax(0,1fr) 48px minmax(0,1fr);gap:24px 20px;}
.pb-s{min-width:0;display:flex;flex-direction:column;gap:6px;}
.pb-n{display:grid;place-items:center;width:52px;height:52px;margin-bottom:8px;border-radius:50%;background:var(--ember);color:#2B1304;font-family:var(--display);font-size:24px;}
.pb-s h3{margin:0 0 6px;font-size:clamp(26px,2.6vw,34px);}
.pb-s .oc-w{margin:0 0 14px;}
.pb-x{align-self:center;display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.1);color:var(--ember);font-size:24px;font-weight:800;}
.pb-f{grid-column:1 / -1;}
.pb-ff{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding-top:18px;border-top:1.5px dashed rgba(255,255,255,.2);}
.pb-ff span{font-family:var(--display);font-size:30px;color:#FFCFA3;}
.pb-ff a{font-weight:800;color:#fff;text-decoration:none;} .pb-ff a:hover{text-decoration:underline;}
.pb-pks{grid-template-columns:repeat(3,minmax(0,1fr));}
.pb-pks .pk{padding:30px 26px;}
.pb-pks .pk:first-child{border-top:6px solid var(--teal);}
.pb-pks .pk:nth-child(2){border-top:6px solid var(--ember);}
.pb-pks .pk h3{font-size:24px;line-height:1.2;}
.pb-pks .pk-n{margin:0;font-size:24px;}
.pb-pks .pk-w{font-size:15px;}
.pv-pk b,.pv-pk span{font-family:var(--body);font-size:16px;}
/* C */
.pc{margin-top:44px;}
.pc-tl{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;}
.pc-tl button{padding:12px 22px;border-radius:999px;border:2px solid var(--line);background:#fff;font:inherit;font-weight:800;font-size:15.5px;color:var(--pine);cursor:pointer;}
.pc-tl button:hover{border-color:var(--teal);}
.pc-tl button[aria-selected=true]{background:var(--teal);border-color:var(--teal);color:#fff;}
.pc-tl button:focus-visible{outline:3px solid var(--ember);outline-offset:2px;}
.pc-pn{margin-top:26px;display:grid;gap:20px;} .pc-pn[hidden]{display:none;}
.pc-c{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px 40px;padding:clamp(26px,3.6vw,40px);border-radius:28px;background:#fff;border-top:6px solid var(--teal);box-shadow:0 20px 36px -30px rgba(8,80,85,.7);}
.pc-a{min-width:0;display:flex;flex-direction:column;gap:8px;}
.pc-a h3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(26px,2.8vw,34px);line-height:1.15;color:var(--ink);}
.pc-p{margin:0;font-size:16px;line-height:1.55;color:var(--ink);} .pc-p b{color:var(--pine);}
.pc-a .pv-f{margin-top:auto;}
.pc-b{min-width:0;padding:22px 24px;border-radius:20px;background:var(--mint);}
.pc-k{margin:0 0 12px;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--pine);}
/* D */
.pd{list-style:none;margin:44px auto 0;padding:0;max-width:980px;display:grid;gap:14px;}
.pd-r{display:grid;grid-template-columns:72px minmax(0,1fr) auto;gap:6px 24px;align-items:start;padding:24px 28px;border-radius:24px;background:#fff;border:2px solid var(--line);}
.pd-n{width:64px;height:64px;margin:0;font-size:22px;box-shadow:0 0 0 6px var(--mint);background:var(--teal);color:#fff;}
.pd-r.tt .pd-n{background:var(--ember);color:#2B1304;box-shadow:0 0 0 6px var(--peach);}
.pd-r.tt .trk-k{color:var(--ember-ink);}
.pd-m{min-width:0;}
.pd-m h3{margin:4px 0 4px;font-family:var(--display);font-weight:400;font-size:clamp(22px,2.2vw,26px);line-height:1.2;color:var(--ink);}
.pd-m > p{margin:0;font-size:15.5px;line-height:1.5;color:var(--muted);}
.pd-dt{margin-top:10px;}
.pd-dt summary{list-style:none;display:inline-flex;align-items:center;gap:6px;cursor:pointer;font-weight:800;font-size:15px;color:var(--pine);}
.pd-dt summary::-webkit-details-marker{display:none;}
.pd-dt summary .md-chv{width:18px;height:18px;margin:0;}
.pd-dt[open] .md-chv{transform:rotate(180deg);}
.pd-dt summary:focus-visible{outline:3px solid var(--ember);outline-offset:3px;border-radius:6px;}
.pd-dt .pk-l{margin-top:12px;}
.pd-a{align-self:center;white-space:nowrap;}
@media (max-width:1020px){.pb-oc{grid-template-columns:minmax(0,1fr);} .pb-x{transform:rotate(90deg);justify-self:start;} .pb-pks{grid-template-columns:minmax(0,1fr);}
  .pc-c{grid-template-columns:minmax(0,1fr);}}
@media (max-width:640px){.pd-r{grid-template-columns:56px minmax(0,1fr);padding:20px 18px;} .pd-n{width:50px;height:50px;font-size:18px;} .pd-a{grid-column:2;justify-self:start;}
  .pc-tl{justify-content:flex-start;} .pc-tl button{padding:10px 16px;font-size:14.5px;} .vlab span{display:block;margin:8px 0 0;}}
'''

JS = r'''<script>
(function(){var tabs=[].slice.call(document.querySelectorAll('.pc-tl [role=tab]'));if(!tabs.length)return;
function show(n,focus){tabs.forEach(function(t,i){var on=i===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById('pc-p'+i).hidden=!on;});if(focus)tabs[n].focus();}
tabs.forEach(function(t,i){t.addEventListener('click',function(){show(i);});
t.addEventListener('keydown',function(e){var n=null;if(e.key==='ArrowRight')n=(i+1)%tabs.length;else if(e.key==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;
else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();show(n,true);}});});})();
</script>'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>Programmes · 4 présentations</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Version %s</b><span>%s</span></div>' % (k, t)
box = lambda id_, inner: '<section class="room peach" id="%s"><div class="wrap">%s%s</div></section>' % (id_, HEAD, inner)
body = ('<main>' +
        lab('A', 'Comme les modules de la page formations : objectifs repliés, on les ouvre au besoin') + box('pa', variant_a()) +
        lab('B', 'Le parcours en avant : les deux programmes qui se suivent dans la grande carte verte') + box('pb', variant_b()) +
        lab('C', 'Par public : on choisit Prise de poste, Managers confirmés…, un seul groupe à la fois') + box('pc', variant_c()) +
        lab('D', 'La liste courte : une ligne par programme, objectifs à la demande') + box('pd', variant_d()) + '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »') + JS
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT, len(FLAT), 'programmes')
