"""Render Bentul's public notices. Only the imprint receives the postal address."""
from html import escape
from pathlib import Path
import os

root = Path('public')
address = os.environ['IMPRINT_POSTAL_ADDRESS'].strip()
if len(address.splitlines()) < 2:
    raise SystemExit('Missing postal address')

css = '''
*{box-sizing:border-box}html{color-scheme:dark;background:#101012;color:#f6f5fb;font:17px/1.65 system-ui,-apple-system,sans-serif;scroll-padding-top:2rem}
body{max-width:49rem;margin:auto;padding:0 clamp(20px,5vw,56px) 48px;overflow-wrap:anywhere}
a{color:#c6a9ff;text-underline-offset:4px}a:hover{color:white}a:focus-visible{outline:2px solid currentColor;outline-offset:4px}
header,nav,footer,.brand{display:flex;align-items:center;gap:12px;flex-wrap:wrap}header,footer{justify-content:space-between;font-size:.9rem;padding:24px 0;border-bottom:1px solid #36343e}nav{gap:20px}
.brand{font-weight:730;font-size:1.28rem;letter-spacing:-.04em;color:white;text-decoration:none}.brand svg{background:radial-gradient(#6025cf,#100631 74%);border-radius:11px;width:40px;height:40px}
h1,h2{line-height:1.13;letter-spacing:-.045em;text-wrap:balance}h1{font-size:clamp(2rem,7vw,3.8rem);margin:54px 0 12px}h2{font-size:1.4rem;margin:36px 0 8px}p{margin:0 0 16px;color:#d4d1de}small{color:#b4adbf}address{font-style:normal;padding:5px 0 5px 20px;border-left:3px solid #b899fd;font-size:1.15rem;margin:22px 0}footer,section{margin-top:48px;border-top:1px solid #36343e;border-bottom:none}strong{color:#fff}
'''
brand = '''<a class="brand" href="https://github.com/getbentul/Bentul"><svg viewBox="0 0 40 40" aria-hidden="true"><g transform="translate(11 10) skewX(-5)" fill="white"><rect width="10" height="20" rx="2"/><rect x="12" width="9" height="10" rx="2"/><rect x="12" y="12" width="9" height="8" rx="2"/></g></svg>Bentul</a>'''
nav = '<nav><a href="/Bentul/impressum/">Impressum</a><a href="/Bentul/datenschutz/">Datenschutz</a></nav>'

def page(slug, title, body):
    out = root / slug
    out.mkdir(parents=True, exist_ok=True)
    html = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, noarchive"><meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{title} · Bentul</title><style>{css}</style></head>
