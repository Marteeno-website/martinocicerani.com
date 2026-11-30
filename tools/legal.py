"""Testi legali di base (fase senza Partita IVA e senza vendita online).
Ultimo aggiornamento: vedi UPDATED. Da rivedere quando partono i servizi a pagamento."""

UPDATED = {"it": "27 novembre 2026", "en": "27 November 2026"}

PRIVACY = {
"it": ("Informativa privacy", [
 ("Chi tratta i tuoi dati", ["Titolare del trattamento è Martino Cicerani, persona fisica. Per qualsiasi richiesta sui tuoi dati scrivi a <a href=\"mailto:{email}\">{email}</a>."]),
 ("Quali dati raccolgo e perché", [
   "<strong>Modulo contatti.</strong> Se mi scrivi raccolgo nome, email, messaggio, il motivo del contatto che selezioni e la lingua della pagina. Li uso solo per risponderti ed eventualmente proseguire la conversazione che hai avviato tu.",
   "<strong>Base giuridica:</strong> misure precontrattuali richieste da te (art. 6.1.b GDPR) quando chiedi informazioni su un servizio; legittimo interesse a rispondere (art. 6.1.f GDPR) negli altri casi, per esempio proposte di lavoro.",
   "<strong>Dati di navigazione.</strong> Il servizio di hosting registra in modo automatico dati tecnici (indirizzo IP, browser, pagine richieste) necessari al funzionamento e alla sicurezza del sito. Non li uso per profilarti.",
   "Non uso strumenti di analisi o di pubblicità, non vendo né cedo i tuoi dati e non prendo decisioni automatizzate su di te."]),
 ("Per quanto tempo", ["Conservo i messaggi ricevuti dal modulo per un massimo di 24 mesi, poi li cancello, salvo che la conversazione prosegua o tu mi chieda di cancellarli prima."]),
 ("Chi altro li vede", [
   "<strong>Netlify, Inc.</strong> (hosting del sito e gestione del modulo contatti), che agisce come responsabile del trattamento. Netlify ha sede negli Stati Uniti: il trasferimento avviene con le garanzie previste dagli artt. 44-49 GDPR (clausole contrattuali standard e/o EU-US Data Privacy Framework).",
   "<strong>Google</strong> (Gmail), dove ricevo la notifica del messaggio.",
   "Nessun altro, salvo obblighi di legge."]),
 ("Font e servizi esterni", ["I caratteri tipografici sono ospitati su questo sito: la visita non invia richieste a Google Fonts o ad altri servizi di terze parti. I link verso altri siti (GitHub, LinkedIn, demo dei progetti) portano a pagine con proprie informative."]),
 ("I tuoi diritti", ["Puoi chiedere in ogni momento accesso, rettifica, cancellazione, limitazione, portabilità dei tuoi dati e opporti al trattamento (artt. 15-22 GDPR), scrivendo a <a href=\"mailto:{email}\">{email}</a>. Rispondo entro 30 giorni. Hai anche diritto di presentare reclamo al Garante per la protezione dei dati personali (<a href=\"https://www.garanteprivacy.it\" rel=\"noopener\" target=\"_blank\">garanteprivacy.it</a>)."]),
 ("Minori", ["Il sito non è rivolto a minori di 14 anni e non raccoglie consapevolmente i loro dati."]),
]),
"en": ("Privacy notice", [
 ("Who processes your data", ["The data controller is Martino Cicerani, a private individual. For any request about your data write to <a href=\"mailto:{email}\">{email}</a>."]),
 ("What I collect and why", [
   "<strong>Contact form.</strong> If you write to me I collect your name, email, message, the reason for contact you select and the page language. I use them only to reply and, where relevant, to continue the conversation you started.",
   "<strong>Legal basis:</strong> pre-contractual steps at your request (Art. 6(1)(b) GDPR) when you ask about a service; legitimate interest in replying (Art. 6(1)(f) GDPR) in other cases, e.g. job opportunities.",
   "<strong>Browsing data.</strong> The hosting provider automatically logs technical data (IP address, browser, requested pages) needed to run and secure the site. I don't use it to profile you.",
   "I don't use analytics or advertising tools, I don't sell or share your data and I don't make automated decisions about you."]),
 ("How long", ["I keep messages received through the form for up to 24 months, then delete them, unless the conversation continues or you ask me to delete them sooner."]),
 ("Who else sees it", [
   "<strong>Netlify, Inc.</strong> (website hosting and contact form handling), acting as data processor. Netlify is based in the United States: transfers rely on the safeguards in Articles 44-49 GDPR (standard contractual clauses and/or the EU-US Data Privacy Framework).",
   "<strong>Google</strong> (Gmail), where I receive the message notification.",
   "No one else, unless required by law."]),
 ("Fonts and third-party services", ["Fonts are hosted on this site: visiting it sends no requests to Google Fonts or other third-party services. Links to other sites (GitHub, LinkedIn, project demos) lead to pages with their own privacy notices."]),
 ("Your rights", ["You can ask at any time for access, rectification, erasure, restriction or portability of your data, and object to processing (Articles 15-22 GDPR), by writing to <a href=\"mailto:{email}\">{email}</a>. I reply within 30 days. You also have the right to lodge a complaint with the Italian Data Protection Authority (<a href=\"https://www.garanteprivacy.it\" rel=\"noopener\" target=\"_blank\">garanteprivacy.it</a>) or your local authority."]),
 ("Children", ["This site is not aimed at children under 14 and does not knowingly collect their data."]),
]),
}

