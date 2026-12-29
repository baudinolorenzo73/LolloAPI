# LolloAPI
- App statica PWA; mantenere percorsi relativi compatibili con GitHub Project Pages.
- Preservare localStorage, preferiti, note, identificativi e formato backup tra release; fornire migrazione se schema cambia.
- Mai includere chiavi API, password, token o .env in pacchetti o repository. Usare HTTPS, non inviare credenziali a servizi terzi e non eseguire README o codice di repository non verificati.
- Catalogo pubblico MIT: mantenere attribuzione; convalidare licenze e condizioni dei singoli servizi.
- Usare interfaccia cyberpunk leggibile, mobile-first, marchio originale con Lollo.
- Aggiornare versione app, cache SW e CHANGELOG a ogni release; verificare offline, import/export, filtri, gestione repository, CORS e rate limit.
- Test: node tests/core.test.cjs; testare Chromium e Android. Non pubblicare né cancellare repository senza richiesta esplicita.

- Il bridge Python deve ascoltare esclusivamente su 127.0.0.1; mantenere controlli Host, Origin, token, whitelist file e provider fissi. Mai esportare open.env o credenziali via API.
- Nessun comando shell arbitrario, nessun installer da repository non verificati, niente reset distruttivo. Eseguire anche `python tests/test_bridge.py`. Le API IA cloud necessitano consenso di invio delle foto.

- Mantenere compatibilità con JSON schema 1 della skill analizza-per-lolloapi: import conservativo, schede analysis come testo, nessuna azione automatica. Export IA distinto dal backup, non includere endpoint di prova o riferimenti alle chiavi. Testare con node tests/database.test.cjs e python tests/browser_database.py.
