"""TEST: 4 « camembert » visuals for « Comment se déroule l’audit », after Élodie found the first camembert « pas fou ».
The six steps are hers, word for word (AUDIT_STEPS6 and STEP_ICONS, read from make_entreprise_test.py). One comparison
page in the scratchpad; the real site is not touched.
    python3 make_audit_camembert_variants.py [output.html]"""
import ast, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/audit-camembert-variantes.html'

b = open(os.path.join(HERE, 'make_entreprise_test.py'), encoding='utf-8').read()
STEPS = ast.literal_eval(re.search(r'^AUDIT_STEPS6 = (\[.*?^\])', b, re.S | re.M).group(1))   # (label, headline, text)
ICONS = ast.literal_eval(re.search(r'^STEP_ICONS = (\[.*?^\])', b, re.S | re.M).group(1))
N = len(STEPS)
# from the peach of the brand to its pine: dark text on the three warm parts, white on the three cool ones
COL = ['#FFC79F', '#FF914D', '#E87A3B', '#3BA6A9', '#0F868A', '#085055']
INK = ['#2B1304', '#2B1304', '#2B1304', '#FFFFFF', '#FFFFFF', '#FFFFFF']
HEAD = '<div class="ctr"><span class="hand">L’audit, étape par étape</span><h3 class="vh3">Comment se déroule l’audit</h3></div>'
NAV = '<div class="vnav"><button type="button" data-step="-1">← Étape précédente</button><button type="button" data-step="1">Étape suivante →</button></div>'

def pt(cx, cy, rad, deg):
    return cx + rad * math.cos(math.radians(deg)), cy + rad * math.sin(math.radians(deg))

def ring(cx, cy, R, r, a0, a1):
    large = 1 if a1 - a0 > 180 else 0
    (x0, y0), (x1, y1) = pt(cx, cy, R, a0), pt(cx, cy, R, a1)
    (x2, y2), (x3, y3) = pt(cx, cy, r, a1), pt(cx, cy, r, a0)
    return 'M%.1f %.1fA%d %d 0 %d 1 %.1f %.1fL%.1f %.1fA%d %d 0 %d 0 %.1f %.1fZ' % (x0, y0, R, R, large, x1, y1, x2, y2, r, r, large, x3, y3)

def icon(x, y, i, scale=1):
    return '<g class="vi" transform="translate(%.1f %.1f) scale(%s)" aria-hidden="true">%s</g>' % (x - 12 * scale, y - 12 * scale, scale, ICONS[i])

def tab_attrs(v, i):
    k, h, t = STEPS[i]
    return ('role="tab" id="%s-t%d" aria-controls="%s-p%d" aria-selected="%s" tabindex="%d" aria-label="Étape %d : %s" data-n="%d" data-k="%s" data-h="%s"'
            % (v, i, v, i, 'true' if i == 0 else 'false', 0 if i == 0 else -1, i + 1, k, i + 1, k, h))

def panels(v, body):
    return ''.join('<div role="tabpanel" id="%s-p%d" aria-labelledby="%s-t%d"%s>%s</div>' % (v, i, v, i, '' if i == 0 else ' hidden', body(i)) for i in range(N))

