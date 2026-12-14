"""TEST of a page for companies (vous): the new audit managérial, the custom programmes from Élodie's Drive, the CPAM du
Gard and Groupe CREO work, the steps and an FAQ. Built from a copy of the formations page (header, logos, footer, styles),
written to the scratchpad only: the real site is not touched.
    python3 make_entreprise_test.py [output.html]"""
import re, sys
SRC = '/home/user/optp-site/site-ose/formations.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/546659969943/scratchpad/ent/entreprises-test.html'
SITE = 'https://oseprendretaplace.fr/'
RDV = 'https://calendly.com/eb-formationconsulting/30min'
CONTACT = SITE + 'contact'
CHK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7.5 12.5l3 3 6-6.5"/></svg>'
ARR = '<span aria-hidden="true">→</span>'

def _ic(d):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'
IC = {'pulse': _ic('<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/><path d="M3.22 12H9.5l.5-1 2 4.5 2-7 1.5 3.5h5.27"/>'),
      'team': _ic('<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'),
      'thermo': _ic('<path d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0Z"/><path d="M12 11v6"/>'),
      'stetho': _ic('<path d="M11 2v2"/><path d="M5 2v2"/><path d="M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1"/><path d="M8 15a6 6 0 0 0 12 0v-3"/><circle cx="20" cy="10" r="2"/>'),
      'rx': _ic('<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>')}

s = open(SRC, encoding='utf-8').read()
head = s[:s.index('<header')]
header = s[s.index('<header'):s.index('</header>') + len('</header>')]
tail = s[s.index('</main>'):]
arch = re.search(r'<div class="arch"><img src="([^"]+)"', s).group(1)
a = s.index('<div class="sp-band">')
band = s[a:s.index('<section', a)]
LOGOS = re.findall(r'<img src="([^"]+)" alt="([^"]+)"', band)
RANDSTAD = 'data:image/svg+xml;base64,' + __import__('base64').b64encode(open('/home/user/optp-site/site-ose/images/clients/randstad.svg', 'rb').read()).decode()
tiles = ('<li><img src="%s" alt="Randstad"></li>' % RANDSTAD + '<li class="txt">CPAM du Gard</li>' +
         ''.join('<li><img src="%s" alt="%s"></li>' % (src, alt) for src, alt in LOGOS))

def rep(x, a, b):
    assert x.count(a) == 1, a[:60]
    return x.replace(a, b)

head = rep(head, '<title>Les formations · Ose prendre ta place</title>', '<title>Entreprises · test</title>')
header = rep(header, '<a href="#top" aria-current="page">Les formations</a>',
             '<a href="%sformations">Les formations</a><a href="#top" aria-current="page">Entreprises</a>' % SITE)

def ul(items, cls='pk-l'):
    return '<ul class="%s">' % cls + ''.join('<li>%s<span>%s</span></li>' % (CHK, i) for i in items) + '</ul>'

