"""Blog: the "Et toi, tu en es où dans ton management ?" box becomes the home page's audit card (both audit versions side
by side, the real report pages fanned out, the "100 % offert" sticker). The outer <div class="as"> stays, since
make_blog_sio.py cuts the Systeme.io blocks at it.
    python3 audit_blog.py blog-test.html            (in build_site.sh, after anim.py: images inline, then hosted by make_netlify)
    python3 audit_blog.py --block sio/blog-2.html   (Systeme.io block 2: hosted images, its own scoped styles)"""
import base64, re, sys

AUDIT = 'https://auditmanagerial.oseprendretaplace.fr/'
RAP = '/home/user/optp-site/site-ose/images/rapport/'
HOSTED = {'r-p2': 'a71fdef0e4da', 'r-p3': '0ab6365ff618', 'r-p1': '08976028fd28'}   # sha1-12 names on the Netlify site
SITE_IMG = 'https://oseprendretaplace-formation.netlify.app/img/%s.jpg'

def card(src):
    return ('<div class="as"><div class="aud3 bl-aud">\n'
            '  <div class="aud3-t"><span class="hand">Audit offert</span><h2 class="h2 aud-h">Et toi, tu en es où dans ton management ?</h2>\n'
            '    <p class="aud3-s">Des vraies questions, et un premier plan d’action. C’est offert.</p>\n'
            '    <div class="aud3-o">\n'
            '      <a class="ao ex" href="' + AUDIT + '"><span class="ao-k">⚡ Version express · 3 min</span><b>Mon profil en 3 minutes</b>'
            '<span class="ao-t">Ton <strong>style dominant</strong> et ton <strong>point de vigilance</strong>.</span><span class="ao-c">Commencer →</span></a>\n'
            '      <a class="ao co" href="' + AUDIT + '"><span class="ao-k">✦ Audit complet · 10 min</span><b>Mon analyse détaillée</b>'
            '<span class="ao-t">Radar de maturité et <strong>plan d’action sur 3 semaines</strong>.</span><span class="ao-c">Commencer →</span></a>\n'
            '    </div></div>\n'
            '  <div class="aud3-v">'
            '<img class="aud3-d d1" src="%s" alt="" width="520" height="684">'
            '<img class="aud3-d d2" src="%s" alt="" width="520" height="684">'
            '<img class="aud3-d d3" src="%s" alt="Exemple de rapport managérial : profil Le Coach" width="520" height="684">'
            '<span class="aud3-st"><b>100 %%</b>offert</span></div>\n'
            '</div></div>') % (src('r-p2'), src('r-p3'), src('r-p1'))

CSS = '''
/* blog: audit card, as on the home page */
{p}div.as{display:block;padding:0;border:0;border-radius:0;background:none;}
{p}.aud3{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:36px;align-items:center;background:var(--paper);border:2px solid var(--line);border-radius:34px;padding:clamp(28px,4vw,48px);box-shadow:0 30px 60px -40px rgba(8,80,85,.6);overflow:hidden;}
{p}.aud3 .aud-h{margin:6px 0 10px;font-size:clamp(28px,3.2vw,40px);max-width:22ch;}
{p}.as p.aud3-s{margin:0 0 22px;font-family:var(--body);font-size:16.5px;line-height:1.55;color:var(--muted);}
{p}.aud3-o{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;}
{p}.ao{display:flex;flex-direction:column;gap:6px;padding:18px 18px 16px;border-radius:24px;text-decoration:none;color:var(--ink);border-left:6px solid var(--ember);background:var(--peach);transition:transform .2s,box-shadow .2s;}
{p}.ao.co{border-left-color:var(--teal);background:var(--mint);}
{p}.ao:hover{transform:translateY(-4px);box-shadow:0 22px 36px -28px rgba(8,80,85,.7);}
{p}.ao:focus-visible{outline:3px solid var(--ember);outline-offset:4px;}
{p}.ao-k{font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--ember-ink);}
{p}.ao.co .ao-k{color:var(--teal);}
{p}.ao b{font-family:var(--display);font-weight:400;font-size:21px;line-height:1.15;color:var(--ink);}
{p}.ao-t{font-size:14.5px;line-height:1.45;color:var(--muted);}
{p}.ao-t strong{color:var(--ink);}
{p}.ao-c{margin-top:auto;padding-top:8px;font-weight:800;color:var(--ember-ink);}
{p}.ao.co .ao-c{color:var(--pine);}
{p}.aud3-v{position:relative;height:330px;}
{p}.aud3-d{position:absolute;width:62%;height:auto;border-radius:12px;border:5px solid #fff;box-shadow:0 24px 40px -24px rgba(8,80,85,.7);}
{p}.aud3-d.d1{left:0;top:30px;transform:rotate(-8deg);}
{p}.aud3-d.d2{right:0;top:22px;transform:rotate(7deg);}
{p}.aud3-d.d3{left:50%;top:0;transform:translateX(-50%) rotate(-1deg);z-index:2;}
{p}.aud3-st{position:absolute;z-index:3;right:-6px;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;width:96px;height:96px;border-radius:50%;background:var(--pine);color:#fff;font-weight:800;font-size:13px;transform:rotate(8deg);box-shadow:0 14px 24px -14px rgba(8,40,43,.8);}
{p}.aud3-st b{font-family:var(--display);font-weight:400;font-size:26px;line-height:1;color:var(--ember);white-space:nowrap;}
@media (max-width:900px){{p}.aud3{grid-template-columns:minmax(0,1fr);} {p}.aud3-v{order:-1;height:250px;max-width:340px;width:100%;margin:0 auto 18px;}}
@media (max-width:560px){{p}.aud3-o{grid-template-columns:minmax(0,1fr);} {p}.aud3-v{height:210px;max-width:280px;}}
@media (prefers-reduced-motion:reduce){{p}.ao{transition:none;}}
'''
OLD = re.compile(r'<div class="as"><p>Et toi, tu en es où dans ton management \?.*?</a></div>', re.S)

def _swap(s, new):
    s, n = OLD.subn(lambda m: new, s)
    assert n == 1, n
    return s

def page(s):
    """Built blog page: images inline, styles added to the page's own."""
    inline = lambda k: 'data:image/jpeg;base64,' + base64.b64encode(open(RAP + k + '.jpg', 'rb').read()).decode()
    s = _swap(s, card(inline))
    i = s.index('</style>')
    return s[:i] + CSS.replace('{p}', '') + s[i:]

def block(s):
    """Systeme.io block 2: hosted images, and styles scoped to .ose so block 1 does not need pasting again."""
    s = _swap(s, card(lambda k: SITE_IMG % HOSTED[k]))
    return s.replace('<div class="ose">', '<style>' + CSS.replace('{p}', '.ose ') + '</style>\n<div class="ose">', 1)

if __name__ == '__main__':
    args = sys.argv[1:]
    fn = block if args[0] == '--block' else page
    for path in args[1:] if args[0] == '--block' else args:
        s = fn(open(path, encoding='utf-8').read())
        open(path, 'w', encoding='utf-8').write(s)
        print('audit_blog ->', path)