# A · L’infographie: the camembert in the middle, the six steps around it, everything readable without a click
def variant_a():
    cx = cy = 160; R, r, gap = 150, 50, 1.2
    parts = []
    for i in range(N):
        a0, a1 = -90 + i * 60 + gap / 2, -90 + (i + 1) * 60 - gap / 2
        mx, my = pt(cx, cy, (R + r) / 2 + 6, -90 + i * 60 + 30)
        parts.append('<path d="%s" fill="%s"/><g style="color:%s">%s<text class="ca-pn" x="%.1f" y="%.1f">%d</text></g>'
                     % (ring(cx, cy, R, r, a0, a1), COL[i], INK[i], icon(mx, my - 12, i, 1.15), mx, my + 26, i + 1))
    pie = ('<div class="ca-pie"><svg viewBox="0 0 320 320" aria-hidden="true">' + ''.join(parts) +
           '<circle cx="160" cy="160" r="44" fill="#fff"/><text class="ca-c1" x="160" y="160">6</text><text class="ca-c2" x="160" y="180">ÉTAPES</text></svg></div>')
    cards = ''.join('<li class="ca-i" style="--c:%s;--ci:%s"><span class="ca-b">%d</span><div><span class="ca-k">%s</span><h4>%s</h4><p>%s</p></div></li>'
                    % (COL[i], INK[i], i + 1, k, h, t) for i, (k, h, t) in enumerate(STEPS))
    return '<div class="ca">' + pie + '<ol class="ca-l">' + cards + '</ol></div>'

# B · Le cadran: a bold ring, the chosen part comes forward while the others fade, its headline written in the middle
def variant_b():
    cx = cy = 200; R, r, gap = 196, 122, 1.2
    parts = []
    for i in range(N):
        a0, a1 = -90 + i * 60 + gap / 2, -90 + (i + 1) * 60 - gap / 2
        mid = -90 + i * 60 + 30
        mx, my = pt(cx, cy, (R + r) / 2, mid)
        tx, ty = 12 * math.cos(math.radians(mid)), 12 * math.sin(math.radians(mid))
        parts.append('<g class="cb-s" %s style="--tx:%.1fpx;--ty:%.1fpx;color:%s"><path d="%s" fill="%s"/>%s<text class="cb-l" x="%.1f" y="%.1f" aria-hidden="true">%s</text></g>'
                     % (tab_attrs('vb', i), tx, ty, INK[i], ring(cx, cy, R, r, a0, a1), COL[i], icon(mx, my - 10, i), mx, my + 18, STEPS[i][0]))
    wheel = ('<div class="cb-w"><svg viewBox="-16 -16 432 432" role="tablist" aria-label="Les étapes de l’audit">' + ''.join(parts) + '</svg>'
             '<div class="cb-c"><span class="cb-n">Étape <b data-sync="n">1</b> sur 6 · <span data-sync="k">%s</span></span>'
             '<p class="cb-h" data-sync="h">%s</p></div></div>') % (STEPS[0][0], STEPS[0][1])
    return '<div class="cb" data-wheel>' + wheel + '<div class="cb-t">' + panels('vb', lambda i: '<p>%s</p>' % STEPS[i][2]) + NAV + '</div></div>'

# C · L’éventail: a half camembert read left to right like a gauge; the parts already passed stay coloured
def variant_c():
    cx, cy = 380, 292; R, r, gap = 252, 98, 1.2
    parts = []
    for i in range(N):
        a0, a1 = 180 + i * 30 + gap / 2, 180 + (i + 1) * 30 - gap / 2
        mid = 180 + i * 30 + 15
        nx, ny = pt(cx, cy, (R + r) / 2 + 26, mid)
        ix, iy = pt(cx, cy, (R + r) / 2 - 34, mid)
        lx, ly = pt(cx, cy, R + 20, mid)
        c = math.cos(math.radians(mid))
        anchor = 'end' if c < -.3 else ('start' if c > .3 else 'middle')
        parts.append('<g class="cc-s" %s><path d="%s"/><text class="cc-n" x="%.1f" y="%.1f" aria-hidden="true">%d</text>%s'
                     '<text class="cc-l" x="%.1f" y="%.1f" text-anchor="%s" aria-hidden="true">%s</text></g>'
                     % (tab_attrs('vc', i), ring(cx, cy, R, r, a0, a1), nx, ny + 10, i + 1, icon(ix, iy, i, 1.1), lx, ly + 5, anchor, STEPS[i][0]))
    base = ('<g aria-hidden="true"><path d="M%d %dA%d %d 0 0 1 %d %dZ" class="cc-c"/>'
            '<text class="cc-ck" x="%d" y="%d">ÉTAPE</text><text class="cc-cn" x="%d" y="%d" data-sync="n">1</text></g>'
            % (cx - r + 8, cy, r - 8, r - 8, cx + r - 8, cy, cx, cy - 52, cx, cy - 12))
    fan = '<svg class="cc-w" viewBox="0 0 760 304" role="tablist" aria-label="Les étapes de l’audit">' + ''.join(parts) + base + '</svg>'
    card = lambda i: ('<div class="cc-card"><span class="vchip" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span><div><span class="vpd">Étape %d sur 6 · %s</span>'
                      '<h4>%s</h4><p>%s</p></div></div>' % (ICONS[i], i + 1, STEPS[i][0], STEPS[i][1], STEPS[i][2]))
    return '<div class="cc" data-wheel>' + fan + panels('vc', card) + NAV + '</div>'

