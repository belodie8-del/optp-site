"""TEST: 4 modern ways to show the six steps of the audit, after Élodie found the camemberts « trop vieillot » and asked to
« change complètement ». The steps are hers, word for word (AUDIT_STEPS6 and STEP_ICONS, read from
make_entreprise_test.py). One comparison page in the scratchpad; the real site is not touched.
    python3 make_audit_steps_modern.py [output.html]"""
import ast, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/audit-etapes-modernes.html'

b = open(os.path.join(HERE, 'make_entreprise_test.py'), encoding='utf-8').read()
STEPS = ast.literal_eval(re.search(r'^AUDIT_STEPS6 = (\[.*?^\])', b, re.S | re.M).group(1))   # (label, headline, text)
ICONS = ast.literal_eval(re.search(r'^STEP_ICONS = (\[.*?^\])', b, re.S | re.M).group(1))
N = len(STEPS)
HEAD = '<div class="mh"><span class="hand">L’audit, étape par étape</span><h3 class="mh3">Comment se déroule l’audit</h3></div>'
ico = lambda i, cls='mi': '<span class="%s" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span>' % (cls, ICONS[i])
num = lambda i: '%02d' % (i + 1)

# A · Bento: six tiles of different sizes and colours, everything readable at once
BENTO = ['pine', 'white', 'peach', 'white', 'mint', 'ember']
def variant_a():
    return '<ol class="ma">' + ''.join(
        '<li class="ma-t ma-%s"><div class="ma-top"><span class="ma-n">%s</span>%s</div><span class="ma-k">%s</span><h4>%s</h4><p>%s</p></li>'
        % (BENTO[i], num(i), ico(i), k, h, t) for i, (k, h, t) in enumerate(STEPS)) + '</ol>'

# B · Les volets: six strips side by side, the chosen one opens wide (a vertical accordion on a phone)
def variant_b():
    items = []
    for i, (k, h, t) in enumerate(STEPS):
        items.append('<div class="mb-i%s" style="--d:%d">'
                     '<button type="button" class="mb-h" id="mb-h%d" aria-expanded="%s" aria-controls="mb-c%d"><span class="mb-n">%s</span>%s<span class="mb-k">%s</span></button>'
                     '<div class="mb-c" id="mb-c%d" role="region" aria-labelledby="mb-h%d"><div class="mb-ct"><span class="mb-big">%s</span>%s</div>'
                     '<span class="mb-kk">Étape %d sur 6 · %s</span><h4>%s</h4><p>%s</p></div></div>'
                     % (' on' if i == 0 else '', i, i, 'true' if i == 0 else 'false', i, num(i), ico(i), k,
                        i, i, num(i), ico(i, 'mi mb-ci'), i + 1, k, h, t))
    return '<div class="mb" data-acc>' + ''.join(items) + '</div>'

# C · Le défilement guidé: on a dark band, the big number and the progress stay in place while the steps scroll past
def variant_c():
    bar = ''.join('<i%s></i>' % (' class="on"' if i == 0 else '') for i in range(N))
    side = ('<div class="mc-s" aria-hidden="true"><span class="mc-big" data-mc="n">01</span><span class="mc-k" data-mc="k">%s</span>'
            '<div class="mc-bar">%s</div><span class="mc-of">Étape <b data-mc="i">1</b> sur 6</span></div>' % (STEPS[0][0], bar))
    cards = ''.join('<li class="mc-c%s" data-n="%s" data-k="%s"><div class="mc-ct">%s<span class="mc-cn">%s · %s</span></div><h4>%s</h4><p>%s</p></li>'
                    % (' on' if i == 0 else '', num(i), k, ico(i), num(i), k, h, t) for i, (k, h, t) in enumerate(STEPS))
    return '<div class="mc" data-scroll>' + side + '<ol class="mc-l">' + cards + '</ol></div>'

# D · Les grands numéros (prefix mz: the site CSS already uses .md): an editorial list with outsized numbers; a line fills as you read down
def variant_d():
    rows = ''.join('<li class="mz-r"><span class="mz-n" aria-hidden="true">%s</span><span class="mz-dot" aria-hidden="true"></span>'
                   '<div class="mz-c"><span class="mz-k">%s%s</span><h4>%s</h4><p>%s</p></div></li>'
                   % (num(i), ico(i, 'mi mz-i'), k, h, t) for i, (k, h, t) in enumerate(STEPS))
    return '<div class="mz" data-line><span class="mz-line" aria-hidden="true"><i></i></span><ol class="mz-l">' + rows + '</ol></div>'