# ---- programmes, from the PDF programmes in the Drive (objectives as written there)
PROGRAMMES = [
 ('Prise de poste', [
  ('Naviguer en toute confiance', '2 jours · 14 h', 'Toutes les personnes ayant une fonction managériale.',
   ['Identifier les fondamentaux du management et de la fonction managériale', 'Développer l’engagement et la motivation des collaborateurs',
    'Communiquer de manière claire et structurée', 'Animer des rituels managériaux', 'Gérer les fautes, les conflits et les erreurs']),
  ('Du terrain au management : prendre sa place de responsable d’agence', '3 jours · 21 h · entièrement sur mesure',
   'Responsables d’agence en prise de poste ou avec moins de 2 ans d’expérience managériale.',
   ['Identifier les fondamentaux du management et de la fonction managériale', 'Structurer son temps et ses priorités de manager',
    'Prioriser les missions de son équipe', 'Piloter les résultats de son équipe',
    'Poser un cadre managérial équilibré entre bienveillance et exigence', 'Animer ses rituels managériaux'])]),
 ('Managers confirmés', [
  ('Naviguer vers l’excellence', '2 jours · 14 h', 'Managers avec plus de 6 mois d’expérience, après « Naviguer en toute confiance ».',
   ['Renforcer le leadership et l’influence managériale', 'Développer les compétences d’écoute active et de communication',
    'Optimiser l’impact des feedbacks', 'Gérer la motivation et l’engagement des équipes',
    'Perfectionner la gestion de crise et les situations conflictuelles']),
  ('De l’opérationnel au stratégique : affirmer sa posture de manager', '3 jours · 21 h · entièrement sur mesure',
   'Responsables d’agence avec 2 ans d’expérience managériale.',
   ['Renforcer son leadership et son influence managériale', 'Maîtriser l’art de la délégation',
    'Piloter son agence avec une posture stratégique', 'Développer sa communication managériale',
    'Prévenir les conflits et les situations de crise'])]),
 ('Toute l’équipe', [
  ('Avancer ensemble : comprendre sa posture pour faire équipe', 'Une demi-journée · 3 h 30', 'Tous les collaborateurs de l’entreprise.',
   ['Comprendre l’impact de sa posture sur l’équipe', 'Adopter une posture proactive et constructive au quotidien',
    'Renforcer son engagement et sa réactivité au quotidien'])]),
 ('Travail temporaire', [
  ('Sérénité & Efficacité : le parcours managérial du travail temporaire', '2 jours · 14 h', 'Toutes les personnes ayant une fonction managériale en agence.',
   ['Construire sa posture managériale au sein d’une agence de travail temporaire', 'Développer les leviers d’engagement et de fidélisation en agence',
    'Structurer sa communication pour aligner les équipes sur les enjeux', 'Piloter la performance opérationnelle par les rituels managériaux',
    'Traiter l’erreur, la faute et le conflit']),
  ('Piloter son agence de travail temporaire : management & développement commercial', '3 jours · 21 h',
   'Responsables d’agence de travail temporaire, avec plus de 6 mois d’expérience managériale et commerciale.',
   ['Connaître les fondamentaux du management et les leviers de performance', 'Développer des compétences en communication et en écoute active',
    'Élaborer une stratégie commerciale adaptée au marché du travail temporaire', 'Structurer un plan de prospection efficace',
    'Optimiser la prospection téléphonique', 'Gérer les objections et sécuriser les relances commerciales'])]),
]

def prog_card(title, dur, public, objs):
    return ('<article class="prg-c"><span class="trk-k">%s</span><h3>%s</h3><p class="prg-p"><b>Pour qui :</b> %s</p>%s'
            '<div class="prg-f"><span>Sur devis</span><a href="%s">Demander le programme %s</a></div></article>') % (dur, title, public, ul(objs), CONTACT, ARR)

programmes = ''.join('<div class="prg-g"><p class="prg-gt">%s</p><div class="prg">%s</div></div>' % (g, ''.join(prog_card(*p) for p in ps))
                     for g, ps in PROGRAMMES)

AUDIT_STEPS = [('Cadrage', 'Nous fixons le cap.', 'Avec la direction ou les RH : vos objectifs, le périmètre, les managers concernés.'),
               ('Questionnaire', 'Chaque manager répond.', 'Un questionnaire en ligne : style dominant, radar de maturité, points de vigilance.'),
               ('Entretiens', 'J’écoute le terrain.', 'Des entretiens avec une partie des managers et de leurs collaborateurs.'),
               ('Rapport', 'Je vous montre ce que je vois.', 'Les forces, les points de vigilance et les priorités de votre management.'),
               ('Plan d’action', 'Nous décidons de la suite.', 'Une restitution, puis un plan d’action : formation sur mesure, ateliers, outils.')]
STEPS = [('Échange', 'On se parle.', '30 minutes pour comprendre votre contexte, vos managers et ce qui ne fonctionne plus.'),
         ('Analyse', 'J’analyse vos besoins.', 'Vos objectifs, vos situations concrètes, le profil de vos managers.'),
         ('Proposition', 'Je construis sur mesure.', 'Un programme adapté et un devis. Financement OPCO possible.'),
         ('Démarrage', 'La formation commence.', 'Rapidement après la signature de la convention, selon le planning défini ensemble.')]

def steps(items):
    return '<ol class="stp">' + ''.join('<li><span class="stp-n">%d</span><span class="stp-k">%s</span><h3>%s</h3><p>%s</p></li>' % (i + 1, k, h, p)
                                        for i, (k, h, p) in enumerate(items)) + '</ol>'