# D · Le cycle: six bubbles on a circle with arrows between them, the chosen step opens beside the wheel
def variant_d():
    cx = cy = 230; RC, rb = 168, 54
    arrows = ''.join('<path class="cd-a" d="M-6 -8L4 0L-6 8" transform="translate(%.1f %.1f) rotate(%.1f)"/>' % (*pt(cx, cy, RC, -60 + i * 60), -60 + i * 60 + 90) for i in range(N))
    bubbles = []
    for i in range(N):
        x, y = pt(cx, cy, RC, -90 + i * 60)
        bubbles.append('<g class="cd-s" %s><g class="cd-in"><circle cx="%.1f" cy="%.1f" r="%d"/>%s<text class="cd-l" x="%.1f" y="%.1f" aria-hidden="true">%s</text>'
                       '<circle class="cd-bd" cx="%.1f" cy="%.1f" r="14"/><text class="cd-bn" x="%.1f" y="%.1f" aria-hidden="true">%d</text></g></g>'
                       % (tab_attrs('vd', i), x, y, rb, icon(x, y - 11, i, 1.1), x, y + 22, STEPS[i][0], x + 38, y - 38, x + 38, y - 33, i + 1))
    centre = ('<g aria-hidden="true"><circle class="cd-c" cx="230" cy="230" r="84"/><text class="cd-ck" x="230" y="208">ÉTAPE</text>'
              '<text class="cd-cn" x="230" y="250" data-sync="n">1</text><text class="cd-cl" x="230" y="274" data-sync="k">%s</text></g>' % STEPS[0][0])
    wheel = ('<svg class="cd-w" viewBox="0 0 460 460" role="tablist" aria-label="Les étapes de l’audit"><circle class="cd-o" cx="230" cy="230" r="%d"/>' % RC
             + arrows + ''.join(bubbles) + centre + '</svg>')
    card = lambda i: ('<div class="cd-card"><span class="vchip" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span><span class="vpd">Étape %d sur 6 · %s</span>'
                      '<h4>%s</h4><p>%s</p></div>' % (ICONS[i], i + 1, STEPS[i][0], STEPS[i][1], STEPS[i][2]))
    return '<div class="cd" data-wheel>' + wheel + '<div class="cd-r">' + panels('vd', card) + NAV + '</div></div>'

