"""TEST: 5 visuals for the steps of « Comment se déroule l’audit », with the exact text validated by Élodie (read from
AUDIT_STEPS in make_entreprise_test.py, itself taken from her document « Audit Managérial Entreprise »). One comparison
page in the scratchpad; the real site is not touched.
    python3 make_audit_steps_visuals.py [output.html]"""
import ast, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/audit-etapes-5-visuels.html'

b = open(os.path.join(HERE, 'make_entreprise_test.py'), encoding='utf-8').read()
m = re.search(r'^AUDIT_STEPS = (\[.*?^\])', b, re.S | re.M)
STEPS = ast.literal_eval(m.group(1))   # (date, title, what happens, for you)
N = len(STEPS)
DAY = 2                                # index of « Le jour J »
HEAD = '<div class="ctr"><span class="hand">L’audit, étape par étape</span><h3 class="vh3">Comment se déroule l’audit</h3></div>'
W = lambda t, cls: '<p class="%s"><span>Pour vous</span>%s</p>' % (cls, t)

# 1 · La frise: a horizontal timeline with the dates on the line, one card per step, « Pour vous » at the foot of each card
V1 = ('<ol class="ea">' + ''.join(
    '<li class="%s"><span class="ea-d">%s</span><span class="ea-o"></span><div class="ea-c"><h4>%s</h4><p>%s</p>%s</div></li>'
    % ('day' if i == DAY else '', d, h, p, W(w, 'ea-w')) for i, (d, h, p, w) in enumerate(STEPS)) + '</ol>')

# 2 · Le calendrier: a calendar page per step, then « Ce qui se passe » and « Pour vous » side by side
V2 = ('<div class="eb"><div class="eb-hd" aria-hidden="true"><span></span><span>Ce qui se passe</span><span>Pour vous</span></div><ol class="eb-l">' + ''.join(
    '<li class="%s"><div class="eb-cal"><span>Étape %d</span><b>%s</b></div><div class="eb-x"><h4>%s</h4><p>%s</p></div>%s</li>'
    % ('day' if i == DAY else '', i + 1, d, h, p, W(w, 'eb-w')) for i, (d, h, p, w) in enumerate(STEPS)) + '</ol></div>')

# 3 · Le chemin: a central line with the dates, the cards alternate left and right, « Pour vous » as a note
V3 = ('<ol class="ec">' + ''.join(
    '<li class="%s %s"><span class="ec-d">%s</span><div class="ec-c"><h4>%s</h4><p>%s</p>%s</div></li>'
    % ('l' if i % 2 == 0 else 'r', 'day' if i == DAY else '', d, h, p, W(w, 'ec-w')) for i, (d, h, p, w) in enumerate(STEPS)) + '</ol>')

# 4 · Avant, pendant, après (her own three times): the two steps before, the day in a large dark card, the two steps after
card4 = lambda i: '<li class="ed-c%s"><span class="ed-d">%s</span><h4>%s</h4><p>%s</p>%s</li>' % (
    ' day' if i == DAY else '', STEPS[i][0], STEPS[i][1], STEPS[i][2], W(STEPS[i][3], 'ed-w'))
V4 = ('<div class="ed">' +
      '<div class="ed-g"><p class="ed-k">Avant</p><ol class="ed-r">' + card4(0) + card4(1) + '</ol></div>' +
      '<div class="ed-g"><p class="ed-k">Pendant</p><ol class="ed-r one">' + card4(2) + '</ol></div>' +
      '<div class="ed-g"><p class="ed-k">Après</p><ol class="ed-r">' + card4(3) + card4(4) + '</ol></div></div>')

