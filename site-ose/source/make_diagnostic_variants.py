"""TEST: 5 visual proposals for the "On ne soigne pas sans diagnostic" block of the companies page (the doctor story and its
comparison with the audit managérial), on one comparison page in the scratchpad (the real site is not touched).
    python3 make_diagnostic_variants.py [output.html]"""
import sys
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/diagnostic-variantes.html'

def ic(d, sw='1.8'):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>') % (sw, d)
I = dict(
    thermo=ic('<path d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0Z"/><path d="M12 11v6"/>'),
    stetho=ic('<path d="M11 2v2"/><path d="M5 2v2"/><path d="M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1"/><path d="M8 15a6 6 0 0 0 12 0v-3"/><circle cx="20" cy="10" r="2"/>'),
    rx=ic('<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>'),
    team=ic('<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'),
    search=ic('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/><path d="M8 10.5h5M10.5 8v5"/>'),
    x=ic('<path d="M18 6 6 18M6 6l12 12"/>', '2.6'),
    ok=ic('<path d="M20 6 9 17l-5-5"/>', '2.6'),
    plus=ic('<path d="M12 5v14M5 12h14"/>', '2.8'),
)
HEAD = ('<div class="ctr"><span class="nv">Nouveau</span><span class="hand">L’audit managérial</span>'
        '<h2 class="h2">On ne soigne pas sans diagnostic.</h2>%s</div>')
STORY = ('Vous êtes fatigué, vous allez chez le médecin. Sans vous examiner, il vous prescrit des vitamines. '
         'Peut-être que ça ira mieux. Peut-être pas, si le problème était ailleurs.')
PUNCH = '<p class="pp">Sans diagnostic, une formation traite les symptômes. <em>Avec, elle traite la cause.</em></p>'

# 1 · Sans / Avec: two big cards side by side, the wrong way and the right way, doctor then company
def v1_card(ok, title, med, ent, res):
    return ('<article class="v1-c %s"><h3 class="v1-h"><span class="v1-b">%s</span>%s</h3>'
            '<div class="v1-r"><span class="ic">%s</span><div><span class="v1-k">Chez le médecin</span>%s</div></div>'
            '<div class="v1-r"><span class="ic">%s</span><div><span class="v1-k">Dans votre entreprise</span>%s</div></div>'
            '<p class="v1-res">%s</p></article>') % ('v1-ok' if ok else 'v1-no', I['ok'] if ok else I['x'], title,
                                                    I['stetho'], med, I['team'], ent, res)
V1 = ('<section class="room" id="v1"><div class="wrap">' + HEAD % '' + '<div class="v1-g">' +
      v1_card(False, 'Sans diagnostic', 'Sans vous examiner, il vous prescrit des vitamines. Peut-être que ça ira mieux. Peut-être pas.',
              'On lance une formation au management, sans savoir ce qui ne fonctionne pas.', 'On traite les symptômes.') +
      v1_card(True, 'Avec diagnostic', 'Il vous examine, vous pose des questions, demande des analyses. Puis il prescrit ce dont vous avez besoin.',
              '<b>L’audit managérial</b>, puis <b>le plan d’action</b> : la bonne formation, pour les bons managers, sur les bons sujets.',
              'On traite la cause.') +
      '</div>' + PUNCH + '</div></section>')

# 2 · Le parcours de soin: a timeline of 3 big icons; under each, the doctor line and the company line
V2_STEPS = [('thermo', 'Les symptômes', 'Fatigue, mauvais sommeil, baisse de forme.', 'Tensions, départs, entretiens bâclés, managers débordés.'),
            ('stetho', 'Le diagnostic', 'Il vous examine, vous pose des questions, demande des analyses.',
             '<b>L’audit managérial :</b> un questionnaire pour chaque manager, des entretiens, l’analyse de vos pratiques.'),
            ('rx', 'Le traitement', 'Il prescrit ce dont vous avez besoin, ni plus ni moins.',
             '<b>Le plan d’action :</b> la bonne formation, pour les bons managers, sur les bons sujets.')]
V2 = ('<section class="room mint" id="v2"><div class="wrap">' + HEAD % ('<p class="sub">%s</p>' % STORY) + '<ol class="v2-t">' + ''.join(
    '<li class="v2-s%s"><span class="v2-o">%s</span><span class="v2-n">%d · %s</span>'
    '<div class="v2-l v2-m"><span class="v2-k">%s Chez le médecin</span>%s</div>'
    '<div class="v2-l v2-e"><span class="v2-k">%s Dans votre entreprise</span>%s</div></li>'
    % (' hl' if i == 1 else '', I[k], i + 1, n, I['stetho'], m, I['team'], e) for i, (k, n, m, e) in enumerate(V2_STEPS)) +
      '</ol>' + PUNCH + '</div></section>')