CSS = r'''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.vbox{padding:clamp(28px,4.4vw,56px);border-radius:34px;background:var(--mint);}
.vh3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.15;color:var(--ink);text-wrap:balance;}
.vbox .ctr{text-align:center;margin-bottom:32px;}
.vi{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
svg [role=tab]{cursor:pointer;outline:none;}
svg text{pointer-events:none;}
.vnav{margin-top:14px;display:flex;justify-content:space-between;gap:10px;}
.vnav button{padding:10px 16px;border:0;border-radius:999px;background:transparent;font:inherit;font-weight:800;font-size:14.5px;color:var(--pine);cursor:pointer;}
.vnav button:hover{background:rgba(255,255,255,.6);} .vnav button:focus-visible{outline:3px solid var(--teal);outline-offset:2px;}
.vchip{display:grid;place-items:center;width:52px;height:52px;border-radius:16px;background:var(--ember);flex:none;}
.vchip svg{width:26px;height:26px;fill:none;stroke:#2B1304;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.vpd{display:block;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
[role=tabpanel]{animation:vIn .35s ease;}
@keyframes vIn{from{opacity:0;transform:translateY(8px);}to{opacity:1;transform:none;}}
@media (prefers-reduced-motion:reduce){[role=tabpanel]{animation:none;} .cb-s,.cc-s path,.cd-in{transition:none!important;}}

/* A · l’infographie */
.ca{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,330px) minmax(0,1fr);gap:16px 28px;align-items:center;}
.ca-pie{grid-column:2;grid-row:1/4;}
.ca-pie svg{display:block;width:100%;height:auto;filter:drop-shadow(0 18px 26px rgba(8,80,85,.18));}
.ca-pn{text-anchor:middle;font-family:var(--display);font-size:22px;fill:currentColor;}
.ca-c1{text-anchor:middle;font-family:var(--display);font-size:34px;fill:var(--pine);}
.ca-c2{text-anchor:middle;font-family:var(--body);font-weight:800;font-size:10px;letter-spacing:.14em;fill:var(--ember-ink);}
.ca-l{display:contents;list-style:none;}
.ca-i{display:grid;grid-template-columns:38px minmax(0,1fr);gap:12px;align-items:start;padding:18px 18px 18px 16px;border-radius:20px;background:#fff;border-top:5px solid var(--c);box-shadow:0 18px 30px -26px rgba(8,80,85,.6);}
.ca-i:nth-child(1){grid-column:3;grid-row:1;} .ca-i:nth-child(2){grid-column:3;grid-row:2;} .ca-i:nth-child(3){grid-column:3;grid-row:3;}
.ca-i:nth-child(4){grid-column:1;grid-row:3;} .ca-i:nth-child(5){grid-column:1;grid-row:2;} .ca-i:nth-child(6){grid-column:1;grid-row:1;}
.ca-b{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--c);color:var(--ci);font-family:var(--display);font-size:18px;}
.ca-k{font-size:11.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.ca-i h4{margin:3px 0 6px;font-family:var(--display);font-weight:400;font-size:19px;line-height:1.2;color:var(--ink);text-wrap:balance;}
.ca-i p{margin:0;font-size:14px;line-height:1.55;color:var(--muted);}
@media (max-width:980px){.ca{grid-template-columns:minmax(0,1fr);} .ca-pie{grid-column:auto;grid-row:auto;width:min(300px,100%);margin:0 auto 8px;} .ca-i{grid-column:auto!important;grid-row:auto!important;}}

/* B · le cadran */
.cb-w{position:relative;max-width:540px;margin:0 auto;}
.cb-w svg{display:block;width:100%;height:auto;overflow:visible;}
.cb-s{opacity:.8;transition:opacity .3s,transform .35s cubic-bezier(.2,.8,.3,1.2);}
.cb-s > path{stroke:#fff;stroke-width:0;transition:stroke-width .2s;}
.cb-s:hover{opacity:1;}
.cb-s[aria-selected=true]{opacity:1;transform:translate(var(--tx),var(--ty)) scale(1.04);transform-box:view-box;transform-origin:200px 200px;filter:drop-shadow(0 14px 18px rgba(8,80,85,.32));}
.cb-s[aria-selected=true] > path{stroke-width:4;}
.cb-s:focus-visible > path{stroke:var(--ink);stroke-width:3;}
.cb-l{text-anchor:middle;font-family:var(--body);font-weight:800;font-size:14.5px;fill:currentColor;}
.cb-c{position:absolute;left:50%;top:50%;width:52%;transform:translate(-50%,-50%);text-align:center;}
.cb-n{display:block;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ember-ink);}
.cb-n b{font-weight:800;}
.cb-h{margin:8px 0 0;font-family:var(--display);font-size:clamp(17px,2.3vw,25px);line-height:1.2;color:var(--pine);text-wrap:balance;}
.cb-t{max-width:680px;margin:22px auto 0;text-align:center;}
.cb-t p{margin:0;font-size:17px;line-height:1.65;color:var(--ink);}
@media (max-width:560px){.cb-c{width:58%;} .cb-n{font-size:10px;} .cb-h{font-size:15px;} .cb-l{font-size:16px;} .cb-t{text-align:left;}}

/* C · l’éventail */
.cc-w{display:block;width:100%;max-width:860px;height:auto;margin:0 auto;overflow:visible;}
.cc-s > path{fill:#fff;stroke:#fff;stroke-width:2;transition:fill .3s;}
.cc-s:hover > path{fill:var(--peach);}
.cc-s.done > path{fill:#FFCFA3;}
.cc-s[aria-selected=true] > path{fill:var(--ember);}
.cc-s:focus-visible > path{stroke:var(--teal);stroke-width:4;}
.cc-n{text-anchor:middle;font-family:var(--display);font-size:30px;fill:var(--ember-ink);}
.cc-s[aria-selected=true] .cc-n{fill:#2B1304;}
.cc-s .vi{color:var(--pine);} .cc-s[aria-selected=true] .vi{color:#2B1304;}
.cc-l{font-family:var(--body);font-weight:800;font-size:15px;fill:var(--muted);}
.cc-s[aria-selected=true] .cc-l{fill:var(--ember-ink);}
.cc-c{fill:var(--pine);}
.cc-ck{text-anchor:middle;font-family:var(--body);font-weight:800;font-size:11px;letter-spacing:.14em;fill:var(--ember);}
.cc-cn{text-anchor:middle;font-family:var(--display);font-size:44px;fill:#fff;}
.cc [role=tabpanel],.cc .vnav{max-width:760px;margin-inline:auto;}
.cc [role=tabpanel]{margin-top:8px;}
.cc-card{display:grid;grid-template-columns:52px minmax(0,1fr);gap:18px;padding:clamp(22px,3.4vw,36px);border-radius:26px;background:#fff;box-shadow:0 26px 44px -32px rgba(8,80,85,.55);}
.cc-card h4,.cd-card h4{margin:4px 0 10px;font-family:var(--display);font-weight:400;font-size:clamp(24px,2.5vw,30px);line-height:1.15;color:var(--ink);text-wrap:balance;}
.cc-card p,.cd-card p{margin:0;font-size:17px;line-height:1.65;color:var(--ink);}
@media (max-width:640px){.cc-l{display:none;} .cc-n{font-size:40px;} .cc-card{grid-template-columns:minmax(0,1fr);gap:12px;}}

/* D · le cycle */
.cd{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:28px 44px;align-items:center;}
.cd-w{display:block;width:100%;height:auto;overflow:visible;}
.cd-o{fill:none;stroke:var(--teal);stroke-width:2.5;stroke-dasharray:3 9;stroke-linecap:round;opacity:.6;}
.cd-a{fill:none;stroke:var(--teal);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;}
.cd-in{transform-box:fill-box;transform-origin:center;transition:transform .3s cubic-bezier(.2,.8,.3,1.4);}
.cd-in > circle:first-child{fill:#fff;stroke:var(--teal);stroke-width:3;filter:drop-shadow(0 10px 14px rgba(8,80,85,.16));transition:fill .25s,stroke .25s;}
.cd-s:hover .cd-in > circle:first-child{fill:var(--peach);}
.cd-s[aria-selected=true] .cd-in{transform:scale(1.14);}
.cd-s[aria-selected=true] .cd-in > circle:first-child{fill:var(--ember);stroke:#fff;}
.cd-s:focus-visible .cd-in > circle:first-child{stroke:var(--ink);}
.cd-s .vi{color:var(--pine);} .cd-s[aria-selected=true] .vi{color:#2B1304;}
.cd-l{text-anchor:middle;font-family:var(--body);font-weight:800;font-size:11.5px;fill:var(--pine);}
.cd-s[aria-selected=true] .cd-l{fill:#2B1304;}
.cd-bd{fill:var(--pine);stroke:#fff;stroke-width:2.5;}
.cd-bn{text-anchor:middle;font-family:var(--display);font-size:15px;fill:#fff;}
.cd-c{fill:var(--pine);}
.cd-ck{text-anchor:middle;font-family:var(--body);font-weight:800;font-size:11px;letter-spacing:.14em;fill:var(--ember);}
.cd-cn{text-anchor:middle;font-family:var(--display);font-size:50px;fill:#fff;}
.cd-cl{text-anchor:middle;font-family:var(--body);font-weight:800;font-size:13px;fill:#fff;}
.cd-card{padding:clamp(22px,3.4vw,36px);border-radius:26px;background:#fff;box-shadow:0 26px 44px -32px rgba(8,80,85,.55);}
.cd-card .vchip{margin-bottom:14px;}
@media (max-width:860px){.cd{grid-template-columns:minmax(0,1fr);} .cd-w{max-width:400px;margin:0 auto;}}
@media (max-width:560px){.vbox{padding:30px 16px 18px;border-radius:28px;} .cd-l{display:none;} .cd-in .vi{transform-origin:center;} .vnav button{padding:10px 8px;font-size:13.5px;}}
'''

