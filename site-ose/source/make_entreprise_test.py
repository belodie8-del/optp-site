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
def dx_row(cls, label, items, note=''):
    cells = []
    for i, (icon, txt, st) in enumerate(items):
        if i:
            cells.append('<span class="dx-op" aria-hidden="true">%s</span>' % ('+' if i == 1 else '='))
        cells.append('<div class="dx-t %s"><span class="dx-o">%s</span><span class="dx-c">%s</span></div>' % (st, IC[icon], txt))
    return '<div class="dx-r %s"><p class="dx-k">%s</p><div class="dx-q">%s</div>%s</div>' % (cls, label, ''.join(cells), note)
SYMPT = ('team', 'Tensions, départs, managers débordés', '')
# Élodie (16 Dec): « l'idée c'est de montrer qu'en entreprise on examine pas ». The three rows now share one column « L'examen »:
# the doctor examines, the company does not (the magnifier struck out), the audit managérial is the examination.
DX_HEAD = ('<div class="dx-h" aria-hidden="true"><span></span><div class="dx-hq"><span>Le symptôme</span><i></i>'
           '<span class="dx-he">L’examen</span><i></i><span>Le traitement</span></div></div>')
DIAG = ('<div class="dx">' + DX_HEAD +
        dx_row('dx-med', '<span class="dx-cross">%s</span>Chez le médecin' % CROSS,
               [('thermo', 'Vous êtes fatigué', ''), ('stetho', 'Il vous examine', 'ex'), ('rx', 'Le bon traitement', '')]) +
        dx_row('dx-no', 'Dans votre entreprise', [SYMPT, ('search', 'On n’examine pas', 'no'), ('dice', 'Une solution au hasard<span class="dx-s">Résultat à très court terme</span>', 'off')]) +
        dx_row('dx-ok', 'Avec l’audit managérial', [SYMPT, ('search', 'L’audit managérial', 'on'), ('rx', 'Un plan d’action adapté', '')]) +
        '</div>')

WP = open('/home/user/optp-site/deploy-winter-pack/index.html', encoding='utf-8').read()
_q = WP.index('id="qui"')
WP_ROUND = re.search(r'<img class="blob elodie" src="([^"]+)"', WP[_q:]).group(1)
_a = WP.index('id="avis"')
WP_WALL = WP[WP.index('<p class="sp-google big">', _a):WP.index('</section>', _a)]
WP_WALL = WP_WALL[:WP_WALL.rindex('</div>')]          # drop the closing div of its .wrap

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
    'Communiquer de manière claire et structurée', 'Animer des rituels managériaux', 'Gérer les fautes, les conflits et les erreurs'])]),
 ('Managers confirmés', [
  ('Naviguer vers l’excellence', '2 jours · 14 h', 'Managers avec plus de 6 mois d’expérience, après « Naviguer en toute confiance ».',
   ['Renforcer le leadership et l’influence managériale', 'Développer les compétences d’écoute active et de communication',
    'Optimiser l’impact des feedbacks', 'Gérer la motivation et l’engagement des équipes',
    'Perfectionner la gestion de crise et les situations conflictuelles'])]),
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

# groups with a single programme sit side by side (3 per row), a group with two takes the whole row
programmes = ('<div class="prg-w">' + ''.join('<div class="prg-g%s"><p class="prg-gt">%s</p><div class="prg">%s</div></div>'
                                              % (' one' if len(ps) == 1 else '', g, ''.join(prog_card(*p) for p in ps))
                                              for g, ps in PROGRAMMES) + '</div>')

# « Comment se déroule l’audit »: the steps as tabs (visuel 5, chosen by Élodie).
# Text from her document « Audit Managérial Entreprise » (déroulé J-15 to J+10, bloc 4, bloc 5), in her own words.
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
# The section that explains the audit, rebuilt after Élodie rejected the cards version (« non j'aime pas du tout »: visual and
# content). She asked for « tout »: bloc 2 (le problème), bloc 3 (les six domaines, plus simple), bloc 6 (ce que ce n'est pas)
# and bloc 7 (pourquoi moi) of her document « Audit Managérial Entreprise », in her words. Blocs 2 and 3 sit before the steps,
# 6 and 7 after them, in the order of her document. « Ce que vous recevez » stays out: she asked to remove it.
TEAL_ARCH = 'data:image/jpeg;base64,' + __import__('base64').b64encode(open('/home/user/optp-site/site-ose/images/elodie-arch-teal.jpg', 'rb').read()).decode()
PROBLEM = [('Parce que', ' vos meilleurs techniciens sont devenus managers, et que vous voyez bien que ce n’est pas le même métier.'),
           ('Parce que', ' les mêmes problèmes remontent jusqu’à vous, alors qu’ils devraient se régler un étage plus bas.'),
           ('Parce que', ' vous avez une équipe qui tourne et une autre qui s’effrite, avec les mêmes moyens et le même métier.'),
           ('Parce que', ' vous avez déjà payé une formation management dont il ne restait rien six mois après.'),
           ('Parce qu’on', ' vous parle d’engagement, de climat social et de marque employeur, et que personne ne vous dit par quoi commencer.')]
