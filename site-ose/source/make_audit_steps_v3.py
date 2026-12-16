"""TEST: 3 more ways to show « Comment se déroule l'audit », asked by Élodie on 16 December (« propose moi 3 autres visuels »).
Same content as the test page (AUDIT_STEPS6, STEP_DETAILS, STEP_ICONS, read from make_entreprise_test.py). One comparison page
in the scratchpad; the real site is not touched.
    python3 make_audit_steps_v3.py [output.html]"""
import ast, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/audit-etapes-v3.html'

b = open(os.path.join(HERE, 'make_entreprise_test.py'), encoding='utf-8').read()
grab = lambda name: ast.literal_eval(re.search(r'^%s = (\[.*?^\])' % name, b, re.S | re.M).group(1))
STEPS, ICONS, DET = grab('AUDIT_STEPS6'), grab('STEP_ICONS'), grab('STEP_DETAILS')   # (label, headline, text), svg, (fait, apport)
HEAD = '<div class="v3h"><span class="hand">L’audit, étape par étape</span><h2 class="h2">Comment se déroule l’audit</h2></div>'
ico = lambda i, cls='vi': '<span class="%s" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span>' % (cls, ICONS[i])
num = lambda i: '%02d' % (i + 1)
gain = lambda i: '<p class="va"><span aria-hidden="true">→</span>%s</p>' % DET[i][1]
fait = lambda i: '<p class="vf">%s</p>' % DET[i][0]

def card(i, cls=''):
    k, h, _ = STEPS[i]
    return ('<div class="vc%s"><div class="vt">%s<span class="vk">%s · %s</span></div><p class="vhd">%s</p>%s%s</div>'
            % (cls, ico(i), num(i), k, h, fait(i), gain(i)))

# A · « Écrit, dit, réel »: her own line from her document (« Je regarde ce qui est écrit, ce qui est dit, et ce qui se passe
# réellement ») sorts the steps into three sources, which meet in the report, then the plan d'action.
def variant_a():
    col = lambda title, idx: '<div class="xa-col"><p class="xa-t">%s</p>%s</div>' % (title, ''.join(card(i) for i in idx))
    return ('<p class="xa-q">« Je regarde ce qui est écrit, ce qui est dit, et ce qui se passe réellement. »</p>'
            '<div class="xa-g">' + col('Ce qui est écrit', [0]) + col('Ce qui est dit', [1, 3]) + col('Ce qui se passe réellement', [2]) + '</div>'
            '<div class="xa-join" aria-hidden="true"><i></i></div>'
            '<div class="xa-end">' + card(4) + '<span class="xa-ar" aria-hidden="true">→</span>' + card(5, ' vend') + '</div>')

# B · La frise: one line down the middle, the steps alternate left and right; « Terrain » (her word) marks steps 3 and 4
def variant_b():
    rows = ''.join('<li class="xb-r%s"><span class="xb-n" aria-hidden="true">%s</span>%s%s</li>'
                   % (' xb-l' if i % 2 == 0 else ' xb-rt', num(i), '<span class="xb-tag">Terrain</span>' if i in (2, 3) else '',
                      card(i, ' vend' if i == 5 else '')) for i in range(6))
    return '<ol class="xb">' + rows + '</ol>'

# C · Le tableau: for each step, what I do on the left, what it brings on the right (« on dit ce qu'on fait mais pas ce que ça apporte »)
def variant_c():
    rows = ''.join('<div class="xc-r%s"><div class="xc-s">%s<div><span class="vk">%s · %s</span><p class="vhd">%s</p></div></div>'
                   '<div class="xc-f"><span class="xc-m">Ce que je fais</span><p>%s</p></div>'
                   '<div class="xc-a"><span class="xc-m">Ce que ça vous apporte</span><p><span aria-hidden="true">→</span>%s</p></div></div>'
                   % (' xc-last' if i == 5 else '', ico(i), num(i), STEPS[i][0], STEPS[i][1], DET[i][0], DET[i][1]) for i in range(6))
    return ('<div class="xc"><div class="xc-h" aria-hidden="true"><span>Étape</span><span>Ce que je fais</span><span>Ce que ça vous apporte</span></div>'
            + rows + '</div>')

