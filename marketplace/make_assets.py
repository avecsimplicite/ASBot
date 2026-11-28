"""Génère les images de la fiche Zoom Marketplace d'ASBot (icône, couverture, captures, schéma).

Usage : python3 marketplace/make_assets.py   (depuis la racine du dépôt ; Playwright + Chromium requis)
Les captures utilisent des prénoms FICTIFS (aucun vrai membre) et un faux SDK Zoom.
"""
import pathlib, socket, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "marketplace"


def free_port():
    # Un port libre choisi par le système (un port fixe peut déjà servir à autre chose).
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


PORT = free_port()

ICON = """<html><body style="margin:0;background:transparent">
<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="112" fill="#2f6f5e"/>
  <path d="M96 150a46 46 0 0 1 46-46h228a46 46 0 0 1 46 46v156a46 46 0 0 1-46 46H236l-84 70v-70h-10a46 46 0 0 1-46-46z" fill="#fff"/>
  <text x="256" y="268" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="700" font-size="132" fill="#2f6f5e">AS</text>
</svg></body></html>"""

COVER = """<html><body style="margin:0">
<div style="width:1824px;height:176px;background:linear-gradient(90deg,#2f6f5e 0%,#3f8b75 55%,#5fb39b 100%);position:relative;overflow:hidden">
  <div style="position:absolute;right:120px;top:-60px;width:300px;height:300px;border-radius:50%;background:rgba(255,255,255,.08)"></div>
  <div style="position:absolute;right:420px;top:70px;width:180px;height:180px;border-radius:50%;background:rgba(255,255,255,.06)"></div>
</div></body></html>"""

DIAGRAM = """<html><body style="margin:0;background:#fff;font-family:DejaVu Sans,Arial,sans-serif">
<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
 <defs><marker id="a" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#333"/></marker></defs>
 <text x="800" y="60" text-anchor="middle" font-size="34" font-weight="700">ASBot — architecture</text>
 <rect x="60" y="140" width="440" height="560" rx="18" fill="#eef6f3" stroke="#2f6f5e" stroke-width="3"/>
 <text x="280" y="190" text-anchor="middle" font-size="26" font-weight="700">Zoom client (user device)</text>
 <rect x="100" y="230" width="360" height="200" rx="12" fill="#fff" stroke="#2f6f5e" stroke-width="2"/>
 <text x="280" y="270" text-anchor="middle" font-size="22" font-weight="700">ASBot panel (web view)</text>
 <text x="280" y="305" text-anchor="middle" font-size="18">index.html + app.js + style.css</text>
 <text x="280" y="335" text-anchor="middle" font-size="18">Zoom Apps SDK (appssdk.zoom.us)</text>
 <text x="280" y="365" text-anchor="middle" font-size="16" fill="#555">getUserContext · sendMessageToChat</text>
 <text x="280" y="390" text-anchor="middle" font-size="16" fill="#555">sendAppInvitationToAllParticipants · openUrl</text>
 <rect x="100" y="470" width="360" height="190" rx="12" fill="#fff" stroke="#999" stroke-width="2"/>
 <text x="280" y="510" text-anchor="middle" font-size="22" font-weight="700">Zoom meeting</text>
 <text x="280" y="545" text-anchor="middle" font-size="18">chat messages, app invitations</text>
 <text x="280" y="575" text-anchor="middle" font-size="18">(sent by Zoom on user click)</text>
 <text x="280" y="620" text-anchor="middle" font-size="16" fill="#555">display name / role stay on device</text>
 <line x1="280" y1="430" x2="280" y2="468" stroke="#333" stroke-width="3" marker-end="url(#a)"/>
 <rect x="620" y="230" width="460" height="300" rx="18" fill="#fff7ea" stroke="#d98a1a" stroke-width="3"/>
 <text x="850" y="280" text-anchor="middle" font-size="26" font-weight="700">Cloudflare Pages</text>
 <text x="850" y="315" text-anchor="middle" font-size="20">https://asbot.pages.dev</text>
 <text x="850" y="360" text-anchor="middle" font-size="18">static files (HTML, JS, CSS, messages.json)</text>
 <text x="850" y="395" text-anchor="middle" font-size="18">security headers (CSP, HSTS, nosniff, referrer)</text>
 <text x="850" y="440" text-anchor="middle" font-size="18">function /sheet : read-only CSV relay</text>
 <text x="850" y="485" text-anchor="middle" font-size="16" fill="#555">no database · no user data stored · no cookies</text>
 <line x1="460" y1="300" x2="616" y2="300" stroke="#333" stroke-width="3" marker-end="url(#a)"/>
 <text x="538" y="288" text-anchor="middle" font-size="15">HTTPS GET</text>
 <rect x="1200" y="280" width="340" height="200" rx="18" fill="#eef2ff" stroke="#3b5bdb" stroke-width="3"/>
 <text x="1370" y="330" text-anchor="middle" font-size="24" font-weight="700">Google Sheets</text>
 <text x="1370" y="370" text-anchor="middle" font-size="18">published CSV</text>
 <text x="1370" y="400" text-anchor="middle" font-size="18">(service roles,</text>
 <text x="1370" y="428" text-anchor="middle" font-size="18">first names only)</text>
 <line x1="1080" y1="440" x2="1196" y2="400" stroke="#333" stroke-width="3" marker-end="url(#a)"/>
 <text x="1140" y="455" text-anchor="middle" font-size="15">HTTPS GET</text>
 <rect x="620" y="600" width="460" height="150" rx="18" fill="#f6f6f6" stroke="#777" stroke-width="2"/>
 <text x="850" y="645" text-anchor="middle" font-size="22" font-weight="700">GitHub: avecsimplicite/ASBot</text>
 <text x="850" y="680" text-anchor="middle" font-size="18">source code; push to main →</text>
 <text x="850" y="710" text-anchor="middle" font-size="18">automatic Cloudflare Pages deploy</text>
 <line x1="850" y1="600" x2="850" y2="534" stroke="#333" stroke-width="3" marker-end="url(#a)"/>
 <text x="800" y="850" text-anchor="middle" font-size="18" fill="#444">No server-side storage of personal data. Zoom display name and role are used only in the panel to highlight the user's row.</text>
</svg></body></html>"""