CSS = r'''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.mh{text-align:center;margin-bottom:36px;}
.mh3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(30px,3.4vw,44px);line-height:1.1;color:var(--ink);text-wrap:balance;}
.mi{display:grid;place-items:center;width:46px;height:46px;border-radius:14px;background:rgba(255,255,255,.9);flex:none;}
.mi svg{width:24px;height:24px;fill:none;stroke:var(--pine);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;}}

/* A · bento */
.ma{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;}
.ma-t{display:flex;flex-direction:column;padding:clamp(22px,2.6vw,32px);border-radius:28px;min-height:250px;transition:transform .25s;}
.ma-t:hover{transform:translateY(-4px);}
.ma-t:nth-child(1),.ma-t:nth-child(4),.ma-t:nth-child(5){grid-column:span 2;display:grid;grid-template-columns:minmax(0,.55fr) minmax(0,1.45fr);grid-template-areas:"top k" "top h" "top p";column-gap:clamp(20px,3vw,40px);align-content:center;}
.ma-t:nth-child(1) .ma-top,.ma-t:nth-child(4) .ma-top,.ma-t:nth-child(5) .ma-top{grid-area:top;flex-direction:column;justify-content:space-between;margin:0;padding:0;}
.ma-t:nth-child(1) .ma-k,.ma-t:nth-child(4) .ma-k,.ma-t:nth-child(5) .ma-k{grid-area:k;} .ma-t:nth-child(1) h4,.ma-t:nth-child(4) h4,.ma-t:nth-child(5) h4{grid-area:h;}
.ma-t:nth-child(1) p,.ma-t:nth-child(4) p,.ma-t:nth-child(5) p{grid-area:p;}
.ma-t:nth-child(1) .ma-n,.ma-t:nth-child(4) .ma-n,.ma-t:nth-child(5) .ma-n{font-size:clamp(72px,8vw,112px);}
.ma-top{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:auto;padding-bottom:26px;}
.ma-n{font-family:var(--display);font-size:clamp(52px,5.4vw,72px);line-height:.85;letter-spacing:-.02em;}
.ma-k{font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;}
.ma-t h4{margin:6px 0 8px;font-family:var(--display);font-weight:400;font-size:clamp(22px,2.2vw,27px);line-height:1.15;text-wrap:balance;}
.ma-t p{margin:0;font-size:15.5px;line-height:1.6;max-width:62ch;}
.ma-pine{background:var(--pine);color:#fff;} .ma-pine .ma-n{color:var(--ember);} .ma-pine .ma-k{color:#FFCFA3;} .ma-pine p{color:var(--on-pine);}
.ma-white{background:#fff;color:var(--ink);box-shadow:0 0 0 2px var(--line) inset;} .ma-white .ma-n{color:var(--teal);} .ma-white .ma-k{color:var(--ember-ink);} .ma-white p{color:var(--muted);} .ma-white .mi{background:var(--mint);}
.ma-peach{background:var(--peach2);color:var(--ink);} .ma-peach .ma-n{color:var(--ember-ink);} .ma-peach .ma-k{color:var(--ember-ink);}
.ma-mint{background:var(--mint);color:var(--ink);} .ma-mint .ma-n{color:var(--teal);} .ma-mint .ma-k{color:var(--pine);}
.ma-ember{background:var(--ember);color:#2B1304;} .ma-ember .ma-n{color:#fff;} .ma-ember .ma-k{color:#2B1304;}
@media (max-width:860px){.ma{grid-template-columns:minmax(0,1fr);} .ma-t{grid-column:auto!important;min-height:0;display:flex!important;}
  .ma-t .ma-top{flex-direction:row!important;padding-bottom:18px!important;} .ma-t .ma-n{font-size:56px!important;}}

/* B · les volets */
.mb{display:flex;gap:10px;height:470px;}
.mb > div{position:relative;flex:1 1 0;min-width:0;border-radius:26px;overflow:hidden;background:var(--c);transition:flex-grow .55s cubic-bezier(.2,.8,.2,1);}
.mb > div:nth-child(1){--c:#FFE7D8;} .mb > div:nth-child(2){--c:#FFD2B3;} .mb > div:nth-child(3){--c:#FFB98C;}
.mb > div:nth-child(4){--c:#BFE6E7;} .mb > div:nth-child(5){--c:#8FD0D3;} .mb > div:nth-child(6){--c:#5FB8BB;}
.mb > div.on{flex-grow:7;background:var(--pine);}
.mb-h{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:space-between;gap:12px;padding:22px 0;border:0;background:transparent;font:inherit;color:var(--pine);cursor:pointer;}
.mb-h:hover{background:rgba(255,255,255,.25);}
.mb-h:focus-visible{outline:3px solid var(--teal);outline-offset:-6px;}
.mb-n{font-family:var(--display);font-size:22px;}
.mb-k{writing-mode:vertical-rl;text-orientation:sideways;transform:rotate(180deg);font-weight:800;font-size:17px;letter-spacing:.02em;white-space:nowrap;}
.mb-h .mi{order:3;width:40px;height:40px;}
.mb > div.on .mb-h{visibility:hidden;}
.mb-c{position:absolute;inset:0;padding:clamp(26px,3.2vw,40px);display:flex;flex-direction:column;justify-content:flex-end;color:#fff;opacity:0;visibility:hidden;transition:opacity .3s;}
.mb > div.on .mb-c{opacity:1;visibility:visible;transition:opacity .35s .25s;}
.mb-ct{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:auto;}
.mb-big{font-family:var(--display);font-size:clamp(80px,9vw,128px);line-height:.8;color:var(--ember);letter-spacing:-.03em;}
.mb-ci{background:var(--ember);} .mb-ci svg{stroke:#2B1304;}
.mb-kk{font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#FFCFA3;}
.mb-c h4{margin:8px 0 10px;max-width:24ch;font-family:var(--display);font-weight:400;font-size:clamp(26px,2.8vw,36px);line-height:1.12;color:#fff;text-wrap:balance;}
.mb-c p{margin:0;max-width:58ch;font-size:16.5px;line-height:1.6;color:var(--on-pine);}
@media (max-width:760px){
  .mb{flex-direction:column;height:auto;}
  .mb > div{flex:none;}
  .mb-h{position:relative;inset:auto;flex-direction:row;justify-content:flex-start;padding:16px 18px;gap:14px;}
  .mb-k{writing-mode:horizontal-tb;transform:none;}
  .mb-h .mi{order:0;}
  .mb > div.on .mb-h{display:none;}
  .mb-c{position:relative;inset:auto;display:none;opacity:1;visibility:visible;}
  .mb > div.on .mb-c{display:flex;}
  .mb-big{font-size:72px;} .mb-ct{margin-bottom:20px;}
}

/* C · le défilement guidé */
.mc{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:40px 56px;align-items:start;}
.mc-s{position:sticky;top:120px;padding:8px 0;}
.mc-big{display:block;font-family:var(--display);font-size:clamp(110px,13vw,190px);line-height:.8;letter-spacing:-.04em;color:var(--ember);}
.mc-k{display:block;margin-top:18px;font-family:var(--display);font-size:clamp(26px,2.6vw,34px);color:#fff;}
.mc-bar{display:flex;gap:6px;margin:22px 0 10px;max-width:320px;}
.mc-bar i{flex:1;height:6px;border-radius:6px;background:rgba(255,255,255,.18);transition:background .3s;}
.mc-bar i.on{background:var(--ember);}
.mc-of{font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#FFCFA3;}
.mc-of b{font-weight:800;}
.mc-l{list-style:none;margin:0;padding:0;display:grid;gap:22px;}
.mc-c{padding:clamp(24px,3vw,36px);border-radius:26px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);opacity:.45;transition:opacity .35s,background .35s,border-color .35s,transform .35s;}
.mc-c.on{opacity:1;background:#fff;border-color:#fff;transform:translateX(-6px);}
.mc-ct{display:flex;align-items:center;gap:14px;margin-bottom:14px;}
.mc-cn{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#FFCFA3;}
.mc-c.on .mc-cn{color:var(--ember-ink);}
.mc-c .mi{background:rgba(255,255,255,.12);} .mc-c .mi svg{stroke:#fff;}
.mc-c.on .mi{background:var(--ember);} .mc-c.on .mi svg{stroke:#2B1304;}
.mc-c h4{margin:0 0 10px;font-family:var(--display);font-weight:400;font-size:clamp(24px,2.5vw,31px);line-height:1.15;color:#fff;text-wrap:balance;}
.mc-c.on h4{color:var(--ink);}
.mc-c p{margin:0;font-size:16.5px;line-height:1.65;color:var(--on-pine);}
.mc-c.on p{color:var(--ink);}
.dark-band{background:var(--pine);border-radius:34px;padding:clamp(30px,5vw,64px);}
.dark-band .mh3{color:#fff;} .dark-band .hand{color:var(--ember);}
@media (max-width:860px){.mc{grid-template-columns:minmax(0,1fr);} .mc-s{display:none;} .mc-c{opacity:1;background:#fff;border-color:#fff;} .mc-c h4{color:var(--ink);} .mc-c p{color:var(--ink);}
  .mc-c .mi{background:var(--ember);} .mc-c .mi svg{stroke:#2B1304;} .mc-cn{color:var(--ember-ink);} .mc-c.on{transform:none;}}

/* D · les grands numéros */
.mz{position:relative;max-width:980px;margin:0 auto;}
.mz-line{position:absolute;left:calc(clamp(96px,13vw,170px) + clamp(18px,3vw,40px) + 9px);top:10px;bottom:10px;width:3px;border-radius:3px;background:var(--mint);}
.mz-line i{display:block;width:100%;height:var(--p,0%);border-radius:3px;background:var(--ember);transition:height .15s linear;}
.mz-l{list-style:none;margin:0;padding:0;display:grid;gap:clamp(34px,5vw,56px);}
.mz-r{display:grid;grid-template-columns:clamp(96px,13vw,170px) 21px minmax(0,1fr);gap:0 clamp(18px,3vw,40px);align-items:start;opacity:.25;transform:translateY(14px);transition:opacity .6s,transform .6s;}
.mz-r.in{opacity:1;transform:none;}
.mz-n{font-family:var(--display);font-size:clamp(72px,10vw,132px);line-height:.82;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:2px var(--ember);text-align:right;}
.mz-r.in .mz-n{color:var(--peach2);}
.mz-dot{position:relative;z-index:1;width:21px;height:21px;margin-top:14px;border-radius:50%;background:#fff;border:3px solid var(--ember);}
.mz-k{display:flex;align-items:center;gap:12px;font-size:12.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--ember-ink);}
.mz-i{width:40px;height:40px;border-radius:12px;background:var(--mint);}
.mz-c h4{margin:12px 0 10px;font-family:var(--display);font-weight:400;font-size:clamp(26px,3vw,38px);line-height:1.1;color:var(--ink);text-wrap:balance;}
.mz-c p{margin:0;max-width:60ch;font-size:17px;line-height:1.65;color:var(--ink);}
@media (max-width:640px){.mz-line{left:9px;} .mz-r{grid-template-columns:21px minmax(0,1fr);gap:0 18px;}
  .mz-n{grid-column:2;grid-row:1;text-align:left;font-size:64px;margin-bottom:8px;} .mz-dot{grid-column:1;grid-row:1;} .mz-c{grid-column:2;}}
'''