FAQ = [('La formation peut-elle être financée par notre OPCO ?', 'Oui, un financement OPCO est possible.'),
       ('Où se déroule la formation ?', 'Au choix : sur site dans vos locaux, à distance, ou en format hybride, selon vos équipes.'),
       ('Combien de managers par session ?', '12 participants maximum.'),
       ('Dans quel délai pouvons-nous démarrer ?', 'Rapidement : la formation démarre après la signature de la convention de formation, selon le planning défini ensemble.'),
       ('Les programmes peuvent-ils être adaptés à notre secteur ?', 'Oui. Chaque programme est construit à partir de vos situations réelles et des réalités de votre secteur.'),
       ('Comment les acquis sont-ils évalués ?', 'Par un QCM et, selon les programmes, par des mises en pratique.'),
       ('Accueillez-vous des personnes en situation de handicap ?', 'Oui. Les besoins de chaque personne sont analysés avant la formation.'),
       ('Quelle différence entre l’audit managérial et l’audit offert du site ?', 'L’audit offert est un questionnaire en ligne, pour un manager seul. L’audit managérial s’adresse à l’entreprise : il réunit les réponses de vos managers, des entretiens et vos objectifs, pour aboutir à un plan d’action.')]

main = '''<main id="top">
<section class="fh ent-h"><div class="wrap">
  <div class="fh-t"><span class="hand">Entreprises · formation et accompagnement des managers</span>
    <h1>Vos managers ont été promus pour leur expertise. <em>Je les forme à manager.</em></h1>
    <p class="fh-sub">Audit managérial, formations sur mesure et outils, construits à partir de vos situations réelles.</p>
    <p class="lede">Je travaille avec vos managers sur ce qu’ils vivent vraiment : leur posture, leurs rituels, leurs entretiens, leurs tensions d’équipe. Pour qu’ils repartent avec une méthode qu’ils appliquent dès le lendemain.</p>
    <div class="ctas"><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a><a class="btn ghost2" href="#programmes">Voir les programmes</a></div></div>
  <div class="fh-v"><div class="arch"><img src="''' + arch + '''" alt="Élodie Boyer" width="420" height="540"></div>
    <div class="fh-st"><b>12</b>participants max</div><div class="fh-st s2"><b>7</b>programmes</div></div>
</div>
<div class="wrap"><ul class="fh-s"><li><b>Sur site ou à distance</b><span>ou en format hybride, selon vos équipes</span></li><li><b>OPCO</b><span>financement possible</span></li><li><b>Démarrage rapide</b><span>selon le planning défini ensemble</span></li></ul></div></section>

<div class="lg-band"><div class="wrap"><p class="lg-k">Ils m’ont confié leurs managers</p><ul class="lg-g">''' + tiles + '''</ul></div></div>

<section class="room mint" id="offres"><div class="wrap">
  <div class="ctr"><span class="hand">Comment je vous accompagne</span><h2 class="h2">3 façons de travailler ensemble</h2>
    <p class="sub">Chaque offre répond à un besoin. Vous pouvez en choisir une, ou les enchaîner : comprendre, former, puis outiller vos managers.</p></div>
  <ol class="w3">
    <li class="w3-c dark"><span class="w3-n">1</span><span class="w3-v">Comprendre</span><span class="nv">Nouveau</span>
      <h3>L’audit managérial</h3>
      <p class="w3-w">Pour savoir ce qui ne fonctionne pas dans le management de vos équipes, avant d’agir.</p>
      <ul><li>Questionnaire, entretiens et rapport</li><li>Un plan d’action concret</li></ul>
      <div class="w3-f"><b>Sur devis</b><a href="#audit">Découvrir l’audit ''' + ARR + '''</a></div></li>
    <li class="w3-c"><span class="w3-n">2</span><span class="w3-v">Former</span>
      <h3>Les formations sur mesure</h3>
      <p class="w3-w">Pour donner à vos managers une méthode qu’ils appliquent dès le lendemain.</p>
      <ul><li>7 programmes, d’une demi-journée à 3 jours</li><li>Sur site, à distance ou hybride</li></ul>
      <div class="w3-f"><b>Sur devis · OPCO possible</b><a href="#programmes">Voir les programmes ''' + ARR + '''</a></div></li>
    <li class="w3-c"><span class="w3-n">3</span><span class="w3-v">Outiller</span>
      <h3>Le Winter Pack PME</h3>
      <p class="w3-w">Pour que tous vos managers mènent leurs entretiens avec la même méthode.</p>
      <ul><li>8 outils prêts à l’emploi : trames d’entretien, OTO, réunion d’équipe…</li><li>De 5 à 20 managers</li></ul>
      <div class="w3-f"><b>Dès 490 €</b><a href="https://winterpack.oseprendretaplace.fr/">Découvrir le Winter Pack ''' + ARR + '''</a></div></li>
  </ol>
</div></section>

<section class="room" id="audit"><div class="wrap aud-e">
  <div class="ctr"><span class="nv">Nouveau</span><span class="hand">L’audit managérial</span><h2 class="h2">On ne soigne pas sans diagnostic.</h2></div>
  <div class="fk">
    <div class="fk-hd" aria-hidden="true"><span>Les symptômes</span><span></span><span>Le diagnostic</span><span></span><span>Le traitement</span></div>
    <div class="fk-p fk-md"><p class="fk-t">Chez le médecin</p><div class="fk-g"><div class="fk-s"><span class="fk-i">''' + IC['thermo'] + '''</span><b>Vous êtes fatigué.</b><span>Fatigue, mauvais sommeil, baisse de forme.</span></div><svg class="fk-br" viewBox="0 0 44 100" preserveAspectRatio="none" aria-hidden="true"><path class="up" d="M0 50 H22 V25 H44" vector-effect="non-scaling-stroke"/><path class="lo" d="M22 50 V75 H44" vector-effect="non-scaling-stroke"/></svg><div class="fk-n fk-no fk-d1"><span class="fk-tag">Sans examen</span><span>Il ne vous examine pas.</span></div><span class="fk-a fk-no fk-a1" aria-hidden="true"></span><div class="fk-n fk-no fk-e1"><span class="fk-tag">Au hasard</span><span>Il vous prescrit des vitamines. Peut-être que ça ira mieux. Peut-être pas.</span><i class="fk-b" aria-label="résultat incertain">?</i></div><div class="fk-n fk-yes fk-d2"><span class="fk-tag">Avec examen</span><span>Il vous examine, vous pose des questions, demande des analyses.</span></div><span class="fk-a fk-yes fk-a2" aria-hidden="true"></span><div class="fk-n fk-yes fk-e2"><span class="fk-tag">Le bon traitement</span><span>Il prescrit ce dont vous avez besoin, ni plus ni moins.</span><i class="fk-b" aria-label="résultat adapté">✓</i></div></div></div>
    <span class="fk-eq">c’est pareil</span>
    <div class="fk-p fk-en"><p class="fk-t">Dans votre entreprise</p><div class="fk-g"><div class="fk-s"><span class="fk-i">''' + IC['team'] + '''</span><b>« Ça ne va pas. »</b><span>Tensions, départs, entretiens bâclés, managers débordés.</span></div><svg class="fk-br" viewBox="0 0 44 100" preserveAspectRatio="none" aria-hidden="true"><path class="up" d="M0 50 H22 V25 H44" vector-effect="non-scaling-stroke"/><path class="lo" d="M22 50 V75 H44" vector-effect="non-scaling-stroke"/></svg><div class="fk-n fk-no fk-d1"><span class="fk-tag">Sans diagnostic</span><span>Posture des managers, rituels, communication, conflit ? Pas de réponse claire.</span></div><span class="fk-a fk-no fk-a1" aria-hidden="true"></span><div class="fk-n fk-no fk-e1"><span class="fk-tag">Au hasard</span><span>On lance une formation au management. Elle traite les symptômes.</span><i class="fk-b" aria-label="résultat incertain">?</i></div><div class="fk-n fk-yes fk-dk fk-d2"><span class="fk-tag">Avec l’audit managérial</span><span>Un questionnaire pour chaque manager, des entretiens, l’analyse de vos pratiques.</span></div><span class="fk-a fk-yes fk-a2" aria-hidden="true"></span><div class="fk-n fk-yes fk-e2"><span class="fk-tag">Le plan d’action</span><span>La bonne formation, pour les bons managers, sur les bons sujets. Elle traite la cause.</span><i class="fk-b" aria-label="résultat adapté">✓</i></div></div></div>
  </div>
  <p class="par-p">Sans diagnostic, une formation traite les symptômes. <em>Avec, elle traite la cause.</em></p>
  <h3 class="aud-h3">Comment se déroule l’audit</h3>
  ''' + steps(AUDIT_STEPS) + '''
  <div class="aud-r"><div><p class="aud-rk">Ce que vous recevez</p>''' + ul(['Un rapport sur le management de vos équipes', 'Vos priorités, classées', 'Un plan d’action concret, présenté lors d’une restitution']) + '''</div>
    <div class="aud-rc"><b>Sur devis</b><span>selon le nombre de managers</span><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Parler de l’audit ''' + ARR + '''</a></div></div>
</div></section>

<section class="room peach" id="programmes"><div class="wrap">
  <div class="ctr"><span class="hand">Formations sur mesure</span><h2 class="h2">Des programmes construits pour vos managers</h2>
    <p class="sub">Chaque programme part de vos situations réelles. Voici ceux que j’anime déjà, à adapter à votre contexte.</p></div>
  ''' + programmes + '''
  <ul class="prg-i"><li>Sur site, à distance ou hybride</li><li>12 participants maximum</li><li>Apports, mises en situation, jeux de rôles</li><li>Évaluation par QCM</li><li>Financement OPCO possible</li><li>Analyse des besoins pour les personnes en situation de handicap</li></ul>
</div></section>

ection class="room peach" id="etapes"><div class="wrap">
  <div class="ctr"><span class="hand">Les étapes</span><h2 class="h2">Comment se passe une formation ?</h2></div>
  ''' + steps(STEPS) + '''
  <div class="ctarow center"><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a></div>
</div></section>

<section class="room" id="faq"><div class="wrap fqw">
  <div><span class="hand">FAQ</span><h2 class="h2">Vos questions</h2>
    <p class="sub">Une autre question ? Parlons-en directement :</p><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a></div>
  <div class="faq">''' + ''.join('<details class="fq"><summary>%s</summary><div class="fq-a"><p>%s</p></div></details>' % qa for qa in FAQ) + '''</div>
</div></section>

<section class="room mint" id="contact-ent"><div class="wrap ent-cta">
  <span class="hand">Et maintenant ?</span><h2 class="h2">Parlons de vos managers.</h2>
  <p class="sub">30 minutes pour comprendre votre situation et voir ensemble par où commencer : l’audit, une formation ou les outils.</p>
  <div class="ctas"><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a><a class="btn soft" href="''' + CONTACT + '''">Demander un devis</a></div>
</div></section>
'''