<body><header>{brand}{nav}</header><main>{body}</main>
<footer><small>31. Dezember 2026</small><nav lang="en"><a href="/Bentul/impressum/">Legal notice</a><a href="/Bentul/datenschutz/#en">Privacy</a></nav></footer></body></html>'''
    if slug != 'impressum' and escape(address.splitlines()[0]) in html:
        raise SystemExit('Unexpected address outside imprint')
    (out / 'index.html').write_text(html, encoding='utf-8')

page('', 'Informationen', '''<h1>Bentul für Mac</h1><p>Informationen zur App, zum Download über GitHub und zum YouTube-Kanal.</p>
<h2><a href="impressum/">Impressum · Legal notice</a></h2>
<h2><a href="datenschutz/">Datenschutz · Privacy</a></h2>''')

page('impressum', 'Impressum · Legal notice', '''<h1>Impressum</h1><small lang="en">Legal notice</small>
<h2>Anbieter und Postanschrift</h2><p>Bentul ist ein unabhängiges, kostenloses macOS-Projekt. Die folgenden Angaben gelten für die App, diese Seiten, das GitHub-Projekt und den YouTube-Kanal @getbentul.</p>
<address><strong>Adrian Haase</strong><br>''' + '<br>'.join(escape(line) for line in address.splitlines()) + '''</address>
<h2>Kontakt</h2><p>E-Mail / Email · <a href="mailto:getbentul@gmail.com">getbentul@gmail.com</a></p><p>Für Datenschutzanliegen kannst du per E-Mail oder Post Kontakt aufnehmen. Bitte nutze für sensible Informationen den Postweg. Für Fehlerberichte und Vorschläge gibt es <a href="https://github.com/getbentul/Bentul/issues/new/choose">GitHub Issues</a>. Die Beiträge sind öffentlich. Bitte teile dort keine persönlichen Daten.</p>
<section lang="en"><h2>Provider and contact</h2><p>Adrian Haase runs Bentul, its GitHub project, these pages and the @getbentul YouTube channel. Use email or post for privacy requests. Please send sensitive information by post. GitHub Issues is for public feedback only.</p></section>''')

page('datenschutz', 'Datenschutz · Privacy', '''<h1 id="de">Datenschutz</h1><a href="#en" lang="en">Read in English ↓</a>
<h2>Wer ist verantwortlich?</h2>
<p>Adrian Haase betreut Bentul. Für Fragen zum Datenschutz und zur Ausübung deiner Rechte erreichst du mich über die <a href="../impressum/">Kontaktdaten im Impressum</a>. Bitte nutze dafür keine öffentlichen Kommentare oder Issues.</p>
<h2>Was auf deinem Mac bleibt</h2>
<p>Bentul nutzt die macOS-Bedienungshilfen, um Fenster zu verschieben und ihre Größe zu ändern. Dazu verarbeitet die App lokal Informationen über laufende Apps, Fensterpositionen, Größen, Bildschirme und Spaces. Zum Wiederherstellen der Anordnung hält sie Layoutdaten im Arbeitsspeicher. Version 1.7.6 registriert vier feste Tastenkürzel bei macOS.</p>
<p>Die App zeichnet keinen eingegebenen Text auf und sendet mir weder Fensterdaten noch Nutzungsstatistiken. Für die App brauchst du kein Konto. Die Berechtigung lässt sich unter Systemeinstellungen → Datenschutz &amp; Sicherheit → Bedienungshilfen entziehen.</p>
<h3>Bentul 1.7.7 Beta 1 (Build 69)</h3>
<p>Deine Tastenkürzel, den Fensterabstand, das Erscheinungsbild und die Akzentfarbe speichert Bentul auf deinem Mac, bis du die Einstellungen änderst oder löschst. Sie können nach dem Entfernen der App erhalten bleiben.</p>
<p>Nur wenn du fn als Teil eines Kürzels wählst, prüft Bentul systemweit beim Drücken und Loslassen von Tasten lokal die Tastencodes und Zusatztasten. Die App speichert oder überträgt keine Tastaturereignisse als Eingabeprotokoll. Wähle eine Kombination ohne fn, um diesen Filter abzuschalten.</p>
<p>Bei geöffnetem Menü erkennt Bentul Mausklicks außerhalb des Menüs, um es zu schließen. Zum Verschieben von Vollbildfenstern kann Bentul Mission Control öffnen und Mausbewegungen und Klicks simulieren. Status- und Fehlermeldungen, etwa zum Monitorwechsel, können im lokalen Systemprotokoll stehen. macOS verwaltet dessen Speicherdauer. Bentul sendet mir diese Meldungen nicht und sucht in diesem Build nicht automatisch nach Updates.</p>
<h2>Diese Seiten und Downloads</h2>
<p>Diese Seiten liegen auf GitHub Pages. Beim Abruf erhält GitHub Verbindungsdaten wie IP-Adresse und angeforderte Seite. GitHub speichert IP-Adressen zur Sicherheit. Die Seiten selbst setzen keine Analyse-Cookies und laden keine externen Schriften oder Videos. Downloads und das Repository liegen ebenfalls bei GitHub.</p>
<h2>Feedback und YouTube</h2>
<p>Links öffnen die jeweilige Plattform. Bentul fügt keine Diagnosedaten an und verschickt keine Meldung. Bei GitHub Issues und YouTube-Kommentaren sind Profilname und Beitrag öffentlich. Bitte vermeide persönliche Angaben, Screenshots und Protokolle. Ich nutze die Beiträge zur Fehlerbehebung, zur Beantwortung von Fragen und zur Moderation. Für den Kanal stellt YouTube auch zusammengefasste Nutzungsstatistiken bereit.</p>
<p>GitHub und Google verarbeiten unter anderem Geräte-, Konto- und Nutzungsdaten in eigener Verantwortung. Daten können auch in den USA verarbeitet werden. Einzelheiten zu Speicherfristen, Empfängern und Übermittlungsgarantien wie Standardvertragsklauseln oder dem EU-US Data Privacy Framework findest du bei <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a> und <a href="https://policies.google.com/privacy?hl=de">Google</a>.</p>
<h2>Freiwillige Unterstützung</h2>
<p>Bentul ist kostenlos. Der externe Link zu <a href="https://buymeacoffee.com/getbentul" rel="noreferrer">Buy Me a Coffee</a> öffnet die Plattform im Browser. Erst beim Aufruf erhält sie Verbindungsdaten wie deine IP-Adresse. Das Projekt bindet kein Zahlungswidget ein. Zahlungen laufen über Stripe. Bentul selbst erhält keine Zahlungsdaten.</p>
<p>Bei einer Unterstützung kann ich je nach deinen Angaben Namen, E-Mail-Adresse, Nachricht, Betrag und Datum sehen. Öffentliche Nachrichten sind für andere sichtbar. Ich nutze die Angaben zur Zuordnung der Unterstützung und für Rückfragen (Art. 6 Abs. 1 lit. f DSGVO). Eigene Unterlagen bewahre ich bis zur Klärung des Vorgangs und, soweit vorgeschrieben, bis zum Ablauf gesetzlicher Aufbewahrungsfristen auf (Art. 6 Abs. 1 lit. c DSGVO). Eine Verarbeitung in den USA ist möglich. Weitere Informationen findest du bei <a href="https://buymeacoffee.com/privacy-policy">Buy Me a Coffee</a> und <a href="https://stripe.com/privacy">Stripe</a>.</p>
<h2>Zwecke und Speicherdauer</h2>
<p>Die Bereitstellung und Absicherung der Projektseiten, die Verbesserung von Bentul und die Bearbeitung freiwilliger Rückmeldungen stütze ich auf meine berechtigten Interessen an diesen Zwecken (Art. 6 Abs. 1 lit. f DSGVO). Bei Anfragen verarbeite ich deine Kontaktdaten und den Inhalt deiner Nachricht, um dir zu antworten (Art. 6 Abs. 1 lit. f DSGVO). E-Mails werden über Google Gmail verarbeitet. Bei gesetzlichen Auskunfts- und Nachweispflichten gilt Art. 6 Abs. 1 lit. c DSGVO.</p>
<p>Ich bewahre eigene Korrespondenz nur so lange auf, wie sie für die Bearbeitung, gesetzliche Pflichten oder die Klärung von Ansprüchen nötig ist. Öffentliche Beiträge können nach Abschluss eines Vorgangs als Projektdokumentation sichtbar bleiben, solange sie für die Nachvollziehbarkeit von Fehlern oder Änderungen erforderlich sind. Die Plattformen bestimmen die Dauer ihrer eigenen Speicherung. Feedback ist freiwillig. Es gibt keine automatisierten Entscheidungen über dich.</p>
<h2>Deine Rechte</h2>
<p>Du kannst nach Maßgabe der DSGVO Auskunft, Berichtigung, Löschung, Einschränkung und Datenübertragbarkeit verlangen. <strong>Bei einer Verarbeitung aufgrund berechtigter Interessen kannst du aus Gründen deiner besonderen Situation widersprechen.</strong> Du kannst dich bei einer Datenschutzaufsicht beschweren, zum Beispiel bei der <a href="https://www.datenschutz-berlin.de/buergerinnen-und-buerger/beschwerde/einreichen-einer-beschwerde">Berliner Beauftragten für Datenschutz und Informationsfreiheit</a>.</p>
<section lang="en"><h1 id="en">Privacy</h1><a href="#de" lang="de">Auf Deutsch lesen ↑</a>
<h2>Controller and contact</h2><p>Adrian Haase runs Bentul. Please use the <a href="../impressum/">contact details in the legal notice</a> for private questions or requests about your rights.</p>
<h2>On your Mac</h2><p>Bentul uses macOS Accessibility to move and resize windows. It processes information about apps, window geometry, displays and Spaces locally. Layouts are held in memory for restoration. Version 1.7.6 registers four fixed keyboard shortcuts with macOS. It does not record typed text or send me window data or usage analytics. No account is needed. You can revoke access under System Settings → Privacy &amp; Security → Accessibility.</p>
<h3>Bentul 1.7.7 Beta 1 (Build 69)</h3>
<p>Bentul stores your shortcut, window spacing, appearance and accent color on your Mac until you change or delete these preferences. They may remain after you remove the app.</p>
<p>Only if you select fn as part of a shortcut does Bentul check system-wide key codes and modifiers locally on key presses and releases. It does not record or transmit a keystroke log. Choose a shortcut without fn to turn this filter off.</p>
<p>While the menu is open, Bentul detects outside clicks to close it. To move full-screen windows, it may open Mission Control and simulate mouse movements and clicks. Status and error messages about actions such as display transfers may appear in the local system log. macOS controls log retention. Bentul does not send me those messages or check for updates automatically in this build.</p>
<h2>GitHub and YouTube</h2><p>GitHub hosts these pages, the repository and downloads. It receives connection data such as your IP address and the requested page, and logs IP addresses for security. These pages use no analytics cookies, embedded videos or external fonts. Links take you to the relevant platform. Bentul does not submit reports or attach diagnostics.</p>
<p>Your username and posts on GitHub Issues and YouTube are public. Please leave out personal details, screenshots and logs. I use feedback to fix problems, reply to questions and moderate discussions. YouTube also provides aggregate channel statistics.</p>
<p>GitHub and Google independently process device, account and usage data, including in the US. See the privacy notices of <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a> and <a href="https://policies.google.com/privacy?hl=en">Google</a> for recipients, retention and transfer safeguards such as standard contractual clauses or the EU-US Data Privacy Framework.</p>
<h2>Optional support</h2>
<p>Bentul is free. The external <a href="https://buymeacoffee.com/getbentul" rel="noreferrer">Buy Me a Coffee</a> link opens in your browser. The platform receives connection data such as your IP address when you visit it. No payment widget is embedded. Stripe handles payments. The app receives no payment data.</p>
<p>If you contribute, I may see your name, email, message, amount and date depending on what you provide. Public messages are visible to others. I use these details to identify contributions and answer questions (Art. 6(1)(f) GDPR). I keep my records until the matter is resolved and, where required, until statutory retention periods expire (Art. 6(1)(c) GDPR). Processing may take place in the US. See the privacy notices of <a href="https://buymeacoffee.com/privacy-policy">Buy Me a Coffee</a> and <a href="https://stripe.com/privacy">Stripe</a>.</p>
<h2>Purposes and retention</h2><p>I rely on my legitimate interests in running and securing these pages, improving Bentul and handling voluntary feedback and correspondence (Art. 6(1)(f) GDPR). I use your contact details and message to respond. Google Gmail processes email correspondence. Legal obligations such as responding to data rights requests fall under Art. 6(1)(c) GDPR. I retain correspondence only as long as needed for a request, legal duties or claims. Public contributions can remain visible after an issue is closed for as long as needed to document bugs or changes. Platforms set their own retention periods. Feedback is optional. I make no automated decisions about you.</p>
<h2>Your rights</h2><p>Subject to the GDPR, you may request access, correction, erasure, restriction and portability. <strong>You may object to processing based on legitimate interests for reasons relating to your particular situation.</strong> You may complain to a supervisory authority such as the <a href="https://www.datenschutz-berlin.de/buergerinnen-und-buerger/beschwerde/einreichen-einer-beschwerde">Berlin data protection authority</a>.</p></section>''')