DOMAINS6 = [('Le rôle du manager', 'Comment vous nommez vos managers, ce que vous leur dites du poste, ce que vous leur donnez pour démarrer.'),
            ('La lecture d’équipe', 'Si vos managers adaptent leur façon de faire à chaque collaborateur, ou appliquent la même à tout le monde.'),
            ('La posture et l’autorité', 'Ce qui se passe quand une décision de manager est contestée, et qui tranche à la fin.'),
            ('Le courage et la communication', 'Si les sujets qui fâchent se traitent, ou se contournent jusqu’à vous.'),
            ('Le pilotage individuel', 'Objectifs, entretiens, délégation, et ce qui reste vraiment dans les agendas quand l’activité monte.'),
            ('Le collectif', 'Réunions, tensions, et la façon dont vos changements d’organisation sont portés devant les équipes.')]
NOT_THIS = [('Ce n’est pas', 'un audit social', 'Je ne regarde ni vos contrats, ni votre paie, ni vos obligations légales.'),
            ('Ce n’est pas', 'une enquête de satisfaction', 'Je ne vous rends pas un pourcentage de gens contents.'),
            ('Et ce n’est pas', 'un devis déguisé', 'Mon rapport vous dit ce qu’il faut travailler, pas ce qu’il faut m’acheter. Si vous voulez une proposition de formation derrière, vous me la demanderez. Si vous préférez traiter vos chantiers en interne, le plan d’action est à vous et vous en faites ce que vous voulez.')]
ME_STATS = [('+ de 10 ans', 'à manager des équipes'), ('66 managers', 'dans un réseau de 500 collaborateurs'), ('300', 'managers formés')]

# What the company has in hand at the end (Élodie: « Oui, en court »). Every line is taken from her six steps; the intro
# sentence is bloc 1 of her document, the title is the headline of her step 5.
RESULTS = ['Une photo manager par manager, pas une moyenne d’entreprise.',
           'L’écart entre ce qu’un manager pense faire et ce qu’il fait.',
           'Ce que vivent vos équipes, pas seulement ce qu’on en dit.',
           'Ce qui tient déjà chez vous, ce qui manque encore, et dans quel ordre traiter.',
           'Un plan d’action : chaque action a un responsable, une date et un indicateur.']

def problem_block():
    answer = ('<div class="xp-a"><div><span class="xp-al">À la fin de l’audit</span>'
              '<p class="xp-q">Vous savez que quelque chose coince dans votre management. Vous ne savez pas exactement quoi.</p>'
              '<p class="xp-r">Vous savez où agir en priorité.</p></div>'
              '<ul class="xp-m">' + ''.join('<li>%s<span>%s</span></li>' % (CHK, m) for m in RESULTS) + '</ul>'
              '<div class="xp-ab"><a class="btn rdvbtn" href="' + RDV + '" target="_blank" rel="noopener">Je veux faire le point ' + ARR + '</a>'
              '<p class="xp-nb">Aucune obligation de formation.</p></div></div>')
    return ('<div class="xp"><div class="xp-t"><h3>Je ne vais pas vous expliquer que le management est important.</h3>'
            '<p class="xp-k">Vous le savez déjà :</p></div><ul class="xp-l">' +
            ''.join('<li><b>%s</b>%s</li>' % (a, b) for a, b in PROBLEM) + '</ul></div>' + answer)

def domains_block():
    col = lambda cls, k, items, start: ('<div class="xd-c %s"><p class="xd-k">%s</p><ol class="xd-l">%s</ol></div>' % (cls, k, ''.join(
        '<li><span class="xd-n">%d</span><h4>%s</h4></li>' % (start + i, h) for i, (h, t) in enumerate(items))))
    return ('<div class="xd"><div class="ctr"><span class="hand">Six domaines</span><h3 class="au-h3">Ce que je viens regarder</h3></div>'
            '<div class="xd-g">' + col('xd-a', 'Ce que vous avez installé pour vos managers', DOMAINS6[:3], 1) +
            '<span class="xd-x" aria-hidden="true"><i>→</i></span>' + col('xd-b', 'Ce qu’ils en font au quotidien', DOMAINS6[3:], 4) + '</div></div>')

def notthis_block():
    return ('<div class="xn"><h3 class="au-h3">Ce que ce n’est pas</h3><ul class="xn-g">' +
            ''.join('<li><span class="xn-k">%s</span><p class="xn-s">%s</p><p>%s</p></li>' % (k, s_, t) for k, s_, t in NOT_THIS) + '</ul></div>')

# bloc 10 of her document (l'appel), closing the audit part
def call_block():
    return ('<div class="xc"><div><h3 class="au-h3">On commence par 30 minutes</h3>'
            '<p>Vous me racontez votre situation, je vous dis si un audit a du sens chez vous. Si ce n’est pas le cas, je vous le dis aussi.</p></div>'
            '<a class="btn rdvbtn" href="' + RDV + '" target="_blank" rel="noopener">Je réserve mon appel ' + ARR + '</a></div>')

def me_block():
    return ('<div class="w-me"><img class="w-round" src="' + WP_ROUND + '" alt="Élodie Boyer" width="640" height="640">'
            '<div><span class="hand">Pourquoi moi</span><h2 class="h2">J’ai dirigé avant de former.</h2>'
            '<p class="sub">Responsable d’agence, puis directrice de site chez Adecco, puis directrice adjointe d’un réseau de 500 collaborateurs et 66 managers, au comité de direction.</p>'
            '<div class="w-creds"><div><b>CNAM</b>Master en droit du travail</div><div><b>ESSEC</b>Certification management</div></div>'
            '<p class="w-big">Je ne viens pas vous expliquer le management avec un modèle. Je viens regarder ce qui se passe chez vous, et vous le dire franchement.</p></div></div>'
            '<ul class="w-stats">' + ''.join('<li><b>%s</b><span>%s</span></li>' % st for st in ME_STATS) + '</ul>')

