# LolloAPI 2.2.1 — by Lollo

PWA italiana per archiviare API pubbliche e progetti GitHub, con interfaccia cyberpunk e dati locali. Versione 2.2.1 del 01/01/2027.

## Avvio e pubblicazione
- Pubblica: seleziona lo ZIP in **Pubblica su GitHub**; repository consigliato `baudinolorenzo73/LolloAPI`. Attiva GitHub Pages dal branch principale, radice.
- URL previsto (non ancora pubblicato): https://baudinolorenzo73.github.io/LolloAPI/index.html.
- Android e Windows: apri in Chrome/Edge e usa Installa app/Aggiungi alla schermata Home, oppure il pulsante Installa PWA quando disponibile.
- Sviluppo Codex: estrai i file in D:\PROGETTI\LolloAPI, apri la cartella e avvia un server HTTP di sviluppo. Per il solo catalogo statico non servono dipendenze runtime. Non aprire index.html come semplice file locale.

## Avvio Windows con assistente e gestore repository
1. Estrai lo ZIP in una cartella, es. `D:\PROGETTI\LolloAPI`.
2. Installa Python 3.11+ (con Python Launcher) e Git for Windows, se assenti. Verifica nel terminale con `py -3 --version` e `git --version`.
3. Apri `CONFIGURA-IA-WINDOWS.bat`: rimuovi il simbolo # soltanto dalle righe da configurare e inserisci i valori. Il file rimane in %LOCALAPPDATA%/LolloAPI/open.env. È un file locale in chiaro; non condividerlo. Il programma legge anche il file %LOCALAPPDATA%/ScreenAI/open.env, se presente, e le variabili d'ambiente. Impostare nome esatto del modello abilitato alla visione. Non serve configurare tutti i provider.
4. Avvia `AVVIA-LOLLOAPI-WINDOWS.bat`: il browser si apre su http://127.0.0.1:8765/index.html. Lascia aperta la console.
5. Con Assistente IA, scegli Ollama locale, Gemini, Groq o OpenRouter; scrivi una domanda, allega fino a tre screenshot/foto JPEG, PNG o WebP. Le immagini sono ridimensionate e ricodificate senza metadati dal browser, e non sono salvate nella cronologia. Il testo resta in localStorage. Con provider cloud confermi l'invio; potrebbero essere applicati costi. Per Ollama occorrono servizio in esecuzione e modello vision già installato.
6. L'assistente può individuare URL GitHub dalle immagini/testo: controlla i risultati prima di salvarli. Non naviga autonomamente sul web e può sbagliare.
7. Gestore PC: incolla owner/nome oppure URL GitHub, scegli Scarica o Aggiorna. La cartella predefinita è D:\PROGETTI\GitHub se esiste D:, altrimenti PROGETTI/GitHub sotto il profilo utente. Puoi cambiarla in open.env con LOLLO_PROJECTS_DIR. I clone sono separati per owner/nome. Aggiornamento solo fast-forward e senza modifiche locali; non sovrascrive cartelle esistenti. Usa Analizza per riconoscere dipendenze, Releases per scaricare eventuali pacchetti ufficiali, Apri cartella oppure Apri Codex (se CLI installata). L'installazione delle dipendenze resta manuale: verifica il codice prima di eseguirlo.
8. Per generare un EXE Windows avvia `COMPILA-EXE-WINDOWS.bat`: installa PyInstaller in ambiente virtuale e produce dist/LolloAPI.exe. Il file EXE non è incluso in questo ZIP.
 
Il server non espone le chiavi e accetta richieste solo da 127.0.0.1 sulla porta 8765, con controllo origine e token di sessione. Non pubblicarlo su Internet. L'app web/PWA Android continua a offrire il catalogo, ma l'assistente e il download Git funzionano solo con il bridge locale sul PC; un accesso remoto Android richiede un backend HTTPS autenticato da sviluppare. Per passare da GitHub Pages al bridge locale esporta/importa il backup JSON: le due origini hanno archivi separati. La cronologia IA ha esportazione Markdown separata.