# 3 · La consultation: the story as short conversations, the wrong reflex and the right one
def bubble(who, txt, cls):
    return '<div class="v3-m %s"><span class="v3-w">%s</span><p>%s</p></div>' % (cls, who, txt)
def v3_card(ok, title, med, ent):
    def scene(cls, label, icon, q, a, note):
        return ('<div class="v3-cv %s"><p class="v3-t">%s %s</p>%s%s<p class="v3-n">%s</p></div>'
                % (cls, icon, label, bubble(q[0], q[1], 'v3-q'), bubble(a[0], a[1], 'v3-a'), note))
    return ('<article class="v3-c %s"><h3 class="v1-h"><span class="v1-b">%s</span>%s</h3>%s%s</article>'
            % ('v3-ok' if ok else 'v3-no', I['ok'] if ok else I['x'], title,
               scene('v3-med', 'Chez le médecin', I['stetho'], *med), scene('v3-ent', 'Dans votre entreprise', I['team'], *ent)))
V3 = ('<section class="room peach" id="v3"><div class="wrap">' + HEAD % '' + '<div class="v3-g">' +
      v3_card(False, 'Le mauvais réflexe',
              (('Vous', '« Docteur, je suis fatigué. »'), ('Le médecin', '« Prenez des vitamines. »'), 'Sans examen. Peut-être que ça ira mieux. Peut-être pas.'),
              (('Vous', '« Nos managers sont débordés. »'), ('Le réflexe habituel', '« Envoyons-les en formation management. »'), 'Sans diagnostic : une formation au hasard, qui traite les symptômes.')) +
      v3_card(True, 'Le bon réflexe',
              (('Vous', '« Docteur, je suis fatigué. »'), ('Le médecin', '« Je vous examine d’abord. »'), 'Puis il prescrit ce dont vous avez besoin, ni plus ni moins.'),
              (('Vous', '« Nos managers sont débordés. »'), ('Élodie', '« Commençons par un audit managérial. »'), 'Puis le plan d’action : la bonne formation, pour les bons managers, sur les bons sujets.')) +
      '</div>' + PUNCH + '</div></section>')

# 4 · La radio: what you see (symptoms) and what the audit looks for underneath (causes), then the action plan
chips = lambda xs: '<ul class="v4-ch">' + ''.join('<li>%s</li>' % x for x in xs) + '</ul>'
V4 = ('<section class="room" id="v4"><div class="wrap">' + HEAD % (
    '<p class="sub">Fatigué, vous allez chez le médecin. Un bon médecin ne s’arrête pas à la fatigue : il vous examine, '
    'vous pose des questions, demande des analyses. <b>L’audit managérial fait cet examen pour votre management.</b></p>') +
      '<div class="v4-f"><div class="v4-a"><p class="v4-k">Ce que vous voyez</p><p class="v4-u">Les symptômes</p>' +
      chips(['Tensions', 'Départs', 'Entretiens bâclés', 'Managers débordés']) + '</div>'
      '<div class="v4-lens"><span class="v4-li">' + I['search'] + '</span><span>L’audit</span></div>'
      '<div class="v4-b"><p class="v4-k">Ce que l’audit va chercher</p><p class="v4-u">Les causes</p>' +
      chips(['La posture des managers ?', 'Leurs rituels ?', 'La communication ?', 'Un conflit qui s’installe ?']) + '</div></div>'
      '<div class="v4-r"><span class="v4-ar" aria-hidden="true">↓</span><div class="v4-rc"><span class="v4-ri">' + I['rx'] + '</span>'
      '<p><b>Puis le plan d’action :</b> la bonne formation, pour les bons managers, sur les bons sujets.</p></div></div>' +
      PUNCH + '</div></section>')

# 5 · L'ordonnance: the doctor story on the left, the team's "medical file" on the right
V5_FIELDS = [('Symptômes', 'Tensions, départs, entretiens bâclés, managers débordés.'),
             ('Examen', '<b>L’audit managérial :</b> un questionnaire pour chaque manager, des entretiens, l’analyse de vos pratiques.'),
             ('Diagnostic', 'Les forces, les points de vigilance et les priorités de votre management.'),
             ('Ordonnance', '<b>Le plan d’action :</b> la bonne formation, pour les bons managers, sur les bons sujets.')]