# The six steps Élodie sent on 14 December, word for word (apostrophes made typographic). They replace the dated steps above,
# which stay only because make_audit_steps_visuals.py reads them. (label, headline, text)
AUDIT_STEPS6 = [
    ('Cadrage', 'Nous définissons ensemble les objectifs et les managers concernés.',
     'Avec la direction ou les RH, nous définissons les objectifs, le périmètre et les managers concernés, à partir de ce que vous vivez : tensions, départs, managers débordés. Vous me transmettez vos fiches de poste, vos trames d’entretien, vos comptes rendus de réunion et vos indicateurs des 12 derniers mois.'),
    ('Audit en ligne', 'Le profil de chacun de vos managers.',
     'Chaque manager remplit le questionnaire en ligne : style dominant, maturité, points de vigilance. Vous ne recevez pas une moyenne d’entreprise, mais une photo manager par manager.'),
    ('Observation', 'Un regard extérieur sur le travail de vos managers.',
     'J’observe vos managers en situation réelle, en réunion d’équipe et en entretien individuel, avec ma grille d’observation construite à partir des critères de management. C’est là qu’apparaît l’écart entre ce qu’un manager pense faire et ce qu’il fait.'),
    ('Entretiens', 'Ce que vivent vos équipes, pas seulement ce qu’on en dit.',
     'J’interroge quelques collaborateurs, 30 minutes chacun, sans restitution nominative. C’est ce qui rend le rapport incontestable : vos managers ne sont plus les seuls à décrire leur propre management.'),
    ('Rapport', 'Vous savez où agir en priorité.',
     'Le rapport croise les quatre sources : vos documents, les questionnaires, mon observation et les entretiens. Il montre ce qui répond aux critères de management, ce qui n’y répond pas encore, et dans quel ordre traiter.'),
    ('Plan d’action', 'Vous formez sur les vrais besoins de vos managers.',
     'Lors de la restitution, nous construisons ensemble le plan d’action : formation sur mesure, ateliers, outils. Chaque action a un responsable, une date et un indicateur, pour que vous puissiez mesurer ce qui a changé. Financement OPCO possible pour la formation.'),
]

# « Comment se déroule l’audit » as a camembert (asked by Élodie: « quelque chose de visuel comme un camembert »): six parts,
# one per step, clockwise from the top. Clicking a part (or the arrow keys, or « Étape précédente / suivante ») shows that step.
# a pictogram per step (24×24 line icons), drawn inside the camembert and on the step card
STEP_ICONS = [
    '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4M12 16h4M8 11h.01M8 16h.01"/>',
    '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    '<path d="M14 9a2 2 0 0 1-2 2H6l-4 4V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2z"/><path d="M18 9h2a2 2 0 0 1 2 2v11l-4-4h-6a2 2 0 0 1-2-2v-1"/>',
    '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M8 18v-2M12 18v-6M16 18v-4"/>',
    '<path d="m3 17 2 2 4-4M3 7l2 2 4-4M13 6h8M13 12h8M13 18h8"/>',
]
# STEP_ICONS stays: make_audit_camembert_variants.py and make_audit_steps_modern.py read it.
# Élodie (16 Dec): « trop light », then « on dit ce qu'on fait mais pas ce que ça apporte », then « dépouille c'est moche, je peux
# pas tout décortiquer, questionnaire c'est trop light : audit en ligne, observation pas bon non plus, réfléchis ».
# The thread is her own line from her document: « Je regarde ce qui est écrit, ce qui est dit, et ce qui se passe réellement »,
# and her « l'écart entre le déclaré et le constaté ». (what she does, what it brings)
STEP_DETAILS = [
    ('Vous me transmettez vos fiches de poste, vos trames d’entretien et vos comptes rendus de réunion.',
     'Je sais ce qui est écrit chez vous avant de voir ce qui se passe réellement.'),
    ('Chaque manager passe l’audit en ligne : style dominant, maturité, points de vigilance.',
     'Vous voyez comment chacun se voit manager : une photo manager par manager, pas une moyenne d’entreprise.'),
    ('Je regarde ce qui se passe réellement, en réunion d’équipe et en entretien individuel, avec ma grille d’observation.',
     'L’écart entre le déclaré et le constaté : ce qu’un manager pense faire, et ce qu’il fait.'),
    ('J’interroge quelques collaborateurs, 30 minutes chacun, sans restitution nominative.',
     'Un rapport incontestable : vos managers ne sont plus les seuls à décrire leur management.'),
    ('Il croise ce qui est écrit, ce qui est dit et ce qui se passe réellement.',
     'Ce qui tient déjà chez vous, ce qui manque encore, et dans quel ordre traiter.'),
    ('Construit ensemble lors de la restitution : chaque action a un responsable, une date et un indicateur.',
     'Vous mesurez ce qui a changé.'),
]