# 5 · Les onglets: the 5 dates as tabs; the chosen step opens in one large panel (interactive)
V5 = ('<div class="ee"><div class="ee-t" role="tablist" aria-label="Les étapes de l’audit">' + ''.join(
    '<button type="button" role="tab" id="ee-t%d" aria-controls="ee-p%d" aria-selected="%s"%s><span>%d</span>%s</button>'
    % (i, i, 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', i + 1, d) for i, (d, h, p, w) in enumerate(STEPS)) +
    '</div>' + ''.join(
    '<div class="ee-p" role="tabpanel" id="ee-p%d" aria-labelledby="ee-t%d"%s><div><span class="ee-d">Étape %d · %s</span><h4>%s</h4><p>%s</p></div>%s</div>'
    % (i, i, '' if i == 0 else ' hidden', i + 1, d, h, p, W(w, 'ee-w')) for i, (d, h, p, w) in enumerate(STEPS)) +
    '<div class="ee-nav"><button type="button" data-step="-1">← Étape précédente</button><button type="button" data-step="1">Étape suivante →</button></div></div>')
JS = '''<script>
(function(){var tabs=[].slice.call(document.querySelectorAll('.ee-t [role=tab]')),cur=0;
function show(n){cur=(n+tabs.length)%tabs.length;tabs.forEach(function(t,i){var on=i===cur;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;
document.getElementById('ee-p'+i).hidden=!on;});}
tabs.forEach(function(t,i){t.addEventListener('click',function(){show(i);});
t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){show(cur+1);tabs[cur].focus();}if(e.key==='ArrowLeft'){show(cur-1);tabs[cur].focus();}});});
[].forEach.call(document.querySelectorAll('.ee-nav button'),function(b){b.addEventListener('click',function(){show(cur+(+b.dataset.step));});});})();
</script>'''

CSS = '''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.vh3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.15;color:var(--ink);text-wrap:balance;}
.vbox{padding:clamp(28px,4.4vw,56px);border-radius:34px;background:var(--mint);}
.vbox > ol,.vbox > div:not(.ctr){margin-top:40px;}
h4{text-wrap:balance;}
/* the « Pour vous » label, shared */
.ea-w span,.eb-w span,.ec-w span,.ed-w span,.ee-w span{display:block;margin-bottom:3px;font-family:var(--body);font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;}

/* 1 · la frise */
.ea{list-style:none;padding:0;position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;}
.ea::before{content:"";position:absolute;left:10%;right:10%;top:52px;border-top:3px solid rgba(8,80,85,.18);}
.ea li{display:flex;flex-direction:column;align-items:center;gap:10px;}
.ea-d{padding:5px 12px;border-radius:999px;background:var(--pine);color:#fff;font-weight:800;font-size:14px;white-space:nowrap;}
.ea-o{position:relative;z-index:1;width:20px;height:20px;border-radius:50%;background:var(--ember);box-shadow:0 0 0 5px var(--mint);}
.ea .day .ea-d{background:var(--ember);color:#2B1304;}
.ea .day .ea-o{width:26px;height:26px;margin:-3px 0;background:var(--pine);}
.ea-c{flex:1;width:100%;display:flex;flex-direction:column;gap:8px;padding:20px 18px 18px;border-radius:22px;background:#fff;box-shadow:0 18px 30px -24px rgba(8,80,85,.6);}
.ea .day .ea-c{outline:3px solid var(--ember);}
.ea-c h4{margin:0;font-family:var(--display);font-weight:400;font-size:20px;line-height:1.2;color:var(--ink);}
.ea-c p{margin:0;font-size:14.5px;line-height:1.5;color:var(--ink);}
.ea-c .ea-w{margin-top:auto;padding:12px 14px;border-radius:14px;background:var(--mint);font-weight:700;color:var(--pine);}
.ea-w span{color:var(--teal);}

/* 2 · le calendrier */
.eb-hd{display:grid;grid-template-columns:110px minmax(0,1.05fr) minmax(0,.95fr);gap:24px;padding:0 0 10px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);}
.eb-l{list-style:none;margin:0;padding:0;display:grid;gap:14px;}
.eb-l li{display:grid;grid-template-columns:110px minmax(0,1.05fr) minmax(0,.95fr);gap:24px;align-items:center;padding:16px;border-radius:24px;background:#fff;box-shadow:0 18px 30px -26px rgba(8,80,85,.6);}
.eb-cal{display:flex;flex-direction:column;align-items:center;overflow:hidden;border-radius:14px;border:2px solid var(--line);background:#fff;text-align:center;}
.eb-cal span{display:block;width:100%;padding:5px 0;background:var(--ember);color:#2B1304;font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;}
.eb-cal b{display:block;padding:12px 4px 14px;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.05;color:var(--pine);}
.eb-l .day .eb-cal{border-color:var(--pine);} .eb-l .day .eb-cal span{background:var(--pine);color:#fff;}
.eb-l .day .eb-cal b{font-size:22px;}
.eb-x h4{margin:0 0 6px;font-family:var(--display);font-weight:400;font-size:22px;line-height:1.15;color:var(--ink);}
.eb-x p{margin:0;font-size:15px;line-height:1.55;color:var(--ink);}
.eb-l .eb-w{margin:0;align-self:stretch;display:flex;flex-direction:column;justify-content:center;padding:16px 18px;border-radius:16px;background:var(--pine);font-weight:700;font-size:15px;line-height:1.5;color:#fff;}
.eb-w span{color:var(--ember);}

/* 3 · le chemin */
.ec{list-style:none;padding:0;position:relative;display:grid;gap:8px;}
.ec::before{content:"";position:absolute;left:50%;top:10px;bottom:10px;border-left:3px dashed rgba(180,86,31,.4);transform:translateX(-50%);}
.ec li{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 92px minmax(0,1fr);align-items:center;}
.ec-d{grid-column:2;grid-row:1;position:relative;z-index:1;justify-self:center;display:grid;place-items:center;width:76px;height:76px;border-radius:50%;background:#fff;border:3px solid var(--ember);font-family:var(--display);font-size:19px;line-height:1.05;text-align:center;color:var(--ember-ink);}
.ec .day .ec-d{background:var(--pine);border-color:var(--pine);color:#fff;font-size:15px;}
.ec-c{grid-row:1;padding:22px 24px;border-radius:24px;background:#fff;box-shadow:0 18px 30px -26px rgba(8,80,85,.6);}
.ec .l .ec-c{grid-column:1;} .ec .r .ec-c{grid-column:3;}
.ec-c h4{margin:0 0 6px;font-family:var(--display);font-weight:400;font-size:22px;line-height:1.15;color:var(--ink);}
.ec-c p{margin:0;font-size:15px;line-height:1.55;color:var(--ink);}
.ec-c .ec-w{margin-top:14px;padding:12px 16px;border-radius:4px 4px 16px 4px;background:var(--peach2);font-weight:700;color:var(--ink);transform:rotate(-.6deg);box-shadow:0 6px 12px -8px rgba(180,86,31,.5);}
.ec-w span{font-family:var(--hand) !important;font-size:22px !important;letter-spacing:0 !important;text-transform:none !important;color:var(--ember-ink);}

/* 4 · avant, pendant, après */
.ed{display:grid;gap:26px;}
.ed-g{display:grid;grid-template-columns:110px minmax(0,1fr);gap:20px;align-items:start;}
.ed-k{margin:14px 0 0;font-family:var(--hand);font-weight:700;font-size:32px;line-height:1;color:var(--ember-ink);}
.ed-r{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;}
.ed-r.one{grid-template-columns:minmax(0,1fr);}
.ed-c{display:flex;flex-direction:column;gap:8px;padding:22px 24px;border-radius:24px;background:#fff;box-shadow:0 18px 30px -26px rgba(8,80,85,.6);}
.ed-d{align-self:flex-start;padding:4px 11px;border-radius:999px;background:var(--mint);color:var(--pine);font-weight:800;font-size:13px;}
.ed-c h4{margin:0;font-family:var(--display);font-weight:400;font-size:22px;line-height:1.15;color:var(--ink);}
.ed-c p{margin:0;font-size:15px;line-height:1.55;color:var(--ink);}
.ed-c .ed-w{margin-top:auto;padding:12px 16px;border-radius:14px;background:var(--mint);font-weight:700;color:var(--pine);}
.ed-w span{color:var(--teal);}
.ed-c.day{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:10px 30px;align-items:center;padding:30px 32px;background:var(--pine);color:#fff;}
.ed-c.day .ed-d{grid-column:1;justify-self:start;background:var(--ember);color:#2B1304;}
.ed-c.day h4{grid-column:1;font-size:28px;color:#fff;} .ed-c.day p{grid-column:1;color:var(--on-pine);}
.ed-c.day .ed-w{grid-column:2;grid-row:1 / span 3;margin:0;padding:18px 20px;background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.2);color:#fff;font-size:15.5px;line-height:1.5;}
.ed-c.day .ed-w span{color:var(--ember);}

/* 5 · les onglets */
.ee-t{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;position:relative;}
.ee-t button{display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 6px;border:2px solid transparent;border-radius:18px;background:rgba(255,255,255,.55);font:inherit;font-weight:800;font-size:15px;color:var(--pine);cursor:pointer;}
.ee-t button span{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#fff;border:2px solid var(--ember);font-family:var(--display);font-weight:400;font-size:16px;color:var(--ember-ink);}
.ee-t button:hover{background:#fff;}
.ee-t button[aria-selected=true]{background:#fff;border-color:var(--ember);box-shadow:0 14px 24px -18px rgba(8,80,85,.7);}
.ee-t button[aria-selected=true] span{background:var(--ember);color:#2B1304;}
.ee-t button:focus-visible{outline:3px solid var(--teal);outline-offset:2px;}
.ee-p{margin-top:14px;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:20px 36px;align-items:center;padding:clamp(24px,3.6vw,40px);border-radius:28px;background:#fff;box-shadow:0 26px 44px -32px rgba(8,80,85,.7);}
.ee-p[hidden]{display:none;}
.ee-d{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.ee-p h4{margin:6px 0 10px;font-family:var(--display);font-weight:400;font-size:clamp(26px,2.6vw,32px);line-height:1.15;color:var(--ink);}
.ee-p p{margin:0;font-size:16px;line-height:1.6;color:var(--ink);}
.ee-p .ee-w{padding:20px 22px;border-radius:18px;background:var(--pine);font-weight:700;font-size:16px;line-height:1.5;color:#fff;}
.ee-w span{color:var(--ember);}
.ee-nav{margin-top:14px;display:flex;justify-content:space-between;gap:10px;}
.ee-nav button{padding:10px 16px;border:0;border-radius:999px;background:transparent;font:inherit;font-weight:800;font-size:14.5px;color:var(--pine);cursor:pointer;}
.ee-nav button:hover{background:rgba(255,255,255,.6);}

@media (max-width:1020px){
  .ea{grid-template-columns:minmax(0,1fr);gap:14px;}
  .ea::before{left:38px;right:auto;top:20px;bottom:20px;border-top:0;border-left:3px solid rgba(8,80,85,.18);}
  .ea li{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:start;gap:0 14px;}
  .ea-d{grid-column:1;grid-row:1;justify-self:center;position:relative;z-index:1;}
  .ea-o{display:none;}
  .ea-c{grid-column:2;grid-row:1;}
  .ec::before{left:38px;transform:none;}
  .ec li{grid-template-columns:76px minmax(0,1fr);gap:14px;align-items:start;}
  .ec-d{grid-column:1;width:68px;height:68px;font-size:17px;}
  .ec .l .ec-c,.ec .r .ec-c{grid-column:2;}
}
@media (max-width:860px){
  .eb-hd{display:none;}
  .eb-l li{grid-template-columns:86px minmax(0,1fr);gap:14px 16px;align-items:start;}
  .eb-l .eb-w{grid-column:1 / -1;}
  .eb-cal b{font-size:22px;} .eb-l .day .eb-cal b{font-size:18px;}
  .ed-g{grid-template-columns:minmax(0,1fr);gap:8px;} .ed-k{margin:0;}
  .ed-r{grid-template-columns:minmax(0,1fr);}
  .ed-c.day{grid-template-columns:minmax(0,1fr);padding:24px 22px;} .ed-c.day .ed-w{grid-column:1;grid-row:auto;}
  .ee-p{grid-template-columns:minmax(0,1fr);}
}
@media (max-width:560px){
  .vbox{padding:32px 16px 18px;border-radius:28px;}
  .ea li{grid-template-columns:62px minmax(0,1fr);gap:0 10px;} .ea::before{left:30px;} .ea-d{max-width:62px;padding:4px 8px;font-size:12.5px;white-space:normal;text-align:center;line-height:1.15;}
  .ea-c{padding:18px 16px 16px;}
  .eb-l li{padding:14px;}
  .ec li{grid-template-columns:58px minmax(0,1fr);gap:10px;} .ec::before{left:28px;}
  .ec-d{width:56px;height:56px;font-size:14px;border-width:2.5px;} .ec .day .ec-d{font-size:12px;}
  .ec-c{padding:18px 16px;}
  .ed-c{padding:20px 18px;}
  .ee-t{gap:4px;} .ee-t button{padding:8px 2px;font-size:12.5px;border-radius:14px;} .ee-t button span{width:28px;height:28px;font-size:14px;}
  .ee-nav button{padding:10px 8px;font-size:13.5px;}
}
'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>Étapes de l’audit · 5 visuels</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Visuel %s</b><span>%s</span></div>' % (k, t)
box = lambda id_, inner: '<section class="room" id="%s"><div class="wrap"><div class="vbox">%s%s</div></div></section>' % (id_, HEAD, inner)
body = ('<main>' +
        lab(1, 'La frise : les dates sur une ligne, une carte par étape') + box('v1', V1) +
        lab(2, 'Le calendrier : « Ce qui se passe » et « Pour vous » côte à côte') + box('v2', V2) +
        lab(3, 'Le chemin : les étapes de part et d’autre d’une ligne') + box('v3', V3) +
        lab(4, 'Avant, pendant, après : la journée mise en avant') + box('v4', V4) +
        lab(5, 'Les onglets : on clique sur une date pour ouvrir l’étape') + box('v5', V5) + '</main>' + JS)
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT, N, 'steps')