COOKIE = {
"it": ("Cookie policy", [
 ("In breve", ["Questo sito <strong>non usa cookie</strong> di profilazione, di analisi o di terze parti. Per questo non trovi un banner per il consenso: non c'è nulla da accettare o rifiutare."]),
 ("Cosa salva il sito nel tuo browser", [
   "Due dati tecnici nella memoria locale del browser (<code>localStorage</code>): la vista che scegli all'ingresso (cliente, recruiter o tutto), con la chiave <code>mc-view</code>, e il layout (one page o mappa), con la chiave <code>mc-layout</code>. Servono solo a non farti ripetere la scelta. Non contengono dati personali, non vengono inviati a nessun server e puoi cancellarli svuotando i dati del sito dal browser.",
   "È uno strumento tecnico strettamente necessario al servizio che chiedi: secondo l'art. 122 del Codice privacy e le Linee guida del Garante del 10 giugno 2021 non richiede consenso."]),
 ("Servizi esterni", ["I caratteri tipografici sono ospitati su questo sito. Il modulo contatti è gestito dall'hosting (Netlify) senza cookie di tracciamento. Se in futuro aggiungerò strumenti di analisi, aggiornerò questa pagina e chiederò il tuo consenso con un banner che permette di rifiutare con un clic."]),
 ("Contatti", ["Per domande: <a href=\"mailto:{email}\">{email}</a>. Vedi anche l'<a href=\"/privacy/\">informativa privacy</a>."]),
]),
"en": ("Cookie policy", [
 ("In short", ["This site <strong>uses no cookies</strong> for profiling, analytics or third parties. That's why there is no consent banner: there is nothing to accept or reject."]),
 ("What the site stores in your browser", [
   "Two technical items in the browser's local storage (<code>localStorage</code>): the view you pick on arrival (client, recruiter or everything), under the key <code>mc-view</code>, and the layout (one page or map), under the key <code>mc-layout</code>. They only spare you from choosing again. They hold no personal data, are never sent to any server, and you can delete them by clearing the site's data in your browser.",
   "It is a technical tool strictly necessary for the service you request, so under Art. 122 of the Italian Privacy Code and the Garante's guidelines of 10 June 2021 it needs no consent."]),
 ("External services", ["Fonts are hosted on this site. The contact form is handled by the host (Netlify) without tracking cookies. If I add analytics in the future, I will update this page and ask for your consent with a banner that lets you refuse in one click."]),
 ("Contact", ["Questions: <a href=\"mailto:{email}\">{email}</a>. See also the <a href=\"/en/privacy/\">privacy notice</a>."]),
]),
}
