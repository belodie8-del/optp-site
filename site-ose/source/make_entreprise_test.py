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
IC.update(search=_ic('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/><path d="M8 10.5h5M10.5 8v5"/>'),
          question=_ic('<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>'),
          dice=_ic('<rect x="3" y="3" width="18" height="18" rx="4"/>' + ''.join('<circle cx="%s" cy="%s" r="1.3" fill="currentColor"/>' % xy
                                                                              for xy in ((8.5, 8.5), (15.5, 15.5), (12, 12), (15.5, 8.5), (8.5, 15.5)))))
CROSS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'

# « On ne soigne pas sans diagnostic » (version 6 B · 2, chosen by Élodie): the doctor's row as a prescription pad, then in
# the company the same equation without a diagnosis (greyed) and with the audit managérial.
def dx_row(cls, label, items):
    cells = []
    for i, (icon, txt, st) in enumerate(items):
        if i:
            cells.append('<span class="dx-op" aria-hidden="true">%s</span>' % ('+' if i == 1 else '='))
        cells.append('<div class="dx-t %s"><span class="dx-o">%s</span><span class="dx-c">%s</span></div>' % (st, IC[icon], txt))
    return '<div class="dx-r %s"><p class="dx-k">%s</p><div class="dx-q">%s</div></div>' % (cls, label, ''.join(cells))
SYMPT = ('team', 'Tensions, départs, managers débordés', '')
DIAG = ('<div class="dx">' +
        dx_row('dx-med', '<span class="dx-cross">%s</span>Chez le médecin' % CROSS,
               [('thermo', 'Vous êtes fatigué', ''), ('stetho', 'Il vous examine', ''), ('rx', 'Le bon traitement', '')]) +
        '<p class="dx-sep"><span>Dans votre entreprise</span></p>' +
        dx_row('dx-no', 'Sans diagnostic', [SYMPT, ('question', 'Pas de diagnostic', 'off'), ('dice', 'Une formation au hasard', 'off')]) +
        dx_row('dx-ok', 'Avec l’audit managérial', [SYMPT, ('search', 'L’audit managérial', 'on'), ('rx', 'Le plan d’action', '')]) +
        '</div>')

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

# « Comment se déroule l’audit » (proposition C, chosen by Élodie), rewritten from her document « Audit Managérial
# Entreprise » (déroulé J-15 to J+10, bloc 4 « comment ça se passe », bloc 5 « ce que vous recevez »), in her own words.
# The report preview follows the structure of her report (verdict on 4 levels, the 6 domains as bars, what already holds,
# declared vs observed, 2 or 3 priority workstreams, plan over 6 to 12 months); its values are an example, labelled as such.
AUDIT_STEPS = [
    ('J-15', 'Le cadrage et le questionnaire',
     'Un appel de 30 minutes pour fixer le périmètre et choisir qui sera interrogé. Vous remplissez un questionnaire de 36 questions, en 30 minutes.',
     'Vos réponses donnent une photo de ce que vous pensez avoir mis en place. La journée vient la confirmer ou la démentir.'),
    ('J-7', 'Les documents',
     'Vous me transmettez une liste de documents : fiches de poste, trames d’entretien, comptes rendus de réunion, objectifs.',
     'Je les dépouille avant de venir, pas pendant. La journée sert à faire parler les gens, pas à lire des documents.'),
    ('Le jour J', 'Une journée chez vous',
     'J’interroge votre direction, trois de vos managers, trois de vos collaborateurs. J’observe une réunion d’équipe réelle, si votre planning en prévoit une. Je regarde ce qui est écrit, ce qui est dit, et ce qui se passe réellement.',
     'Votre activité ne s’arrête pas : une heure pour vous, 45 minutes par manager, 30 minutes par collaborateur. En fin de journée, je vous donne trois constats à chaud.'),
    ('J+7', 'Le rapport',
     'Sous sept jours, vous recevez votre rapport : 20 à 25 pages, pas plus.',
     'Votre niveau de maturité, ce qui tient déjà chez vous, l’écart entre le déclaré et le constaté, et vos 2 ou 3 chantiers prioritaires, dans l’ordre.'),
    ('J+10', 'La restitution',
     'Trois jours plus tard, on reprend le rapport ensemble pendant 1h30, avec vous seul ou avec votre encadrement.',
     'Vous arbitrez le plan d’action ligne à ligne : qui fait quoi, dans quel ordre, sur 6 à 12 mois.'),
]
# example scores out of 18 (0-8 chantier prioritaire, 9-13 fragile, 14-18 solide); total 61/108 = niveau 2
DOMAINS = [('Le rôle du manager', 7), ('La lecture d’équipe', 11), ('La posture et l’autorité', 8),
           ('Le courage et la communication', 10), ('Le pilotage individuel', 15), ('Le collectif', 10)]