Documentazione provider: [Gemini](https://ai.google.dev/gemini-api/docs/image-understanding), [Groq](https://console.groq.com/docs/vision), [OpenRouter](https://openrouter.ai/docs/features/multimodal/images), [Ollama](https://docs.ollama.com/capabilities/vision). La disponibilità dei modelli dipende dall'account, dal provider e dall'hardware.

## Importazione diretta da Google Drive (configurazione iniziale)
1. Accedi a https://console.cloud.google.com/ con il tuo account OltreconLollo, crea o scegli un progetto, abilita **Google Drive API**.
2. Configura Google Auth Platform (consenso OAuth). Per uso personale in modalità Testing aggiungi `oltreconlollo@gmail.com` tra gli utenti di test. Non pubblicare pubblicamente l’app OAuth; il permesso `drive.readonly` è limitato alla lettura ma autorizza potenzialmente tutti i file accessibili all’account. LolloAPI interroga esclusivamente i JSON nella cartella Import predefinita. Google può richiedere ulteriori verifiche in base alla configurazione.
3. Crea un Client ID OAuth di tipo **Applicazione web**. Nelle origini JavaScript autorizzate aggiungi l’origine visualizzata in **Dati / Importa → Configurazione Google**, senza percorso. Per GitHub Pages è l’origine HTTPS del tuo sito; per il bridge Windows è l’origine locale visualizzata. Non configurare un segreto nel frontend.
4. Copia solo il Client ID (finisce con `.apps.googleusercontent.com`) nel campo, premi Salva configurazione. Il Client ID non è una password. Il token temporaneo è usato esclusivamente in memoria e non è salvato né incluso nel backup.
5. Premi **Importa da Drive** nella pagina principale (oppure **Importa tutti i JSON da Drive** in Dati / Importa). Il Client ID salvato nelle versioni precedenti rimane valido sullo stesso sito. Se Google Identity deve essere caricato per la prima volta, ripremi il pulsante quando indicato. Seleziona l’account OltreconLollo, autorizza la lettura, controlla il riepilogo e conferma. Nessun file viene modificato o cancellato su Drive. I metadati locali prevalgono e le analisi più recenti vengono aggiornate come nell’importatore locale.
6. Se l’accesso non funziona, usa la cartella Drive sincronizzata o scarica i JSON e selezionali insieme. Offline l’importazione locale continua a funzionare. Limiti: 500 JSON, 30 MB totali, 15 MB per file. Le cartelle nidificate non sono percorse.

Documentazione: https://developers.google.com/identity/oauth2/web/guides/use-token-model e https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list.

## Database, schede di ricerca e analisi IA

- **Esporta IA** nella barra superiore genera un JSON dell'intero catalogo effettivo (comprese tutte le API pubbliche), repository, meta (preferiti, note, progetti, stati) e schede analizzate. Il file include una richiesta di analisi per l'IA. Nessuna trasmissione automatica: allega il file alla tua chat o usa Condividi JSON con app, se il browser supporta la condivisione file.
- Per l'export IA, sono omessi endpoint di prova, nomi variabili chiave e parametri/frammenti degli URL dei campi strutturati. Le note possono essere escluse, ma descrizioni e schede possono contenere dati personali: controllare il JSON prima di inviarlo. Foto, chiavi reali e cronologia IA non sono comprese nel database (cronologia testuale esportabile separatamente).
- **Dati / Importa → Backup completo JSON** conserva anche i dati strutturati originali; questo è il file da usare per ripristino per unione. I file creati con Esporta IA non devono essere reimportati.
- Scarica i file dalla cartella Google Drive OltreconLollo/LolloAPI/Import (https://drive.google.com/drive/folders/1xJdWi53oM9a5qNOJtcYijCGSx9Nh2Trp), seleziona più JSON o la cartella locale sincronizzata con Google Drive desktop. In alternativa usa Importa da Drive nella pagina principale con OAuth configurato come sopra.
- **Schede IA** visualizza anche risorse che non sono repository/API: priorità, progetti, fonti, istruzioni e limiti. L'importazione supporta schede generate dalla skill analizza-per-lolloapi, backup precedenti e backup completi; non esegue azioni del JSON.
- Importazione conservativa: preserva repository e note locali; analisi con stesso ID vengono aggiornate soltanto se la data è più recente. Nessun record eliminato. File non validi sono segnalati; conferma il report prima di salvare. I risultati restano locali al browser.

## Funzioni
- 2.711 schede API importate da Public APIs (51 categorie) + 8 API selezionate outdoor (2.718 schede uniche complessive) e 19 repository preinseriti da valutare. Le descrizioni del catalogo originale sono in inglese. Alcune API potrebbero essere duplicate per documentazioni diverse.
- Ricerca per nome, descrizione, categoria, progetto e note; filtri per categoria, autenticazione, CORS e stato; ordinamento.
- Aggiunta manuale di API e repository pubblici (URL o owner/nome), ricerca GitHub e importazione fino a 100 repository pubblici di un utente. Per esempio cerca baudinolorenzo73 in modalità Repository di un utente. Nessuna azione modifica o cancella repository online.
- Preferiti, note, progetto/tag e stato; aggiornamento opzionale del catalogo da GitHub preservando le personalizzazioni.
- Aggiornamento metadati GitHub su richiesta: linguaggio, stelle, licenza, ultimo push, archiviazione. La selezione iniziale non implica che tutti i repository siano stati verificati.
- Test GET pubblico HTTPS su endpoint specificato esplicitamente dall'utente, non sul link generico alla documentazione; non invia credenziali. Il risultato HTTP non prova la correttezza semantica dell'API. CORS, rete e timeout possono impedire un test dal browser.
- Nome della variabile d'ambiente (es. METEO_API_KEY), mai il valore della chiave. Non inserire token o segreti nelle note o nell'URL. Le chiavi reali vanno conservate in un gestore di segreti o in un backend locale protetto.
- Backup JSON esportabile su Drive, importazione conservativa con precedenza delle note locali per lo stesso ID. Non sincronizza automaticamente dispositivi; i dati sono associati all'origine del sito e al profilo del browser. Esporta prima di cambiare URL, browser o cancellare i dati.
- Offline: interfaccia e catalogo di base in cache dopo la prima apertura online, raccolta e note in localStorage. Ricerca GitHub, aggiornamenti e test richiedono rete. Il catalogo aggiornato è conservato localmente se lo spazio lo consente. Nessun servizio cloud obbligatorio.

## Sorgenti e licenze
Catalogo: https://github.com/public-apis/public-apis (MIT, testo in data/PUBLIC-APIS-LICENSE.txt). I servizi elencati hanno condizioni proprie, non necessariamente gratuiti per uso commerciale. Auth, HTTPS e CORS sono dati dichiarati nel catalogo, non verifiche live.
I link ai repository sono riferimenti, non codice incorporato. Controllare licenze dei singoli moduli prima di riusarli. Logo Lollo fornito dall'utente.

## Test
`node tests/core.test.cjs` controlla parser, URL, ricerca, merge e catalogo. Il test di integrazione browser richiede Python, Playwright e Chromium; eseguire su un server HTTP con testa del progetto accessibile. 

Verifiche v2.0: 14 assert del core e 5 test Python del bridge (formato richieste ai quattro provider, validazione immagini e repository, analisi cartelle, controllo HTTP locale e segreti). Nessuna chiamata reale ai provider, build EXE o operazione Git remota eseguita. Il test DOM della v1 era superato; il test v2 adattato rimane da eseguire con jsdom. Per ripetere il test DOM, installare jsdom in ambiente di sviluppo e usare `node tests/dom.test.cjs`. Chromium non disponibile nell'ambiente di preparazione: installazione PWA, riapertura offline reale, layout su Android e chiamate live restano da collaudare. Nessuna pubblicazione effettuata.

Verifiche v2.1: eseguire anche `node tests/database.test.cjs` e `node tests/seeds.test.cjs`. Superati test su export del catalogo, importazione conservativa, ripristino per unione, aggiornamento schede per data, deduplica, protezione dei campi strutturati nell'export IA. Il test di integrazione `python tests/browser_database.py` richiede un Chromium funzionante: nell'ambiente di preparazione il binario era assente, quindi download/condivisione reale e layout mobile non sono stati collaudati.

Verifiche v2.2.1: `node tests/drive.test.cjs` verifica il pulsante rapido, il Client ID preesistente, il riepilogo, offline, configurazione mancante, errori e importazione conservativa simulata. Test core, database, seed e bridge superati. Test Chromium non eseguibili per binario assente; OAuth reale e Android da verificare.