V5 = ('<section class="room mint" id="v5"><div class="wrap">' + HEAD % '' + '<div class="v5-g">'
      '<div class="v5-s"><p class="v5-k">Chez le médecin</p><p>' + STORY + '</p>'
      '<p class="v5-k v5-k2">Dans votre entreprise</p><p>C’est pareil. Avant de former, on examine : '
      '<b>sans réponse claire sur ce qui ne fonctionne pas, on forme au hasard.</b></p></div>'
      '<div class="v5-d"><div class="v5-hd"><div><span class="v5-o">Dossier</span><b>Votre équipe</b></div><span class="v5-x">' + I['plus'] + '</span></div>'
      '<dl>' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % f for f in V5_FIELDS) + '</dl>'
      '<span class="v5-st">Audit<br>managérial</span></div></div>' + PUNCH + '</div></section>')

CSS = '''
.vlab{max-width:1120px;margin:0 auto;padding:46px max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));font-family:var(--body);}
.vlab b{display:inline-block;padding:6px 14px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;letter-spacing:.06em;text-transform:uppercase;}
.vlab span{margin-left:10px;color:var(--muted);font-size:15px;}
.nv{display:inline-block;margin-bottom:6px;padding:5px 12px;border-radius:999px;background:var(--ember);color:#2B1304;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;}
.ctr .sub b{color:var(--pine);}
.pp{max-width:780px;margin:48px auto 0;text-align:center;font-family:var(--display);font-size:clamp(24px,2.6vw,32px);line-height:1.3;color:var(--pine);text-wrap:balance;}
.pp em{font-style:normal;color:var(--ember-ink);}
.ic svg,.v2-o svg,.v4-li svg,.v4-ri svg,.v5-x svg{width:100%;height:100%;}
/* 1 */
.v1-g{max-width:1040px;margin:44px auto 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;}
.v1-c{display:flex;flex-direction:column;gap:14px;padding:28px;border-radius:30px;}
.v1-no{background:var(--paper);border:2px dashed rgba(8,80,85,.3);}
.v1-ok{background:var(--pine);color:var(--on-pine);box-shadow:0 30px 50px -30px rgba(8,80,85,.9);}
.v1-h{display:flex;align-items:center;gap:14px;margin:0 0 4px;font-family:var(--display);font-weight:400;font-size:clamp(24px,2.6vw,30px);line-height:1.1;color:var(--ink);}
.v1-ok .v1-h,.v3-ok .v1-h{color:#fff;}
.v1-b{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;}
.v1-b svg{width:22px;height:22px;}
.v1-no .v1-b,.v3-no .v1-b{background:#fff;border:2px dashed rgba(8,80,85,.35);color:var(--muted);}
.v1-ok .v1-b,.v3-ok .v1-b{background:var(--ember);color:#2B1304;}
.v1-r{display:grid;grid-template-columns:46px minmax(0,1fr);gap:14px;align-items:start;padding:16px 18px;border-radius:20px;font-size:15.5px;line-height:1.5;}
.v1-no .v1-r{background:rgba(8,80,85,.05);color:var(--muted);}
.v1-ok .v1-r{background:rgba(255,255,255,.08);}
.v1-r .ic{display:block;width:46px;height:46px;padding:11px;border-radius:14px;background:#fff;color:var(--muted);}
.v1-ok .v1-r .ic{background:rgba(255,255,255,.12);color:var(--ember);}
.v1-k{display:block;margin-bottom:4px;font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--ink);}
.v1-ok .v1-k{color:var(--ember);} .v1-ok .v1-r b{color:#fff;}
.v1-res{margin:auto 0 0;padding-top:16px;border-top:1.5px dashed rgba(8,80,85,.25);font-family:var(--display);font-size:24px;line-height:1.25;color:var(--muted);}
.v1-ok .v1-res{border-top-color:rgba(255,255,255,.25);color:var(--ember);}
/* 2 */
.v2-t{list-style:none;margin:52px auto 0;padding:0;max-width:1120px;position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(4,auto);column-gap:26px;row-gap:12px;}
.v2-t::before{content:"";position:absolute;top:48px;left:16.6%;right:16.6%;border-top:3px dashed rgba(180,86,31,.45);}
.v2-s{grid-row:span 4;display:grid;grid-template-rows:subgrid;justify-items:center;text-align:center;}
.v2-o{position:relative;z-index:1;display:block;width:96px;height:96px;padding:24px;border-radius:50%;background:#fff;color:var(--ember-ink);box-shadow:0 0 0 10px var(--mint),0 18px 30px -18px rgba(8,80,85,.6);}
.v2-s.hl .v2-o{background:var(--pine);color:var(--ember);}
.v2-n{margin-top:8px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);}
.v2-l{width:100%;padding:16px 18px;border-radius:20px;text-align:left;font-size:15.5px;line-height:1.5;color:var(--ink);}
.v2-m{background:var(--peach);}
.v2-e{background:#fff;box-shadow:0 18px 30px -24px rgba(8,80,85,.6);}
.v2-k{display:flex;align-items:center;gap:7px;margin-bottom:5px;font-family:var(--hand);font-weight:700;font-size:21px;line-height:1;color:var(--ember-ink);}
.v2-e .v2-k{color:var(--teal);}
.v2-k svg{flex:none;width:18px;height:18px;}
.v2-e b{color:var(--pine);}
.v2-s.hl .v2-e{background:var(--pine);color:var(--on-pine);} .v2-s.hl .v2-e .v2-k{color:var(--ember);} .v2-s.hl .v2-e b{color:#fff;}
/* 3 */
.v3-g{max-width:1080px;margin:44px auto 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;}
.v3-c{display:flex;flex-direction:column;gap:16px;padding:26px;border-radius:30px;}
.v3-no{background:rgba(255,255,255,.5);border:2px dashed rgba(8,80,85,.3);}
.v3-ok{background:var(--pine);box-shadow:0 30px 50px -30px rgba(8,80,85,.9);}
.v3-cv{display:flex;flex-direction:column;gap:10px;padding:18px;border-radius:22px;background:#fff;}
.v3-ok .v3-cv{background:rgba(255,255,255,.1);}
.v3-t{display:flex;align-items:center;gap:8px;margin:0;font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--ember-ink);}
.v3-cv.v3-ent .v3-t{color:var(--teal);} .v3-ok .v3-cv .v3-t{color:var(--ember);}
.v3-t svg{width:20px;height:20px;}
.v3-m{max-width:86%;display:flex;flex-direction:column;gap:3px;}
.v3-m.v3-q{align-self:flex-start;} .v3-m.v3-a{align-self:flex-end;align-items:flex-end;}
.v3-w{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);}
.v3-ok .v3-w{color:var(--on-pine-soft);}
.v3-m p{margin:0;padding:10px 15px;font-size:15.5px;line-height:1.45;}
.v3-m.v3-q p{border-radius:18px 18px 18px 4px;background:var(--peach);color:var(--ink);}
.v3-cv.v3-ent .v3-m.v3-q p{background:var(--mint);}
.v3-no .v3-m.v3-a p{border-radius:18px 18px 4px 18px;background:#fff;border:2px dashed rgba(8,80,85,.35);color:var(--muted);}
.v3-ok .v3-m.v3-q p{background:#fff;}
.v3-ok .v3-m.v3-a p{border-radius:18px 18px 4px 18px;background:var(--ember);color:#2B1304;font-weight:700;}
.v3-n{margin:2px 0 0;padding-top:10px;border-top:1.5px dashed rgba(8,80,85,.2);font-size:14.5px;line-height:1.5;color:var(--muted);}
.v3-ok .v3-n{border-top-color:rgba(255,255,255,.22);color:#fff;}
/* 4 */
.v4-f{position:relative;max-width:1080px;margin:44px auto 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));}
.v4-a,.v4-b{padding:30px 34px 34px;}
.v4-a{padding-right:84px;border-radius:30px 0 0 30px;background:var(--peach);}
.v4-b{padding-left:84px;border-radius:0 30px 30px 0;background-color:var(--pine);color:#fff;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:26px 26px;}
.v4-k{margin:0;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1;color:var(--ember-ink);}
.v4-b .v4-k{color:var(--ember);}
.v4-u{margin:6px 0 18px;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);}
.v4-b .v4-u{color:var(--on-pine-soft);}
.v4-ch{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px;}
.v4-ch li{padding:10px 16px;border-radius:999px;background:#fff;font-weight:700;font-size:15.5px;color:var(--ink);box-shadow:0 12px 20px -16px rgba(8,80,85,.6);}
.v4-b .v4-ch li{background:transparent;border:2px solid rgba(255,255,255,.55);color:#fff;box-shadow:none;}
.v4-lens{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;width:120px;height:120px;border-radius:50%;background:#fff;border:6px solid var(--ember);box-shadow:0 18px 34px -16px rgba(8,80,85,.8);font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--pine);}
.v4-li{display:block;width:44px;height:44px;color:var(--pine);}
.v4-r{display:flex;flex-direction:column;align-items:center;gap:12px;margin-top:18px;}
.v4-ar{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--ember);color:#2B1304;font-weight:800;}
.v4-rc{display:flex;align-items:center;gap:16px;max-width:640px;padding:18px 24px;border-radius:22px;background:var(--mint);font-size:16.5px;line-height:1.5;color:var(--ink);}
.v4-rc p{margin:0;} .v4-rc b{color:var(--pine);}
.v4-ri{flex:none;display:block;width:50px;height:50px;padding:11px;border-radius:14px;background:#fff;color:var(--ember-ink);}
/* 5 */
.v5-g{max-width:1080px;margin:44px auto 0;display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:48px;align-items:center;}
.v5-s{font-size:17.5px;line-height:1.65;color:var(--ink);}
.v5-s p{margin:0;} .v5-s b{color:var(--pine);}
.v5-k{margin:0 0 6px!important;font-family:var(--hand);font-weight:700;font-size:28px;line-height:1;color:var(--ember-ink);}
.v5-k2{margin-top:24px!important;color:var(--teal);}
.v5-d{position:relative;padding:30px 34px 40px;border-radius:10px;background:#fff;box-shadow:0 30px 50px -30px rgba(8,80,85,.7);transform:rotate(-1deg);}
.v5-hd{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-bottom:16px;border-bottom:4px double var(--pine);}
.v5-o{display:block;font-size:12.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal);}
.v5-hd b{font-family:var(--display);font-weight:400;font-size:30px;line-height:1.1;color:var(--ink);}
.v5-x{flex:none;display:block;width:48px;height:48px;padding:11px;border-radius:12px;background:var(--ember);color:#fff;}
.v5-d dl{margin:0;}
.v5-d dl > div{display:grid;grid-template-columns:150px minmax(0,1fr);gap:16px;align-items:baseline;padding:16px 0;border-bottom:1.5px dashed rgba(8,80,85,.2);}
.v5-d dt{font-family:var(--hand);font-weight:700;font-size:26px;line-height:1;color:var(--ember-ink);}
.v5-d dd{margin:0;font-size:16px;line-height:1.5;color:var(--ink);}
.v5-d dd b{color:var(--pine);}
.v5-st{position:absolute;right:22px;bottom:-22px;padding:8px 14px;border:3px solid var(--ember-ink);border-radius:10px;background:#fff;color:var(--ember-ink);font-size:13px;font-weight:800;letter-spacing:.12em;line-height:1.25;text-align:center;text-transform:uppercase;transform:rotate(-8deg);}
@media (max-width:860px){
  .v1-g,.v3-g{grid-template-columns:minmax(0,1fr);max-width:600px;}
  .v2-t{grid-template-columns:minmax(0,1fr);grid-template-rows:none;row-gap:34px;max-width:560px;}
  .v2-t::before{display:none;}
  .v2-s{grid-row:auto;display:flex;flex-direction:column;align-items:center;gap:12px;}
  .v4-f{grid-template-columns:minmax(0,1fr);max-width:600px;}
  .v4-a,.v4-b{padding:26px 22px 30px;border-radius:28px;}
  .v4-a{padding-bottom:58px;} .v4-b{padding-top:58px;}
  .v4-lens{position:relative;left:auto;top:auto;transform:none;justify-self:center;margin:-46px 0;width:100px;height:100px;font-size:19px;}
  .v4-li{width:36px;height:36px;}
  .v4-rc{padding:16px 18px;}
  .v5-g{grid-template-columns:minmax(0,1fr);max-width:600px;gap:36px;}
  .v5-d{padding:24px 22px 38px;transform:none;}
  .v5-d dl > div{grid-template-columns:minmax(0,1fr);gap:6px;}
}
'''
s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
head = head.replace('<title>Les formations · Ose prendre ta place</title>', '<title>Diagnostic · 5 visuels</title>', 1)
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
lab = lambda k, t: '<div class="vlab"><b>Version %s</b><span>%s</span></div>' % (k, t)
body = ('<main>' + lab('1', 'Sans / Avec : le mauvais et le bon chemin, côte à côte') + V1 +
        lab('2', 'Le parcours de soin : 3 étapes, le médecin et votre entreprise') + V2 +
        lab('3', 'La consultation : l’histoire en petites conversations') + V3 +
        lab('4', 'La radio : ce que vous voyez, ce que l’audit va chercher') + V4 +
        lab('5', 'L’ordonnance : le dossier médical de votre équipe') + V5 + '</main>')
body = body.replace(' :', ' :').replace(' ?', ' ?').replace('« ', '« ').replace(' »', ' »')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('ok', OUT)