RECEIVE = ['Un niveau de maturité managériale, sur quatre niveaux, avec le score de chacun des six domaines.',
           'Ce qui tient déjà chez vous, nommé et prouvé.',
           'L’écart entre ce que vous pensez avoir mis en place et ce que j’ai constaté sur le terrain.',
           'Vos deux ou trois chantiers prioritaires, dans l’ordre, et ce qui se passe si vous ne les traitez pas.',
           'Un plan d’action sur 6 à 12 mois : qui fait quoi, dans quel ordre.']

def audit_block():
    tabs = ''.join('<button type="button" role="tab" id="au-t%d" aria-controls="au-p%d" aria-selected="%s"%s><span>%d</span>%s</button>'
                   % (i, i, 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', i + 1, d) for i, (d, h, p, w) in enumerate(AUDIT_STEPS))
    panels = ''.join('<div class="au-pn" role="tabpanel" id="au-p%d" aria-labelledby="au-t%d"%s><div><span class="au-pd">Étape %d · %s</span><h4>%s</h4><p>%s</p></div>'
                     '<p class="au-pw"><span>Pour vous</span>%s</p></div>'
                     % (i, i, '' if i == 0 else ' hidden', i + 1, d, h, p, w) for i, (d, h, p, w) in enumerate(AUDIT_STEPS))
    steps_html = ('<div class="au-tb" role="tablist" aria-label="Les étapes de l’audit">' + tabs + '</div>' + panels +
                  '<div class="au-nv"><button type="button" data-step="-1">← Étape précédente</button><button type="button" data-step="1">Étape suivante →</button></div>')
    st = lambda v: ('ko', 'Chantier prioritaire') if v <= 8 else (('mid', 'Fragile') if v <= 13 else ('ok', 'Solide'))
    bars = ''.join('<li class="%s"><span class="au-bl">%s</span><span class="au-bt"><i style="width:%.1f%%"></i></span></li>'
                   % (st(v)[0], n, 100 * v / 18) for n, v in DOMAINS)
    prio = [n for n, v in sorted(DOMAINS, key=lambda t: t[1]) if v <= 8]
    holds = [n for n, v in DOMAINS if v >= 14]
    doc = ('<div class="au-d"><div class="au-dh"><div><span class="au-o">Audit managérial</span><b>Rapport</b></div>'
           '<span class="au-b">Ose prendre ta place</span></div>'
           '<p class="au-t">Le verdict</p><div class="au-v"><b>Niveau 2</b><span>sur 4</span><em>Les bonnes volontés sans le cadre</em></div>'
           '<p class="au-t">Les six domaines</p><ul class="au-bars">' + bars + '</ul>'
           '<ul class="au-lg"><li class="ok">Solide</li><li class="mid">Fragile</li><li class="ko">Chantier prioritaire</li></ul>'
           '<p class="au-t">Ce qui tient déjà</p><ul class="au-x ok">' + ''.join('<li>%s</li>' % n for n in holds) + '</ul>'
           '<p class="au-t">Le déclaré et le constaté</p><div class="au-e"><b>Le rôle du manager</b>'
           '<span><i>Déclaré</i>C’est en place</span><span><i>Constaté</i>Ça dépend des managers</span></div>'
           '<p class="au-t">Vos chantiers prioritaires</p><ol class="au-p">' + ''.join('<li><span>%d</span>%s</li>' % (i + 1, n) for i, n in enumerate(prio)) + '</ol>'
           '<p class="au-t">Votre plan d’action sur 6 à 12 mois</p><ul class="au-a">' +
           ''.join('<li>%s</li>' % t for t in ('Qui fait quoi', 'Dans quel ordre', 'Avec quel effort')) + '</ul></div>')
    return ('<div class="au"><div class="au-hd"><span class="hand">L’audit, étape par étape</span><h3 class="au-h3">Comment se déroule l’audit</h3></div>'
            + steps_html +
            '<p class="au-fm">La journée existe en deux formats, sur site et à distance, avec la même grille et le même nombre d’entretiens.</p>'
            '<div class="au-g"><figure class="au-f">' + doc + '<figcaption>Exemple de rapport, à titre d’illustration</figcaption></figure>'
            '<div class="au-r"><p class="au-rk">Ce que vous recevez</p>' + ul(RECEIVE) +
            '<div class="au-rc"><b>Sur devis</b><span>sur site ou à distance</span><a class="btn rdvbtn" href="' + RDV +
            '" target="_blank" rel="noopener">Parler de l’audit ' + ARR + '</a></div></div></div></div>')

# the tabs of « Comment se déroule l’audit »: click a date, the arrow keys, or « Étape précédente / suivante »
AU_JS = '''<script>
(function(){var tabs=[].slice.call(document.querySelectorAll('.au-tb [role=tab]')),cur=0;if(!tabs.length)return;
function show(n){cur=(n+tabs.length)%tabs.length;tabs.forEach(function(t,i){var on=i===cur;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;
document.getElementById('au-p'+i).hidden=!on;});}
tabs.forEach(function(t,i){t.addEventListener('click',function(){show(i);});
t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){show(cur+1);tabs[cur].focus();}if(e.key==='ArrowLeft'){show(cur-1);tabs[cur].focus();}});});
[].forEach.call(document.querySelectorAll('.au-nv button'),function(b){b.addEventListener('click',function(){show(cur+(+b.dataset.step));});});})();
</script>'''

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
       ('Quelle différence entre l’audit managérial et l’audit offert du site ?', 'L’audit gratuit en ligne s’adresse à un manager et lui renvoie son style dominant. L’audit entreprise s’adresse à une direction et lui renvoie l’état de ses pratiques. Les deux ne se remplacent pas.')]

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
  <div class="ctr"><span class="nv">Nouveau</span><span class="hand">L’audit managérial</span><h2 class="h2">On ne soigne pas sans diagnostic.</h2><p class="sub">Aucun médecin ne vous prescrit un traitement sans vous avoir examiné : il pose d’abord un diagnostic. <b>Pour vos managers, c’est pareil.</b> Avant de les former, il faut savoir ce qui ne fonctionne pas.</p></div>
  ''' + DIAG + '''
  <p class="par-p">Sans diagnostic, une formation traite les symptômes. <em>Avec, elle traite la cause.</em></p>
  ''' + audit_block() + '''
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

.aud-e .ctr .sub{max-width:760px;} .aud-e .ctr .sub b{color:var(--pine);}
.dx{max-width:1000px;margin:44px auto 0;display:grid;gap:22px;}
.dx-r{display:grid;grid-template-columns:190px minmax(0,1fr);align-items:center;gap:20px;padding:26px 30px;border-radius:30px;}
.dx-k{margin:0;font-family:var(--hand);font-weight:700;font-size:32px;line-height:1.05;color:var(--teal);}
.dx-q{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1fr);align-items:start;gap:10px;}
.dx-t{display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;}
.dx-o{display:block;width:104px;height:104px;padding:26px;border-radius:50%;background:#fff;color:var(--teal);box-shadow:0 18px 30px -20px rgba(8,80,85,.7);}
.dx-o svg,.dx-cross svg{display:block;width:100%;height:100%;}
.dx-c{font-weight:800;font-size:16px;line-height:1.35;color:var(--ink);}
.dx-op{align-self:start;margin-top:30px;font-family:var(--display);font-size:46px;line-height:1;color:var(--ember-ink);}
.dx-med{border-radius:10px;border-top:10px solid var(--ember);background-color:#fff;background-image:repeating-linear-gradient(transparent 0 35px,rgba(8,80,85,.07) 35px 36px);
  box-shadow:0 26px 44px -28px rgba(8,80,85,.7);transform:rotate(-.6deg);}
.dx-med .dx-k{color:var(--ember-ink);}
.dx-cross{display:block;width:42px;height:42px;margin-bottom:10px;padding:9px;border-radius:12px;background:var(--ember);color:#fff;}
.dx-med .dx-o{background:var(--peach);color:var(--ember-ink);box-shadow:none;border:2px solid rgba(180,86,31,.25);}
.dx-med .dx-c{font-family:var(--hand);font-weight:700;font-size:24px;line-height:1.1;}
.dx-sep{display:flex;align-items:center;gap:16px;margin:14px 0 -4px;font-family:var(--hand);font-weight:700;font-size:30px;line-height:1;color:var(--teal);}
.dx-sep::before,.dx-sep::after{content:"";flex:1;border-top:2px dashed rgba(8,80,85,.25);}
.dx-no{border:2px dashed rgba(8,80,85,.3);}
.dx-no .dx-k,.dx-no .dx-op{color:var(--muted);}
.dx-t.off .dx-o{background:transparent;border:3px dashed rgba(8,80,85,.35);color:var(--muted);box-shadow:none;}
.dx-t.off .dx-c{color:var(--muted);}
.dx-ok{background:var(--mint);}
.dx-t.on .dx-o{background:var(--pine);color:var(--ember);box-shadow:0 0 0 6px rgba(255,140,66,.35),0 18px 30px -16px rgba(8,80,85,.9);}
.dx-t.on .dx-c{color:var(--pine);}
@media (max-width:860px){.dx-r{grid-template-columns:minmax(0,1fr);gap:14px;padding:22px 16px 24px;} .dx-k{text-align:center;font-size:28px;}
  .dx-q{gap:4px;} .dx-o{width:76px;height:76px;padding:19px;} .dx-op{margin-top:18px;font-size:32px;} .dx-c{font-size:13.5px;}
  .dx-cross{margin:0 auto 8px;width:36px;height:36px;padding:8px;} .dx-med .dx-c{font-size:19px;} .dx-sep{font-size:25px;gap:10px;}}
.par-p{max-width:760px;margin:40px auto 0;text-align:center;font-family:var(--display);font-size:clamp(24px,2.6vw,32px);line-height:1.3;color:var(--pine);}
.par-p em{font-style:normal;color:var(--ember-ink);}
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
.room#etapes .stp{margin-top:44px;}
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
@media (max-width:900px){.ref{grid-template-columns:minmax(0,1fr);} .prg{grid-template-columns:minmax(0,1fr);}}
@media (max-width:560px){.ref-p{grid-template-columns:minmax(0,1fr);}}
.au{margin-top:72px;padding:clamp(28px,4.4vw,56px);border-radius:34px;background:var(--mint);}
.au-hd{text-align:center;}
.au-h3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.15;color:var(--ink);text-wrap:balance;}
.au-tb{margin-top:40px;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;}
.au-tb button{display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 6px;border:2px solid transparent;border-radius:18px;background:rgba(255,255,255,.55);font:inherit;font-weight:800;font-size:15px;color:var(--pine);cursor:pointer;}
.au-tb button span{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#fff;border:2px solid var(--ember);font-family:var(--display);font-weight:400;font-size:16px;color:var(--ember-ink);}
.au-tb button:hover{background:#fff;}
.au-tb button[aria-selected=true]{background:#fff;border-color:var(--ember);box-shadow:0 14px 24px -18px rgba(8,80,85,.7);}
.au-tb button[aria-selected=true] span{background:var(--ember);color:#2B1304;}
.au-tb button:focus-visible,.au-nv button:focus-visible{outline:3px solid var(--teal);outline-offset:2px;}
.au-pn{margin-top:14px;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:20px 36px;align-items:center;padding:clamp(24px,3.6vw,40px);border-radius:28px;background:#fff;box-shadow:0 26px 44px -32px rgba(8,80,85,.7);}
.au-pn[hidden]{display:none;}
.au-pd{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.au-pn h4{margin:6px 0 10px;font-family:var(--display);font-weight:400;font-size:clamp(26px,2.6vw,32px);line-height:1.15;color:var(--ink);text-wrap:balance;}
.au-pn p{margin:0;font-size:16px;line-height:1.6;color:var(--ink);}
.au-pn .au-pw{padding:20px 22px;border-radius:18px;background:var(--pine);font-weight:700;font-size:16px;line-height:1.5;color:#fff;}
.au-pw span{display:block;margin-bottom:3px;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember);}
.au-nv{margin-top:14px;display:flex;justify-content:space-between;gap:10px;}
.au-nv button{padding:10px 16px;border:0;border-radius:999px;background:transparent;font:inherit;font-weight:800;font-size:14.5px;color:var(--pine);cursor:pointer;}
.au-nv button:hover{background:rgba(255,255,255,.6);}
.au-g{margin-top:52px;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:48px;align-items:center;}
.au-fm{margin:14px auto 0;max-width:640px;text-align:center;font-size:14px;line-height:1.5;color:var(--muted);}
.au-f{margin:0;}
.au-f figcaption{margin-top:14px;text-align:center;font-size:13px;color:var(--muted);}
.au-d{padding:30px 32px 32px;border-radius:12px;background:#fff;box-shadow:0 34px 60px -32px rgba(8,80,85,.75);transform:rotate(1.2deg);}
.au-dh{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;padding-bottom:14px;margin-bottom:6px;border-bottom:4px double var(--pine);}
.au-o{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal);}
.au-dh b{font-family:var(--display);font-weight:400;font-size:32px;line-height:1.1;color:var(--ink);}
.au-b{font-family:var(--hand);font-weight:700;font-size:20px;color:var(--ember-ink);}
.au-v{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px;padding:12px 16px;border-radius:14px;background:var(--pine);color:#fff;}
.au-v b{font-family:var(--display);font-weight:400;font-size:30px;line-height:1;}
.au-v span{font-size:14px;color:var(--on-pine-soft);}
.au-v em{flex-basis:100%;font-style:normal;font-weight:800;font-size:15px;color:#FFCFA3;}
.au-bars{list-style:none;margin:0;padding:0;display:grid;gap:7px;}
.au-bars li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.9fr);gap:10px;align-items:center;font-size:13.5px;font-weight:700;line-height:1.25;color:var(--ink);}
.au-bt{height:10px;border-radius:10px;background:rgba(8,80,85,.08);overflow:hidden;}
.au-bt i{display:block;height:100%;border-radius:10px;}
.au-bars .ok i,.au-lg .ok::before{background:var(--teal);}
.au-bars .mid i,.au-lg .mid::before{background:#FFCFA3;}
.au-bars .ko i,.au-lg .ko::before{background:var(--ember);}
.au-lg{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12.5px;color:var(--muted);}
.au-lg li::before{content:"";display:inline-block;width:10px;height:10px;margin-right:6px;border-radius:3px;vertical-align:-1px;}
.au-e{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:6px 10px;padding:10px 12px;border-radius:12px;background:var(--peach);font-size:13.5px;line-height:1.35;color:var(--ink);}
.au-e b{grid-column:1 / -1;font-weight:800;}
.au-e i{display:block;font-style:normal;font-size:10.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ember-ink);}
.au-t{margin:16px 0 8px;font-family:var(--hand);font-weight:700;font-size:22px;line-height:1;color:var(--ember-ink);}
.au-x{list-style:none;margin:0;padding:0;display:grid;gap:5px;}
.au-x li{position:relative;padding-left:24px;font-size:14.5px;font-weight:700;line-height:1.35;color:var(--ink);}
.au-x li::before{position:absolute;left:0;top:1px;display:grid;place-items:center;width:16px;height:16px;border-radius:50%;font-size:11px;font-weight:800;line-height:1;}
.au-x.ok li::before{content:"✓";background:var(--mint);color:var(--teal);}
.au-p{list-style:none;margin:0;padding:0;display:grid;gap:7px;}
.au-p li{display:grid;grid-template-columns:24px minmax(0,1fr);gap:10px;align-items:center;font-size:14.5px;font-weight:700;line-height:1.3;color:var(--ink);}
.au-p li span{display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--pine);color:#fff;font-size:12px;font-weight:800;}
.au-a{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px;}
.au-a li{padding:7px 12px;border-radius:999px;background:var(--mint);font-weight:700;font-size:14px;color:var(--pine);}
.au-a li::before{content:"✓ ";color:var(--teal);}
.au-r{display:flex;flex-direction:column;gap:0;padding:32px;border-radius:26px;background:#fff;}
.au-rk{margin:0 0 12px;font-family:var(--display);font-size:24px;color:var(--pine);}
.au-rc{margin-top:22px;padding-top:20px;border-top:1.5px dashed var(--line);display:flex;flex-direction:column;gap:6px;align-items:flex-start;}
.au-rc b{font-family:var(--display);font-weight:400;font-size:32px;color:var(--ink);}
.au-rc > span{color:var(--muted);font-size:15px;margin-bottom:10px;}
.au-rc .btn{width:auto;}
@media (max-width:960px){.au-g{grid-template-columns:minmax(0,1fr);gap:40px;} .au-f{max-width:560px;margin:0 auto;} .au-r{max-width:560px;width:100%;margin:0 auto;}}
@media (max-width:860px){.au-pn{grid-template-columns:minmax(0,1fr);} .au-r{padding:24px 22px;}}
@media (max-width:560px){.au{padding:32px 16px 16px;border-radius:28px;} .au-d{transform:none;padding:24px 20px;}
  .au-bars li{grid-template-columns:minmax(0,1fr);gap:4px;}
  .au-dh{flex-direction:column;align-items:flex-start;gap:4px;} .au-dh b{font-size:28px;}
  .au-tb{gap:4px;} .au-tb button{padding:8px 2px;font-size:12.5px;border-radius:14px;} .au-tb button span{width:28px;height:28px;font-size:14px;}
  .au-nv button{padding:10px 8px;font-size:13.5px;}}
'''
main = main.replace(' :', '\u00a0:').replace(' ?', '\u00a0?').replace('« ', '«\u00a0').replace(' »', '\u00a0»')
main += AU_JS
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
open(OUT, 'w', encoding='utf-8').write(head + header + '\n' + main + tail)
print('ok', OUT)