def audit_block():
    """Her 6 steps in three columns: 1, 2 → « Terrain » (3, 4) → 5, 6. « Terrain » is her word (her note: step 4 could
    merge into 3 « sous le titre Terrain »). Each card: label, her headline, what she does, what it brings."""
    def card(i, cls=''):
        k, h, t = AUDIT_STEPS6[i]
        return ('<div class="fl-c%s"><div class="fl-top"><span class="fl-i" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span>'
                '<span class="fl-k">%02d · %s</span></div><p class="fl-h">%s</p><p class="fl-f">%s</p>'
                '<p class="fl-a"><span aria-hidden="true">→</span>%s</p></div>'
                % (cls, STEP_ICONS[i], i + 1, k, h, STEP_DETAILS[i][0], STEP_DETAILS[i][1]))
    ar = '<span class="fl-ar" aria-hidden="true">→</span>'
    dn = '<span class="fl-ar fl-dn" aria-hidden="true">→</span>'
    return ('<span class="hand">L’audit, étape par étape</span><h2 class="h2">Comment se déroule l’audit</h2>'
            '<div class="fl"><div class="fl-col">' + card(0) + dn + card(1) + '</div>' + ar +
            '<div class="fl-ter"><span class="fl-tk">Terrain</span>' + card(2) + dn + card(3) + '</div>' + ar +
            '<div class="fl-col">' + card(4) + dn + card(5, ' fl-end') + '</div></div>'
            '<div class="fl-no"><span class="fl-ni" aria-hidden="true">%s</span>'
            '<p>Un audit ne vous engage pas. <span class="mark">Aucune obligation de formation.</span></p></div>' % CHK)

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
       ('L’audit nous engage-t-il à suivre une formation ?', 'Non. ' + NOT_THIS[2][2]),
       ('Quelle différence entre l’audit managérial et l’audit offert du site ?', 'L’audit gratuit en ligne s’adresse à un manager et lui renvoie son style dominant. L’audit entreprise s’adresse à une direction et lui renvoie l’état de ses pratiques. Les deux ne se remplacent pas.')]

main = '''<main id="top">
<section class="fh ent-h"><div class="wrap">
  <div class="fh-t"><span class="hand">Entreprises · formation et accompagnement des managers</span>
    <h1>Vos managers ont été promus pour leur expertise. <span class="mark">Je les forme à manager.</span></h1>
    <p class="fh-sub">Audit managérial, formations sur mesure et outils, construits à partir de vos situations réelles.</p>
    <p class="lede">Je travaille avec vos managers sur ce qu’ils vivent vraiment : leur posture, leurs rituels, leurs entretiens, leurs tensions d’équipe. Pour qu’ils repartent avec une méthode qu’ils appliquent dès le lendemain.</p>
    <div class="ctas"><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a><a class="btn ghost2" href="#programmes">Voir les programmes</a></div></div>
  <div class="fh-v"><div class="arch"><img src="''' + arch + '''" alt="Élodie Boyer" width="420" height="540"></div>
    <div class="fh-st"><b>12</b>participants max</div><div class="fh-st s2"><b>5</b>programmes</div></div>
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
      <ul><li>Audit en ligne, observation, entretiens et rapport</li><li>Un plan d’action concret</li><li>Aucune obligation de formation</li></ul>
      <div class="w3-f"><b>Sur devis</b><a href="#audit">Découvrir l’audit ''' + ARR + '''</a></div></li>
    <li class="w3-c"><span class="w3-n">2</span><span class="w3-v">Former</span>
      <h3>Les formations sur mesure</h3>
      <p class="w3-w">Pour donner à vos managers une méthode qu’ils appliquent dès le lendemain.</p>
      <ul><li>5 programmes, d’une demi-journée à 3 jours</li><li>Sur site, à distance ou hybride</li></ul>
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
  <p class="par-p">Sans diagnostic, une solution traite les symptômes. <em>Avec, elle traite la cause.</em></p>
  ''' + problem_block() + '''
</div></section>
<section class="room mint w-band" id="audit-etapes"><div class="wrap">''' + audit_block() + '''</div></section>
<section class="room peach w-band" id="audit-moi"><div class="wrap">''' + me_block() + call_block() + '''</div></section>

<section class="room peach" id="programmes"><div class="wrap">
  <div class="ctr"><span class="hand">Formations sur mesure</span><h2 class="h2">Des programmes construits pour vos managers</h2>
    <p class="sub">Chaque programme part de vos situations réelles. Voici ceux que j’anime déjà, à adapter à votre contexte.</p></div>
  ''' + programmes + '''
  <ul class="prg-i"><li>Sur site, à distance ou hybride</li><li>12 participants maximum</li><li>Apports, mises en situation, jeux de rôles</li><li>Évaluation par QCM</li><li>Financement OPCO possible</li><li>Analyse des besoins pour les personnes en situation de handicap</li></ul>
</div></section>

<section class="room" id="etapes"><div class="wrap">
  <div class="ctr"><span class="hand">Les étapes</span><h2 class="h2">Comment se passe une formation ?</h2></div>
  ''' + steps(STEPS) + '''
  <div class="ctarow center"><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a></div>
</div></section>

<section class="room peach" id="avis"><div class="wrap"><span class="hand">Ils en parlent mieux que moi</span><h2 class="h2">Ce qu’en disent les managers formés</h2>''' + WP_WALL + '''</div></section>

<section class="room" id="faq"><div class="wrap fqw">
  <div><span class="hand">FAQ</span><h2 class="h2">Vos questions</h2>
    <p class="sub">Une autre question ? Parlons-en directement :</p><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a></div>
  <div class="faq">''' + ''.join('<details class="fq"><summary>%s</summary><div class="fq-a"><p>%s</p></div></details>' % qa for qa in FAQ) + '''</div>
</div></section>

<section class="room mint" id="contact-ent"><div class="wrap ent-cta">
  <span class="hand">Et maintenant ?</span><h2 class="h2">Parlons de vos managers.</h2>
  <p class="sub">30 minutes pour comprendre votre situation et voir ensemble par où commencer : l’audit, une formation ou les outils.</p>
  <div class="ctas"><a class="btn rdvbtn" href="''' + RDV + '''" target="_blank" rel="noopener">Réserver un échange ''' + ARR + '''</a><a class="btn soft" href="''' + CONTACT + '''">Demander un devis</a></div>
  <div class="w-sig"><i>Élodie</i></div>
</div></section>
'''