CSS = r'''
html.oa .oa-r{opacity:1!important;translate:0 0!important;}
.vlab{max-width:1160px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{display:block;margin-top:8px;color:var(--muted);font-size:15px;}
.v3h{margin-bottom:34px;}
/* shared card */
.vc{display:flex;flex-direction:column;gap:10px;padding:22px 22px 20px;border-radius:24px;background:var(--paper);box-shadow:0 18px 40px -30px rgba(29,42,40,.45);min-width:0;}
.vt{display:flex;align-items:center;gap:12px;}
.vi{display:grid;place-items:center;flex:none;width:46px;height:46px;border-radius:50%;background:var(--mint);color:var(--teal);}
.vi svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.vk{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.vhd{margin:0;font-family:var(--display);font-size:20px;line-height:1.22;color:var(--ink);text-wrap:balance;}
.vf{margin:0;padding-top:10px;border-top:1.5px dashed var(--line);font-size:14.5px;line-height:1.5;color:var(--muted);}
.va{margin:2px 0 0;display:grid;grid-template-columns:18px minmax(0,1fr);gap:6px;padding:11px 13px;border-radius:14px;background:var(--peach);font-weight:800;font-size:14.5px;line-height:1.45;color:var(--pine);}
.va span{color:var(--ember-ink);}
.vend{background:var(--pine);} .vend .vi{background:var(--ember);color:#2B1304;} .vend .vk{color:#FFCFA3;} .vend .vhd{color:#fff;}
.vend .vf{border-color:rgba(255,255,255,.2);color:#D5EBEB;} .vend .va{background:rgba(255,255,255,.1);color:#FFE1C8;} .vend .va span{color:var(--ember);}

/* A · écrit, dit, réel */
.xa-q{margin:-14px 0 30px;font-family:var(--hand);font-weight:700;font-size:clamp(24px,2.6vw,30px);line-height:1.15;color:var(--teal);}
.xa-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:start;}
.xa-col{display:flex;flex-direction:column;gap:14px;padding:16px;border-radius:30px;background:rgba(15,134,138,.08);}
.xa-t{margin:2px 6px 2px;font-family:var(--display);font-size:22px;line-height:1.15;color:var(--pine);}
.xa-join{position:relative;height:56px;margin:0 16.6%;border:2.5px solid rgba(15,134,138,.45);border-top:0;border-radius:0 0 26px 26px;}
.xa-join i{position:absolute;left:50%;bottom:-30px;width:2.5px;height:30px;margin-left:-1.25px;background:rgba(15,134,138,.45);}
.xa-join i::after{content:"";position:absolute;left:50%;bottom:-6px;margin-left:-7px;border:7px solid transparent;border-top:9px solid rgba(15,134,138,.7);border-bottom:0;}
.xa-end{margin:44px auto 0;max-width:860px;display:grid;grid-template-columns:minmax(0,1fr) 34px minmax(0,1fr);gap:14px;align-items:center;}
.xa-ar{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ember);color:#2B1304;font-weight:800;}
@media (max-width:900px){.xa-g{grid-template-columns:minmax(0,1fr);} .xa-join{height:34px;margin:0 auto;width:0;border:0;border-left:2.5px solid rgba(15,134,138,.45);border-radius:0;}
  .xa-join i{left:-1.25px;bottom:-14px;height:14px;margin-left:0;} .xa-end{grid-template-columns:minmax(0,1fr);margin-top:24px;} .xa-ar{justify-self:center;transform:rotate(90deg);}}

/* B · la frise */
.xb{position:relative;list-style:none;margin:0;padding:0;display:grid;gap:18px;}
.xb::before{content:"";position:absolute;left:50%;top:10px;bottom:10px;width:3px;margin-left:-1.5px;background:repeating-linear-gradient(180deg,var(--teal) 0 8px,transparent 8px 16px);opacity:.45;}
.xb-r{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 70px minmax(0,1fr);align-items:center;}
.xb-n{grid-column:2;grid-row:1;justify-self:center;z-index:1;display:grid;place-items:center;width:58px;height:58px;border-radius:50%;background:var(--ember);color:#2B1304;font-family:var(--display);font-size:22px;box-shadow:0 0 0 7px var(--mint);}
.xb-l .vc{grid-column:1;grid-row:1;} .xb-rt .vc{grid-column:3;grid-row:1;}
.xb-tag{grid-row:1;align-self:center;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1;color:var(--teal);transform:rotate(-3deg);}
.xb-l .xb-tag{grid-column:3;justify-self:start;padding-left:18px;} .xb-rt .xb-tag{grid-column:1;justify-self:end;padding-right:18px;}
@media (max-width:860px){.xb::before{left:29px;} .xb-r{grid-template-columns:58px minmax(0,1fr);gap:0 14px;align-items:start;}
  .xb-n{grid-column:1;} .xb-l .vc,.xb-rt .vc{grid-column:2;grid-row:2;} .xb-tag,.xb-l .xb-tag,.xb-rt .xb-tag{grid-column:2;grid-row:1;justify-self:start;align-self:center;padding:0;font-size:26px;}
  .xb-r:not(:has(.xb-tag)) .vc{grid-row:1;}}

/* C · le tableau */
.xc{border-radius:30px;background:var(--paper);box-shadow:0 26px 44px -32px rgba(8,80,85,.45);overflow:hidden;}
.xc-h,.xc-r{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr) minmax(0,1fr);}
.xc-h span{padding:18px 26px;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);}
.xc-h span:last-child{background:var(--ember);color:#2B1304;}
.xc-r{border-top:1.5px dashed var(--line);}
.xc-s{display:flex;gap:14px;align-items:flex-start;padding:22px 26px;} .xc-s > div{display:flex;flex-direction:column;gap:6px;min-width:0;}
.xc-f{padding:22px 26px;} .xc-f p{margin:0;font-size:15px;line-height:1.55;color:var(--muted);}
.xc-a{padding:22px 26px;background:var(--peach);} .xc-a p{margin:0;display:grid;grid-template-columns:20px minmax(0,1fr);gap:6px;font-weight:800;font-size:15.5px;line-height:1.45;color:var(--pine);}
.xc-a p span{color:var(--ember-ink);}
.xc-r:not(.xc-last) .xc-a{border-top:1.5px dashed rgba(180,86,31,.18);margin-top:-1.5px;}
.xc-m{display:none;}
.xc-last{background:var(--pine);border-top-color:transparent;} .xc-last .vhd{color:#fff;} .xc-last .vk{color:#FFCFA3;} .xc-last .vi{background:var(--ember);color:#2B1304;}
.xc-last .xc-f p{color:#D5EBEB;} .xc-last .xc-a{background:rgba(255,255,255,.08);} .xc-last .xc-a p{color:#FFE1C8;} .xc-last .xc-a p span{color:var(--ember);}
@media (max-width:860px){.xc-h{display:none;} .xc-r{grid-template-columns:minmax(0,1fr);} .xc-s{padding:20px 18px 6px;} .xc-f{padding:8px 18px 12px;} .xc-a{margin:0 14px 16px;padding:12px 14px;border-radius:14px;}
  .xc-m{display:block;margin-bottom:4px;font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ember-ink);} .xc-last .xc-m{color:#FFCFA3;}
  .xc-r:not(.xc-last) .xc-a{border-top:0;margin-top:0;}}
'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = re.sub(r'<title>[^<]*</title>', '<title>Visuels des étapes de l’audit</title>', head, count=1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Visuel %s</b><span>%s</span></div>' % (k, t)
box = lambda id_, inner, cls='': '<section class="room %s" id="%s"><div class="wrap">%s%s</div></section>' % (cls, id_, HEAD, inner)
body = ('<main>' +
        lab('1', 'Écrit, dit, réel : vos trois sources se rejoignent dans le rapport, puis le plan d’action') + box('xa', variant_a(), 'mint') +
        lab('2', 'La frise : une ligne au milieu, les étapes à gauche et à droite') + box('xb', variant_b(), 'mint') +
        lab('3', 'Le tableau : pour chaque étape, ce que je fais et ce que ça vous apporte') + box('xc', variant_c(), 'mint') + '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »')
open(OUT, 'w', encoding='utf-8').write(head + body + '<script>document.querySelectorAll(".rv,[data-rv]").forEach(function(e){e.classList.add("in")});</script>')
print('ok', OUT)
