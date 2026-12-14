"""TEST: version 6 B (the equation, with the "sans diagnostic" case) chosen by Élodie, with 3 ways to make the doctor row
look different from the company rows. The two company rows are grouped under one "Dans votre entreprise" heading.
One comparison page in the scratchpad (the real site is not touched).
    python3 make_diagnostic_6b.py [output.html]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import make_diagnostic_variants2 as r2
from make_diagnostic_variants2 import ic, I, SC, page, lab
from make_diagnostic_variants3 import eq_row, ENT6, NO6, sec, PUNCH_B

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/diagnostic-6b.html'
I['plus'] = ic('<path d="M12 5v14M5 12h14"/>', '2.8')
OP = '<span class="e6-op" aria-hidden="true">%s</span>'
MED = [('thermo', 'm1', 'Vous êtes fatigué'), ('stetho', 'm2', 'Il vous examine'), ('rx', 'm3', 'Le bon traitement')]

def med_row(style):
    if style == 'draw':   # the 3 drawings of version 7 instead of icons
        cells = ['<div class="e6-t"><span class="md-pic">%s</span><span class="e6-x">%s</span></div>' % (SC[k], t) for _, k, t in MED]
    else:
        cells = ['<div class="e6-t"><span class="e6-o">%s</span><span class="e6-x">%s</span></div>' % (I[i], t) for i, _, t in MED]
    label = '<p class="e6-k"><span class="md-x">%s</span>Chez le médecin</p>' % I['plus']
    return '<div class="e6-r med md-%s">%s<div class="e6-q">%s</div></div>' % (style, label, cells[0] + OP % '+' + cells[1] + OP % '=' + cells[2])

COMPANY = ('<p class="e6-sep"><span>Dans votre entreprise</span></p>' +
           eq_row('Sans diagnostic', 'nod', NO6) + eq_row('Avec l’audit managérial', 'ent', ENT6))

def variant(id_, style):
    return sec(id_, '', '<div class="e6">' + med_row(style) + COMPANY + '</div>', PUNCH_B)

r2.CSS += '''
.md-x{display:none;}
.e6-sep{display:flex;align-items:center;gap:16px;margin:14px 0 -4px;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1;color:var(--teal);}
.e6-sep::before,.e6-sep::after{content:"";flex:1;border-top:2px dashed rgba(8,80,85,.25);}
/* 1 · drawings */
.md-pic{display:block;width:100%;max-width:180px;border-radius:22px;background:#fff;box-shadow:0 18px 30px -20px rgba(8,80,85,.7);overflow:hidden;}
.md-pic .i7{display:block;width:100%;height:auto;aspect-ratio:4/3;}
.md-draw .e6-op{margin-top:46px;}
/* 2 · prescription pad */
.e6-r.md-pad{position:relative;border-radius:10px;border-top:10px solid var(--ember);background-color:#fff;
  background-image:repeating-linear-gradient(transparent 0 35px,rgba(8,80,85,.07) 35px 36px);box-shadow:0 26px 44px -28px rgba(8,80,85,.7);transform:rotate(-.6deg);}
.md-pad .md-x,.md-dark .md-x{display:grid;place-items:center;width:42px;height:42px;margin-bottom:10px;padding:9px;border-radius:12px;background:var(--ember);color:#fff;}
.md-x svg{width:100%;height:100%;}
.md-pad .e6-o{background:var(--peach);box-shadow:none;border:2px solid rgba(180,86,31,.25);}
.md-pad .e6-x{font-family:var(--hand);font-weight:700;font-size:24px;line-height:1.1;color:var(--ink);}
/* 3 · dark band */
.e6-r.md-dark{background:var(--pine);box-shadow:0 26px 44px -28px rgba(8,80,85,.9);}
.md-dark .e6-k{color:var(--ember);}
.md-dark .e6-o{background:rgba(255,255,255,.1);color:#fff;border:2px solid rgba(255,255,255,.3);box-shadow:none;}
.md-dark .e6-x{color:#fff;} .md-dark .e6-op{color:var(--ember);}
@media (max-width:860px){
  .e6-sep{font-size:25px;gap:10px;}
  .md-pic{border-radius:14px;} .md-draw .e6-op{margin-top:24px;}
  .md-pad .md-x,.md-dark .md-x{margin:0 auto 8px;width:36px;height:36px;padding:8px;}
  .md-pad .e6-x{font-size:19px;}
}
'''

if __name__ == '__main__':
    body = ('<main>' + lab('6 B · 1', 'Le médecin en dessins, votre entreprise en icônes') + variant('m1', 'draw') +
            lab('6 B · 2', 'Le médecin sur une ordonnance') + variant('m2', 'pad') +
            lab('6 B · 3', 'Le médecin en bandeau foncé') + variant('m3', 'dark') + '</main>')
    open(OUT, 'w', encoding='utf-8').write(page('Diagnostic · 6 B, le médecin', body))
    print('ok', OUT)