CSS = '''
/* entreprises (test) */
/* blocks of the Winter Pack site (winterpack.oseprendretaplace.fr), prefixed w- */
#top .ctr{text-align:left;align-items:flex-start;} #top .ctr .h2,#top .ctr .sub{margin-inline:0;}
#top .ent-cta{text-align:left;align-items:flex-start;} #top .ent-cta .ctas{justify-content:flex-start;}
#top .stp + .ctarow,#etapes .ctarow{justify-content:flex-start;}
main > .room.w-band{padding-block:clamp(64px,8vw,104px);}
/* « Comment se déroule l'audit »: the path 1 → Terrain (2, 3, 4) → 5 → 6 */
.fl{margin-top:44px;display:grid;grid-template-columns:minmax(0,1fr) 34px minmax(0,1fr) 34px minmax(0,1fr);align-items:center;gap:0 12px;}
.fl-c{display:flex;flex-direction:column;gap:10px;padding:22px 22px 20px;border-radius:24px;background:var(--paper);box-shadow:0 18px 40px -30px rgba(29,42,40,.45);}
.fl-top{display:flex;align-items:center;gap:12px;}
.fl-i{display:grid;place-items:center;flex:none;width:46px;height:46px;border-radius:50%;background:var(--mint);color:var(--teal);}
.fl-i svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.fl-k{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.fl-h{margin:0;font-family:var(--display);font-size:20px;line-height:1.22;color:var(--ink);text-wrap:balance;}
.fl-f{margin:0;padding-top:10px;border-top:1.5px dashed var(--line);font-size:14.5px;line-height:1.5;color:var(--muted);}
.fl-a{margin:2px 0 0;display:grid;grid-template-columns:18px minmax(0,1fr);gap:6px;padding:11px 13px;border-radius:14px;background:var(--peach);font-weight:800;font-size:14.5px;line-height:1.45;color:var(--pine);}
.fl-a span{color:var(--ember-ink);}
.fl-ar{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ember);color:#2B1304;font-weight:800;font-size:16px;line-height:1;}
.fl-dn{justify-self:center;align-self:center;transform:rotate(90deg);}
.fl-col{display:flex;flex-direction:column;align-items:stretch;gap:12px;} .fl-col .fl-dn,.fl-ter .fl-dn{align-self:center;}
.fl-ter{position:relative;display:flex;flex-direction:column;align-items:stretch;gap:12px;padding:34px 12px 12px;border:2.5px dashed rgba(8,80,85,.32);border-radius:30px;}
.fl-tk{position:absolute;top:-21px;left:22px;padding:0 12px;background:var(--mint);font-family:var(--hand);font-weight:700;font-size:34px;line-height:1.1;color:var(--teal);transform:rotate(-2deg);}
.fl-end{background:var(--pine);} .fl-end .fl-i{background:var(--ember);color:#2B1304;} .fl-end .fl-k{color:#FFCFA3;}
.fl-end .fl-h{color:#fff;} .fl-end .fl-f{border-color:rgba(255,255,255,.2);color:#D5EBEB;} .fl-end .fl-a{background:rgba(255,255,255,.1);color:#FFE1C8;} .fl-end .fl-a span{color:var(--ember);}
.fl-no{margin-top:36px;display:flex;align-items:center;gap:20px;padding:26px clamp(22px,3vw,36px);border-radius:26px;background:var(--paper);border:2px solid var(--ember);box-shadow:0 18px 40px -30px rgba(29,42,40,.45);}
.fl-ni{flex:none;width:52px;height:52px;} .fl-ni svg{width:52px;height:52px;} .fl-ni circle{fill:var(--ember);} .fl-ni path{fill:none;stroke:#2B1304;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.fl-no p{margin:0;min-width:0;font-family:var(--display);font-size:clamp(23px,2.6vw,32px);line-height:1.2;color:var(--pine);text-wrap:balance;}
@media (max-width:980px){.fl{grid-template-columns:minmax(0,1fr);gap:12px;max-width:620px;} .fl-no{max-width:620px;margin-top:28px;}
  .fl-ar{justify-self:center;transform:rotate(90deg);} .fl-ter{margin-top:14px;padding-top:36px;}}
@media (max-width:560px){.fl-no{align-items:flex-start;gap:14px;padding:20px 18px;} .fl-ni,.fl-ni svg{width:40px;height:40px;}
  .fl-c{padding:18px 16px 16px;} .fl-ter{padding:32px 10px 10px;} .fl-h{font-size:18.5px;} .fl-f,.fl-a{font-size:14px;}}
.w-me{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:56px;align-items:center;}
.w-round{display:block;width:100%;max-width:380px;height:auto;aspect-ratio:1/1;border-radius:50%;object-fit:cover;box-shadow:0 24px 50px -28px rgba(8,80,85,.45);}
.w-creds{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 10px;}
.w-creds div{padding:10px 18px;border-radius:999px;background:var(--paper);font-weight:700;font-size:14.5px;box-shadow:0 8px 20px -16px rgba(29,42,40,.5);}
.w-creds b{margin-right:6px;font-family:var(--display);font-weight:400;font-size:20px;color:var(--pine);}
.w-big{margin:22px 0 0;font-family:var(--hand);font-weight:700;font-size:clamp(28px,3vw,36px);line-height:1.15;color:var(--pine);transform:rotate(-1deg);}
.w-stats{list-style:none;margin:56px 0 0;padding:28px 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px 18px;border-top:1.5px dashed rgba(8,80,85,.16);border-bottom:1.5px dashed rgba(8,80,85,.16);}
.w-stats li{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;}
.w-stats li + li{border-left:1.5px dashed rgba(8,80,85,.16);}
.w-stats b{font-family:var(--display);font-weight:400;font-size:clamp(32px,4vw,50px);line-height:1;color:var(--pine);white-space:nowrap;}
.w-stats li:nth-child(odd) b{color:var(--ember-ink);}
.w-stats span{max-width:18ch;font-size:15.5px;font-weight:700;line-height:1.3;color:var(--muted);}
#audit-moi .xc{background:var(--paper);}
.w-sig{margin-top:28px;}
.w-sig i{display:inline-block;font-family:var(--hand);font-style:normal;font-weight:700;font-size:46px;line-height:1;color:var(--ember-ink);transform:rotate(-3deg);}
@media (max-width:860px){.w-me{grid-template-columns:minmax(0,1fr);}
  .w-round{max-width:280px;}}
@media (max-width:560px){.w-stats{grid-template-columns:minmax(0,1fr);gap:0;padding:8px 0;} .w-stats li{padding:16px 0;} .w-stats li + li{border-left:0;border-top:1.5px dashed rgba(8,80,85,.16);}
}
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
.dx{max-width:1000px;margin:44px auto 0;display:grid;gap:18px;}
.dx-r,.dx-h{display:grid;grid-template-columns:190px minmax(0,1fr);align-items:center;gap:20px;padding:26px 30px;border-radius:30px;}
.dx-h{padding-block:0;margin-bottom:-4px;}
.dx-k{margin:0;font-family:var(--hand);font-weight:700;font-size:32px;line-height:1.05;color:var(--teal);}
.dx-q,.dx-hq{display:grid;grid-template-columns:minmax(0,1fr) 40px minmax(0,1fr) 40px minmax(0,1fr);align-items:start;gap:10px;}
.dx-hq span{text-align:center;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);}
.dx-hq .dx-he{justify-self:center;padding:7px 16px;border-radius:999px;background:var(--ember);color:#2B1304;}
.dx-t{display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;}
.dx-o{position:relative;display:block;width:104px;height:104px;padding:26px;border-radius:50%;background:#fff;color:var(--teal);box-shadow:0 18px 30px -20px rgba(8,80,85,.7);}
.dx-o svg,.dx-cross svg{display:block;width:100%;height:100%;}
.dx-c{font-weight:800;font-size:16px;line-height:1.35;color:var(--ink);}
.dx-op{align-self:start;margin-top:30px;text-align:center;font-family:var(--display);font-size:46px;line-height:1;color:var(--ember-ink);}
.dx-med{border-radius:10px;border-top:10px solid var(--ember);background-color:#fff;background-image:repeating-linear-gradient(transparent 0 35px,rgba(8,80,85,.07) 35px 36px);
  box-shadow:0 26px 44px -28px rgba(8,80,85,.7);transform:rotate(-.6deg);}
.dx-med .dx-k{color:var(--ember-ink);}
.dx-cross{display:block;width:42px;height:42px;margin-bottom:10px;padding:9px;border-radius:12px;background:var(--ember);color:#fff;}
.dx-med .dx-o{background:var(--peach);color:var(--ember-ink);box-shadow:none;border:2px solid rgba(180,86,31,.25);}
.dx-med .dx-c{font-family:var(--hand);font-weight:700;font-size:24px;line-height:1.1;}
.dx-no{background:#fff;border:2px dashed rgba(180,86,31,.45);}
.dx-no .dx-k{color:var(--ember-ink);} .dx-no .dx-op{color:var(--muted);}
.dx-med .dx-t.ex .dx-o{background:#fff;border-color:var(--ember);box-shadow:0 0 0 6px rgba(255,140,66,.3);}
.dx-t.no .dx-o{background:var(--peach);border:3px dashed var(--ember);color:rgba(180,86,31,.55);box-shadow:none;}
.dx-t.no .dx-o::after{content:"";position:absolute;left:8px;right:8px;top:50%;height:6px;margin-top:-3px;border-radius:3px;background:var(--ember-ink);transform:rotate(-45deg);}
.dx-t.no .dx-c{font-family:var(--display);font-weight:400;font-size:21px;line-height:1.15;color:var(--ember-ink);}
.dx-t.off .dx-o{background:transparent;border:3px dashed rgba(8,80,85,.35);color:var(--muted);box-shadow:none;}
.dx-t.off .dx-c{color:var(--muted);}
/* Élodie: « On n’examine pas = Une solution au hasard » in red, with « Résultat à très court terme » */
.dx-no .dx-t.no .dx-o{background:#FDECEA;border-color:#D2342A;color:rgba(210,52,42,.5);} .dx-no .dx-t.no .dx-o::after{background:#D2342A;}
.dx-no .dx-t.no .dx-c{color:#D2342A;}
.dx-no .dx-t.off .dx-o{background:#FDECEA;border-color:#D2342A;color:#D2342A;} .dx-no .dx-t.off .dx-c{color:#D2342A;}
.dx-no .dx-op:nth-of-type(2){color:#D2342A;}
.dx-s{display:block;margin-top:6px;padding-top:6px;border-top:1.5px dashed rgba(210,52,42,.4);font-weight:700;font-size:14.5px;line-height:1.3;}
.dx-ok{background:var(--mint);}
.dx-t.on .dx-o{background:var(--pine);color:var(--ember);box-shadow:0 0 0 6px rgba(255,140,66,.35),0 18px 30px -16px rgba(8,80,85,.9);}
.dx-t.on .dx-c{color:var(--pine);}
@media (max-width:860px){.dx-r{grid-template-columns:minmax(0,1fr);gap:14px;padding:22px 16px 24px;} .dx-k{text-align:center;font-size:28px;}
  .dx-h{grid-template-columns:minmax(0,1fr);gap:0;padding-inline:16px;} .dx-h > span{display:none;} .dx-hq span{font-size:10px;letter-spacing:.08em;} .dx-hq .dx-he{padding:5px 9px;}
  .dx-q,.dx-hq{gap:4px;grid-template-columns:minmax(0,1fr) 22px minmax(0,1fr) 22px minmax(0,1fr);} .dx-t.no .dx-c{font-size:16px;} .dx-o{width:76px;height:76px;padding:19px;} .dx-op{margin-top:18px;font-size:32px;} .dx-c{font-size:13.5px;}
  .dx-cross{margin:0 auto 8px;width:36px;height:36px;padding:8px;} .dx-med .dx-c{font-size:19px;}}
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
.prg-w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 22px;}
.prg-w .prg-g{grid-column:1 / -1;}
.prg-w .prg-g.one{grid-column:auto;display:flex;flex-direction:column;}
.prg-g.one .prg{flex:1;grid-template-columns:minmax(0,1fr);}
@media (max-width:1020px){.prg-w{grid-template-columns:minmax(0,1fr);}}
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
.au{margin-top:72px;padding:clamp(28px,4.4vw,56px);border-radius:34px;background:var(--peach);}
.au-hd{text-align:center;}
.au-h3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.15;color:var(--ink);text-wrap:balance;}
/* the audit steps: big numbers, one line each */
.au-no{margin-top:40px;display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:10px 40px;align-items:center;padding:clamp(24px,3.2vw,36px);border-radius:26px;background:var(--pine);}
.au-nt{margin:0;font-family:var(--display);font-size:clamp(26px,2.8vw,34px);line-height:1.15;color:#FFCFA3;text-wrap:balance;}
.au-no p:last-child{margin:0;font-size:17px;line-height:1.6;color:#fff;}
@media (max-width:760px){.au-no{grid-template-columns:minmax(0,1fr);}}
.xp-nb{margin:12px 0 0;font-weight:800;font-size:15px;color:var(--pine);}
.au-l{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:44px 36px;}
.au-l li{display:flex;flex-direction:column;gap:6px;padding-top:20px;border-top:2px solid rgba(180,86,31,.22);}
.au-n{margin-bottom:8px;font-family:var(--display);font-size:clamp(56px,6vw,78px);line-height:.9;letter-spacing:-.02em;color:var(--ember);}
.au-l li:last-child .au-n{color:var(--pine);}
.au-k{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.au-l h4{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(21px,2vw,25px);line-height:1.2;color:var(--ink);text-wrap:balance;}
@media (max-width:860px){.au-l{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media (max-width:560px){.au{padding:36px 20px 20px;border-radius:28px;} .au-l{grid-template-columns:minmax(0,1fr);gap:0;margin-top:28px;}
  .au-l li{display:grid;grid-template-columns:62px minmax(0,1fr);column-gap:14px;row-gap:4px;padding:18px 0;}
  .au-n{grid-row:1 / 3;margin:0;font-size:50px;} .au-l h4{font-size:20px;}}
/* the section that explains the audit: le problème, six domaines, ce que ce n'est pas, pourquoi moi */
.xp{margin-top:80px;display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:28px 56px;align-items:start;padding:clamp(28px,4.4vw,56px);border-radius:34px;background:var(--pine);}
.xp-t h3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.15;color:#fff;text-wrap:balance;}
.xp-k{margin:16px 0 0;font-family:var(--hand);font-weight:700;font-size:34px;line-height:1.1;color:var(--ember);}
.xp-l{list-style:none;margin:0;padding:0;}
.xp-l li{padding:16px 0;border-top:1px solid rgba(255,255,255,.18);font-size:17.5px;line-height:1.5;color:var(--on-pine);}
.xp-l li:first-child{padding-top:4px;border-top:0;} .xp-l li:last-child{padding-bottom:0;}
.xp-l b{font-weight:800;color:var(--ember);}
.xd{margin-top:88px;}
.xd .ctr .sub{max-width:720px;margin-inline:auto;} .xd .sub b{color:var(--pine);}
.xd-g{margin-top:40px;display:grid;grid-template-columns:minmax(0,1fr) 56px minmax(0,1fr);gap:0 20px;}
.xd-k{margin:0;padding-bottom:10px;border-bottom:3px solid var(--ember);font-family:var(--hand);font-weight:700;font-size:26px;line-height:1.1;color:var(--ember-ink);}
.xd-b .xd-k{border-color:var(--teal);color:var(--teal);}
.xd-l{list-style:none;margin:0;padding:0;}
.xd-l li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;align-items:center;padding:18px 0;border-bottom:1px solid var(--line);}
.xd-n{font-family:var(--display);font-size:46px;line-height:.9;color:var(--ember);}
.xd-b .xd-n{color:var(--teal);}
.xd-l h4{margin:0;font-family:var(--display);font-weight:400;font-size:21px;line-height:1.2;color:var(--ink);}
.xd-l p{margin:0;font-size:15.5px;line-height:1.5;color:var(--muted);}
.xd-x{display:grid;place-items:center;background:linear-gradient(var(--line) 55%,transparent 0) center/2px 12px repeat-y;}
.xd-x i{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:var(--pine);color:#fff;font-style:normal;font-size:22px;font-weight:800;}
.xn{margin-top:88px;padding:clamp(28px,4.4vw,56px);border-radius:34px;background:var(--peach);}
.xn .au-h3{text-align:center;}
.xn-g{list-style:none;margin:32px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 36px;}
.xn-g li{padding-top:20px;border-top:2px solid var(--peach2);}
.xn-k{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.xn-s{margin:6px 0 10px;font-family:var(--display);font-size:clamp(22px,2.2vw,27px);line-height:1.25;color:var(--ink);text-decoration:line-through;text-decoration-color:var(--ember);text-decoration-thickness:3px;}
.xn-g p:not(.xn-s){margin:0;font-size:15.5px;line-height:1.6;color:var(--ink);}
.xm{margin-top:88px;display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:56px;align-items:center;}
.xm-v img{display:block;width:100%;height:auto;border-radius:999px 999px 28px 28px;}
.xm-t .au-h3{margin:0 0 18px;}
.xm-t > p{margin:0 0 12px;font-size:16.5px;line-height:1.6;color:var(--ink);}
.xm-s{list-style:none;margin:22px 0 12px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;}
.xm-s li{padding:16px 18px;border-radius:18px;background:var(--mint);}
.xm-s b{display:block;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.1;color:var(--pine);}
.xm-s span{display:block;margin-top:4px;font-size:13.5px;line-height:1.4;color:var(--muted);}
.xm-t > .xm-c{font-size:14.5px;color:var(--muted);}
.xm-q{margin:22px 0 0;padding:20px 24px;border-left:4px solid var(--ember);border-radius:0 18px 18px 0;background:var(--peach);font-family:var(--display);font-size:20px;line-height:1.4;color:var(--pine);}
.xp-a{margin-top:36px;display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);grid-template-areas:'t l' 'b l';gap:0 48px;align-items:center;padding:clamp(26px,3.8vw,44px);border-radius:34px;background:#fff;border:2px solid var(--line);box-shadow:0 26px 44px -32px rgba(8,80,85,.45);}
.xp-a > div:first-child{grid-area:t;align-self:end;} .xp-m{grid-area:l;} .xp-ab{grid-area:b;align-self:start;padding-top:22px;}
.xp-al{font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--ember-ink);}
.xp-q{margin:8px 0 10px;font-size:17px;line-height:1.5;color:var(--muted);}
.xp-r{margin:0;font-family:var(--display);font-size:clamp(28px,3vw,38px);line-height:1.12;color:var(--pine);text-wrap:balance;}
.xp-m{list-style:none;margin:0;padding:0;display:grid;gap:14px;}
.xp-m li{display:grid;grid-template-columns:24px minmax(0,1fr);gap:12px;align-items:start;font-weight:700;font-size:16.5px;line-height:1.45;color:var(--ink);}
.xp-m li + li{padding-top:14px;border-top:1px solid var(--line);}
.xp-m svg{width:24px;height:24px;margin-top:1px;} .xp-m circle{fill:var(--teal);} .xp-m path{fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;}
.xd-p{max-width:760px;margin:12px auto 0;font-family:var(--display);font-size:clamp(21px,2vw,25px);line-height:1.3;color:var(--pine);text-wrap:balance;}
.xc{margin-top:72px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px 40px;padding:clamp(26px,3.6vw,44px);border-radius:34px;background:var(--mint);}
.xc > div{flex:1 1 380px;min-width:0;}
.xc p{margin:10px 0 0;max-width:54ch;font-size:17px;line-height:1.55;color:var(--ink);}
@media (max-width:900px){.xp{grid-template-columns:minmax(0,1fr);} .xp-a{grid-template-columns:minmax(0,1fr);grid-template-areas:'t' 'l' 'b';gap:20px 0;} .xp-ab{padding-top:0;} .xd-g{grid-template-columns:minmax(0,1fr);} .xd-x{padding:20px 0;background:none;} .xd-x i{transform:rotate(90deg);}
  .xn-g{grid-template-columns:minmax(0,1fr);} .xm{grid-template-columns:minmax(0,1fr);gap:28px;} .xm-v{max-width:260px;margin-inline:auto;}}
@media (max-width:560px){.xp,.xd,.xn,.xm,.xc{margin-top:64px;} .xp-a{margin-top:24px;padding:26px 20px;border-radius:28px;} .xc{padding:30px 20px;border-radius:28px;} .xp,.xn{padding:30px 20px;border-radius:28px;} .xp-l li{font-size:16.5px;} .xd-n{font-size:38px;} .xd-l li{grid-template-columns:36px minmax(0,1fr);}
  .xm-s{grid-template-columns:minmax(0,1fr);} .xm-s li{display:flex;align-items:baseline;gap:10px;} .xm-s b{flex:none;font-size:22px;white-space:nowrap;} .xm-s span{margin:0;} .xm-q{font-size:18px;padding:18px 20px;}}
'''
main = main.replace(' :', '\u00a0:').replace(' ?', '\u00a0?').replace('« ', '«\u00a0').replace(' »', '\u00a0»')
i = head.rindex('</style>')
head = head[:i] + CSS + head[i:]
open(OUT, 'w', encoding='utf-8').write(head + header + '\n' + main + tail)
print('ok', OUT)