CSS = '''
/* entreprises (test) */
.w3{list-style:none;margin:48px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;counter-reset:none;}
.w3-c{position:relative;display:flex;flex-direction:column;gap:12px;padding:30px 28px 24px;border-radius:26px;background:var(--paper);border:2px solid var(--line);box-shadow:0 24px 40px -34px rgba(8,80,85,.6);}
.w3-c.dark{background:var(--pine);border-color:var(--pine);color:#fff;}
.w3-c + .w3-c::before{content:"→";position:absolute;left:-19px;top:44px;width:30px;height:30px;display:grid;place-items:center;border-radius:50%;background:var(--ember);color:#2B1304;font-weight:800;font-size:16px;z-index:2;}
.w3-n{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--ember);color:#fff;font-family:var(--display);font-size:22px;}
.w3-c.dark .w3-n{background:var(--ember);color:#2B1304;}
.w3-v{font-family:var(--hand);font-weight:700;font-size:28px;line-height:1;color:var(--ember-ink);}
.w3-c.dark .w3-v{color:var(--ember);}
.w3-c .nv{position:absolute;top:30px;right:26px;margin:0;}
.w3-c h3{margin:0;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.15;color:var(--ink);}
.w3-c.dark h3{color:#fff;}
.w3-w{margin:0;font-weight:700;color:var(--pine);line-height:1.5;}
.w3-c.dark .w3-w{color:#fff;}
.w3-c ul{margin:0;padding:0 0 0 18px;display:grid;gap:6px;font-size:15px;line-height:1.45;color:var(--muted);}
.w3-c.dark ul{color:var(--on-pine-soft);}
.w3-f{margin-top:auto;padding-top:16px;border-top:1.5px dashed var(--line);display:flex;flex-direction:column;align-items:flex-start;gap:6px;}
.w3-c.dark .w3-f{border-top-color:rgba(255,255,255,.25);}
.w3-f b{font-weight:800;color:var(--ink);font-size:15px;}
.w3-c.dark .w3-f b{color:#fff;}
.w3-f a{font-weight:800;color:var(--ember-ink);text-decoration:none;font-size:15px;}
.w3-c.dark .w3-f a{color:var(--ember);}
.w3-f a:hover{text-decoration:underline;}
@media (max-width:900px){.w3{grid-template-columns:minmax(0,1fr);gap:26px;max-width:560px;margin-inline:auto;} .w3-c + .w3-c::before{content:"↓";left:50%;top:-22px;transform:translateX(-50%);}}

.fk{max-width:1120px;margin:44px auto 0;display:grid;}
.fk-hd,.fk-g{display:grid;grid-template-columns:minmax(0,.85fr) 44px minmax(0,1fr) 40px minmax(0,1fr);}
.fk-hd{padding:0 30px 12px;}
.fk-hd span{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);text-align:center;}
.fk-p{position:relative;padding:24px 30px 30px;border-radius:30px;background:var(--peach);}
.fk-p.fk-en{background:var(--mint);}
.fk-t{margin:0 0 14px;font-family:var(--hand);font-weight:700;font-size:32px;line-height:1;color:var(--ember-ink);}
.fk-p.fk-en .fk-t{color:var(--teal);}
.fk-g{grid-template-rows:1fr 1fr;row-gap:16px;}
.fk-s{grid-column:1;grid-row:1/3;align-self:center;display:flex;flex-direction:column;align-items:flex-start;gap:6px;padding:20px;border-radius:22px;background:#fff;box-shadow:0 18px 30px -24px rgba(8,80,85,.6);}
.fk-s b{font-family:var(--display);font-weight:400;font-size:23px;line-height:1.15;color:var(--ink);}
.fk-s > span:last-child{font-size:15px;line-height:1.5;color:var(--muted);}
.fk-i{display:grid;place-items:center;width:46px;height:46px;margin-bottom:4px;border-radius:14px;background:var(--peach);color:var(--ember-ink);}
.fk-p.fk-en .fk-i{background:var(--mint);color:var(--teal);}
.fk-i svg{width:26px;height:26px;}
.fk-br{grid-column:2;grid-row:1/3;width:100%;height:100%;overflow:visible;fill:none;stroke-width:2;}
.fk-br .up{stroke:rgba(8,80,85,.35);stroke-dasharray:6 5;} .fk-br .lo{stroke:var(--pine);}
.fk-d1{grid-column:3;grid-row:1;} .fk-a1{grid-column:4;grid-row:1;} .fk-e1{grid-column:5;grid-row:1;}
.fk-d2{grid-column:3;grid-row:2;} .fk-a2{grid-column:4;grid-row:2;} .fk-e2{grid-column:5;grid-row:2;}
.fk-n{position:relative;display:flex;flex-direction:column;justify-content:center;gap:5px;padding:14px 18px;border-radius:18px;font-size:15px;line-height:1.48;}
.fk-n.fk-no{border:2px dashed rgba(8,80,85,.3);color:var(--muted);}
.fk-n.fk-yes{background:#fff;border:2px solid #fff;color:var(--ink);box-shadow:0 18px 30px -24px rgba(8,80,85,.6);}
.fk-n.fk-dk{background:var(--pine);border-color:var(--pine);color:var(--on-pine);box-shadow:0 22px 36px -22px rgba(8,80,85,.9);}
.fk-tag{font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--muted);}
.fk-n.fk-yes .fk-tag{color:var(--ember-ink);} .fk-p.fk-en .fk-n.fk-yes .fk-tag{color:var(--teal);} .fk-p.fk-en .fk-n.fk-dk .fk-tag{color:var(--ember);}
.fk-b{position:absolute;top:-13px;right:-11px;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;font-style:normal;font-weight:800;font-size:16px;line-height:1;}
.fk-n.fk-no .fk-b{background:#fff;color:var(--muted);border:2px dashed rgba(8,80,85,.35);}
.fk-n.fk-yes .fk-b{background:var(--ember);color:#2B1304;}
.fk-a{position:relative;align-self:center;height:0;margin:0 9px 0 5px;border-top:2px solid var(--pine);color:var(--pine);}
.fk-a.fk-no{border-top-style:dashed;border-top-color:rgba(8,80,85,.35);color:rgba(8,80,85,.35);}
.fk-a::after{content:"";position:absolute;right:-9px;top:-8px;border:6px solid transparent;border-left:9px solid currentColor;border-right:0;}
.fk-eq{justify-self:center;position:relative;z-index:2;margin:-15px 0;padding:7px 20px 9px;border-radius:999px;background:var(--pine);color:#fff;font-family:var(--hand);font-weight:700;font-size:24px;line-height:1;transform:rotate(-3deg);box-shadow:0 12px 24px -14px rgba(8,80,85,.9);}
@media (max-width:860px){.fk-hd,.fk-br{display:none;} .fk-p{padding:22px 18px 26px;}
  .fk-g{grid-template-columns:minmax(0,1fr);grid-template-rows:none;row-gap:0;}
  .fk-s,.fk-d1,.fk-a1,.fk-e1,.fk-d2,.fk-a2,.fk-e2{grid-column:1;grid-row:auto;}
  .fk-s{margin-bottom:18px;align-self:stretch;} .fk-d2{margin-top:22px;}
  .fk-a{justify-self:center;width:0;height:26px;margin:0;border-top:0;border-left:2px solid var(--pine);}
  .fk-a.fk-no{border-left-style:dashed;border-left-color:rgba(8,80,85,.35);}
  .fk-a::after{right:auto;top:auto;left:-7px;bottom:-4px;border:6px solid transparent;border-top:9px solid currentColor;border-bottom:0;}}
.par-p{max-width:760px;margin:40px auto 0;text-align:center;font-family:var(--display);font-size:clamp(24px,2.6vw,32px);line-height:1.3;color:var(--pine);}
.par-p em{font-style:normal;color:var(--ember-ink);}
.aud-h3{margin:72px 0 0;text-align:center;font-family:var(--display);font-weight:400;font-size:clamp(26px,2.8vw,34px);color:var(--ink);}
.lg-band{background:var(--paper);border-bottom:1.5px dashed rgba(8,80,85,.16);padding-block:34px 38px;}
.lg-k{margin:0 0 18px;text-align:center;font-family:var(--hand);font-weight:700;font-size:28px;line-height:1;color:var(--ember-ink);}
.lg-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px;}
.lg-g li{display:grid;place-items:center;height:92px;padding:14px 16px;border-radius:18px;background:#fff;border:2px solid var(--line);box-shadow:0 18px 30px -26px rgba(8,80,85,.6);}
.lg-g li img{display:block;max-height:42px;max-width:100%;width:auto;object-fit:contain;}
.lg-g li img[alt="Actua"]{max-height:58px;}
.lg-g li.txt{font-family:var(--display);font-size:20px;line-height:1.1;color:var(--pine);text-align:center;}
@media (max-width:1020px){.lg-g{grid-template-columns:repeat(3,minmax(0,1fr));}}
@media (max-width:560px){.lg-g{grid-template-columns:repeat(2,minmax(0,1fr));} .lg-g li{height:80px;}}
@media (min-width:641px) and (max-width:1020px){
  .ent-h > .wrap:first-child{grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr)!important;gap:36px!important;align-items:center;}
  .ent-h .fh-v{width:min(100%,280px);}
  .ent-h .fh-st{padding:10px 14px;font-size:12.5px;} .ent-h .fh-st b{font-size:24px;}
  .ent-h .ctas{flex-wrap:wrap;}
}
.ent-h .fh-s{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:18px 24px!important;}
.ent-h .fh-s b{font-size:clamp(20px,2.6vw,34px);line-height:1.08;}
@media (max-width:560px){.ent-h .fh-s{gap:12px!important;} .ent-h .fh-s b{font-size:17px;} .ent-h .fh-s span{font-size:12.5px;line-height:1.35;}}
.ent-h h1{max-width:20ch;font-size:clamp(38px,4.4vw,60px);}
.nv{display:inline-block;margin-bottom:6px;padding:5px 12px;border-radius:999px;background:var(--ember);color:#2B1304;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;}
.aud-e .stp,.room#etapes .stp{margin-top:44px;}
@media (min-width:1021px){.aud-e .stp{grid-template-columns:repeat(5,minmax(0,1fr));} .aud-e .stp::before{left:10%;right:10%;}}
.aud-r{margin-top:40px;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr);gap:24px 40px;align-items:center;padding:clamp(24px,4vw,40px);border-radius:28px;background:var(--mint);}
.aud-rk{margin:0 0 12px;font-family:var(--display);font-size:24px;color:var(--pine);}
.aud-rc{display:flex;flex-direction:column;gap:6px;align-items:flex-start;}
.aud-rc b{font-family:var(--display);font-weight:400;font-size:32px;color:var(--ink);}
.aud-rc > span{color:var(--muted);font-size:15px;margin-bottom:10px;}
.aud-rc .btn{width:auto;}
.prg-g{margin-top:48px;}
.prg-gt{margin:0 0 16px;font-family:var(--hand);font-size:30px;line-height:1;color:var(--ember-ink);}
.prg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;}
.prg-c{display:flex;flex-direction:column;gap:12px;padding:28px 28px 22px;border-radius:26px;background:var(--paper);border:2px solid var(--line);}
.prg-c h3{margin:0;font-family:var(--display);font-weight:400;font-size:24px;line-height:1.2;color:var(--ink);}
.prg-p{margin:0;font-size:15px;color:var(--muted);}
.prg-p b{color:var(--pine);}
.prg-c .pk-l{font-size:15px;}
.prg-f{margin-top:auto;padding-top:14px;border-top:1.5px dashed var(--line);display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;}
.prg-f span{font-weight:800;color:var(--ink);}
.prg-f a{font-weight:800;color:var(--ember-ink);text-decoration:none;}
.prg-f a:hover{text-decoration:underline;}
.prg-i{list-style:none;margin:44px auto 0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:10px;max-width:900px;}
.prg-i li{padding:8px 16px;border-radius:999px;background:var(--paper);border:2px solid var(--line);font-size:14.5px;font-weight:700;color:var(--pine);}
.ref{margin-top:44px;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.65fr);gap:22px;}
.ref-c{display:flex;flex-direction:column;gap:12px;padding:clamp(26px,4vw,40px);border-radius:28px;background:var(--peach);border:2px solid var(--line);}
.ref-c.big{background:var(--pine);border-color:var(--pine);color:#fff;}
.ref-c.big .trk-k{color:var(--ember);}
.ref-c h3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(26px,2.6vw,34px);line-height:1.15;}
.ref-c.big h3{color:#fff;}
.ref-c p{margin:0;line-height:1.6;}
.ref-c.big p{color:var(--on-pine-soft);}
.ref-p{list-style:none;margin:6px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;}
.ref-p li{padding:12px 14px;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);font-size:14.5px;line-height:1.4;color:#fff;}
.ref-p b{display:block;font-family:var(--hand);font-size:22px;font-weight:700;color:var(--ember);}
.ref-c.big .ref-n{margin-top:4px;font-weight:700;color:#fff;}
.ref-n b{font-family:var(--display);font-weight:400;font-size:26px;color:#FFCFA3;}
.ent-cta{text-align:center;display:flex;flex-direction:column;align-items:center;}
.ent-cta .ctas{justify-content:center;margin-top:10px;}
.ent-cta .btn{width:auto;}
@media (max-width:900px){.aud-r,.ref{grid-template-columns:minmax(0,1fr);} .prg{grid-template-columns:minmax(0,1fr);}}
@media (max-width:560px){.ref-p{grid-template-columns:minmax(0,1fr);}}
'''
main = main.replace(' :', '\u00a0:').replace(' ?', '\u00a0?').replace('« ', '«\u00a0').replace(' »', '\u00a0»')
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
open(OUT, 'w', encoding='utf-8').write(head + header + '\n' + main + tail)
print('ok', OUT)
