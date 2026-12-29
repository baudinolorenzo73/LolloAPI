# LolloAPI 1.0.0 — by Lollo

PWA italiana per archiviare API pubbliche e progetti GitHub, con interfaccia cyberpunk e dati locali. Prima versione 29/12/2026.

## Avvio e pubblicazione
- Pubblica: seleziona lo ZIP in **Pubblica su GitHub**; repository consigliato `baudinolorenzo73/LolloAPI`. Attiva GitHub Pages dal branch principale, radice.
- URL previsto (non ancora pubblicato): https://baudinolorenzo73.github.io/LolloAPI/index.html.
- Android e Windows: apri in Chrome/Edge e usa Installa app/Aggiungi alla schermata Home, oppure il pulsante Installa PWA quando disponibile.
- Sviluppo Codex: estrai i file in D:\PROGETTI\LolloAPI, apri la cartella e avvia un server HTTP di sviluppo. Nessuna dipendenza runtime da installare. Non aprire index.html come semplice file locale.

## Funzioni
- 2.711 schede API importate da Public APIs (51 categorie) + 8 API selezionate outdoor e 17 repository preinseriti da valutare. Le descrizioni del catalogo originale sono in inglese. Alcune API potrebbero essere duplicate per documentazioni diverse.
- Ricerca per nome, descrizione, categoria, progetto e note; filtri per categoria, autenticazione, CORS e stato; ordinamento.
- Aggiunta manuale di API e repository pubblici (URL o owner/nome), ricerca GitHub e importazione fino a 100 repository pubblici di un utente. Per esempio cerca baudinolorenzo73 in modalità Repository di un utente. Nessuna azione modifica o cancella repository online.
- Preferiti, note, progetto/tag e stato; aggiornamento opzionale del catalogo da GitHub preservando le personalizzazioni.
- Aggiornamento metadati GitHub su richiesta: linguaggio, stelle, licenza, ultimo push, archiviazione. La selezione iniziale non implica che tutti i repository siano stati verificati.
- Test GET pubblico HTTPS su endpoint specificato esplicitamente dall'utente, non sul link generico alla documentazione; non invia credenziali. Il risultato HTTP non prova la correttezza semantica dell'API. CORS, rete e timeout possono impedire un test dal browser.
- Nome della variabile d'ambiente (es. METEO_API_KEY), mai il valore della chiave. Non inserire token o segreti nelle note o nell'URL. Le chiavi reali vanno conservate in un gestore di segreti o in un backend locale protetto.
- Backup JSON esportabile su Drive, importazione con fusione e precedenza delle note importate per lo stesso ID. Non sincronizza automaticamente dispositivi; i dati sono associati all'origine del sito e al profilo del browser. Esporta prima di cambiare URL, browser o cancellare i dati.
- Offline: interfaccia e catalogo di base in cache dopo la prima apertura online, raccolta e note in localStorage. Ricerca GitHub, aggiornamenti e test richiedono rete. Il catalogo aggiornato è conservato localmente se lo spazio lo consente. Nessun servizio cloud obbligatorio.

## Sorgenti e licenze
Catalogo: https://github.com/public-apis/public-apis (MIT, testo in data/PUBLIC-APIS-LICENSE.txt). I servizi elencati hanno condizioni proprie, non necessariamente gratuiti per uso commerciale. Auth, HTTPS e CORS sono dati dichiarati nel catalogo, non verifiche live.
I link ai repository sono riferimenti, non codice incorporato. Controllare licenze dei singoli moduli prima di riusarli. Logo Lollo fornito dall'utente.

## Test
`node tests/core.test.cjs` controlla parser, URL, ricerca, merge e catalogo. Il test di integrazione browser richiede Python, Playwright e Chromium; eseguire su un server HTTP con testa del progetto accessibile. 

Verifiche eseguite: 14 assert del core e test DOM con jsdom (ricerca, preferiti, note, aggiunta, ricerca GitHub simulata, salvataggio, gestione errore rete). Per ripetere il test DOM, installare jsdom in ambiente di sviluppo e usare `node tests/dom.test.cjs`. Chromium non disponibile nell'ambiente di preparazione: installazione PWA, riapertura offline reale, layout su Android e chiamate live restano da collaudare. Nessuna pubblicazione effettuata.