FAKE_CSV = ("Titre du poste,Responsable,Adjoint ,Mentorat\n"
            "Accueil 1 (Host + Transfert),Hélène B.,,\n"
            "Accueil 2 (Accueil + Explication),Marc,,\n"
            "Animation Mercredi,Sophie,,\n"
            "Affichage + Timer 4 min + modération,Louis,,\n"
            "Accueil de Bienvenue,Julie,,\n")

MOCK_SDK = """window.zoomSdk = {
  config: () => Promise.resolve({ runningContext: 'inMeeting' }),
  getUserContext: () => Promise.resolve({ screenName: 'Hélène B.', role: 'host' }),
  sendMessageToChat: () => Promise.resolve({}),
  sendAppInvitationToAllParticipants: () => Promise.resolve({}),
  openUrl: () => Promise.resolve({}),
};"""


def shot_html(b, html, w, h, path, transparent=False):
    pg = b.new_page(viewport={"width": w, "height": h})
    pg.set_content(html)
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(path), omit_background=transparent)
    pg.close()
    print("wrote", path.relative_to(ROOT))


def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT / "public", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            shot_html(b, ICON, 512, 512, OUT / "icon-512.png", transparent=True)
            shot_html(b, COVER, 1824, 176, OUT / "cover-1824x176.png")
            shot_html(b, DIAGRAM, 1600, 900, OUT / "architecture.png")
            ctx = b.new_context(viewport={"width": 1200, "height": 780})
            pg = ctx.new_page()
            pg.route("https://appssdk.zoom.us/sdk.js",
                     lambda route, request: route.fulfill(status=200, content_type="text/javascript", body=MOCK_SDK))
            pg.route("**/sheet", lambda route, request: route.fulfill(status=200, content_type="text/csv", body=FAKE_CSV))
            pg.goto(f"http://127.0.0.1:{PORT}/")
            pg.wait_for_selector("#postes:not([hidden])")
            pg.wait_for_selector("#me:not([hidden])")
            pg.screenshot(path=str(OUT / "gallery-1-postes.png"))
            print("wrote marketplace/gallery-1-postes.png")
            pg.locator("#messages .btn").nth(1).click(); pg.wait_for_timeout(300)
            pg.locator("h2").first.scroll_into_view_if_needed(); pg.evaluate("window.scrollBy(0, -20)")
            pg.screenshot(path=str(OUT / "gallery-2-messages.png"))
            print("wrote marketplace/gallery-2-messages.png")
            pg.click("#share"); pg.wait_for_timeout(300)
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            pg.screenshot(path=str(OUT / "gallery-3-partager.png"))
            print("wrote marketplace/gallery-3-partager.png")
            b.close()
    finally:
        srv.terminate()


if __name__ == "__main__":
    main()