JS = '''<script>
document.querySelectorAll('[data-wheel]').forEach(function(root){
var tabs=[].slice.call(root.querySelectorAll('[role=tab]')),pans=[].slice.call(root.querySelectorAll('[role=tabpanel]')),cur=0;
function show(n){cur=(n+tabs.length)%tabs.length;
tabs.forEach(function(t,i){var on=i===cur;t.setAttribute('aria-selected',on);t.setAttribute('tabindex',on?0:-1);t.classList.toggle('done',i<cur);});
pans.forEach(function(p,i){p.hidden=i!==cur;});
[].forEach.call(root.querySelectorAll('[data-sync]'),function(e){e.textContent=tabs[cur].getAttribute('data-'+e.getAttribute('data-sync'));});}
tabs.forEach(function(t,i){t.addEventListener('click',function(){show(i);});
t.addEventListener('keydown',function(e){var k=e.key;if(k==='ArrowRight'||k==='ArrowDown'){e.preventDefault();show(cur+1);tabs[cur].focus();}
else if(k==='ArrowLeft'||k==='ArrowUp'){e.preventDefault();show(cur-1);tabs[cur].focus();}else if(k==='Enter'||k===' '){e.preventDefault();show(i);}});});
[].forEach.call(root.querySelectorAll('[data-step]'),function(b){b.addEventListener('click',function(){show(cur+(+b.getAttribute('data-step')));});});});
</script>'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>Camembert de l’audit · 4 versions</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Version %s</b><span>%s</span></div>' % (k, t)
box = lambda id_, inner: '<section class="room" id="%s"><div class="wrap"><div class="vbox">%s%s</div></div></section>' % (id_, HEAD, inner)
body = ('<main>' +
        lab('A', 'L’infographie : le camembert au centre, les six étapes autour, tout se lit sans cliquer') + box('va', variant_a()) +
        lab('B', 'Le cadran : la part choisie avance, les autres s’effacent, son titre s’écrit au centre') + box('vb', variant_b()) +
        lab('C', 'L’éventail : un demi-camembert qui se remplit de gauche à droite, comme une jauge') + box('vc', variant_c()) +
        lab('D', 'Le cycle : six bulles reliées par des flèches, l’étape s’ouvre à côté') + box('vd', variant_d()) + '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »') + JS
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT, N, 'steps')