JS = '''<script>
// B · les volets
[].forEach.call(document.querySelectorAll('[data-acc]'),function(root){var items=[].slice.call(root.children);
items.forEach(function(it,i){it.querySelector('.mb-h').addEventListener('click',function(){items.forEach(function(o,j){o.classList.toggle('on',i===j);o.querySelector('.mb-h').setAttribute('aria-expanded',i===j);});
var c=it.querySelector('.mb-c');c.setAttribute('tabindex','-1');setTimeout(function(){c.focus({preventScroll:true});},60);});});});
// C · le défilement guidé
[].forEach.call(document.querySelectorAll('[data-scroll]'),function(root){var cards=[].slice.call(root.querySelectorAll('.mc-c')),bars=root.querySelectorAll('.mc-bar i');
function set(i){cards.forEach(function(c,j){c.classList.toggle('on',i===j);});[].forEach.call(bars,function(b,j){b.classList.toggle('on',j<=i);});
root.querySelector('[data-mc=n]').textContent=cards[i].getAttribute('data-n');root.querySelector('[data-mc=k]').textContent=cards[i].getAttribute('data-k');root.querySelector('[data-mc=i]').textContent=i+1;}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)set(cards.indexOf(e.target));});},{rootMargin:'-45% 0px -45% 0px'});cards.forEach(function(c){io.observe(c);});}});
// D · les grands numéros
[].forEach.call(document.querySelectorAll('[data-line]'),function(root){var rows=[].slice.call(root.querySelectorAll('.mz-r')),fill=root.querySelector('.mz-line');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)e.target.classList.add('in');});},{rootMargin:'0px 0px -20% 0px'});rows.forEach(function(r){io.observe(r);});}
else rows.forEach(function(r){r.classList.add('in');});
var tick=false;function upd(){tick=false;var r=root.getBoundingClientRect(),vh=window.innerHeight,p=(vh*0.6-r.top)/r.height;p=Math.max(0,Math.min(1,p));fill.style.setProperty('--p',(p*100).toFixed(1)+'%');}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});upd();});
</script>'''

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>Étapes de l’audit · 4 versions modernes</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Version %s</b><span>%s</span></div>' % (k, t)
box = lambda id_, inner, cls='': '<section class="room" id="%s"><div class="wrap"><div class="%s">%s%s</div></div></section>' % (id_, cls, HEAD, inner)
body = ('<main>' +
        lab('A', 'Le bento : six tuiles de tailles et de couleurs différentes, tout se lit d’un coup') + box('ma', variant_a()) +
        lab('B', 'Les volets : on clique sur une bande, elle s’ouvre en grand') + box('mb', variant_b()) +
        lab('C', 'Le défilement guidé : le grand numéro reste en place pendant que les étapes défilent') + box('mc', variant_c(), 'dark-band') +
        lab('D', 'Les grands numéros : une liste éditoriale, une ligne se remplit au fil de la lecture') + box('mz', variant_d()) + '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »') + JS
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT, N, 'steps')
