# 2.2.1 - 01/01/2027
- Pulsante Importa da Drive direttamente nell’intestazione della pagina principale, con stato e riepilogo visibili senza aprire Dati / Importa.
- Configurazione OAuth esistente mantenuta; accesso e conferma invariati.
- Cache PWA aggiornata.

# 2.2.0 - 01/01/2027
- Importazione batch diretta dalla cartella Drive privata tramite OAuth in sola lettura.
- Riepilogo e conferma con importatore conservativo esistente, senza memorizzare token.
- Importazione locale multipla e da cartella mantenuta; cache PWA aggiornata.

# 2.1.0 - 29/12/2026
- Export JSON completo per IA (catalogo intero, repository, note, schede, metadati) e backup completo separato.
- Condivisione file via Web Share se disponibile.
- Import multiplo conservativo, cartella locale/Drive Desktop, schede analizzate con ricerca e priorità.
- Nessuna sincronizzazione Google Drive diretta; file importati manualmente o da cartella sincronizzata.

# 2.0.1 - 29/12/2026
- Aggiunto Koimsurai/Arke (Rust, AGPL-3.0), priorità alta, stato Da provare.
- Migrazione catalogo una tantum, senza modificare note e preferiti preesistenti.

# 2.0.0 - 29/12/2026
- Assistente IA con foto e screenshot (Ollama, Gemini, Groq, OpenRouter), cronologia testuale locale ed export Markdown.
- Bridge Python locale protetto e configurazione esterna delle chiavi.
- Gestore Git: clone, aggiornamento conservativo, analisi dipendenze, apertura cartella/Codex CLI; nessuna installazione automatica di codice esterno.
- Avvio Windows tramite BAT e script di compilazione EXE.
- Catalogo migrato senza cancellare note o preferiti; rembg aggiunto una volta; cache PWA v2.
- AI e gestore PC non disponibili nella versione web remota; backend mobile futuro.

# Changelog
## 1.0.0 — 29/12/2026
- Catalogo API statico con importazione da Public APIs.
- Raccolta repository GitHub (ricerca, aggiunta, importazione pubblica).
- Preferiti, note, stati, progetti, filtri, backup JSON e modalità offline.
- Test GET senza segreti, metadati GitHub su richiesta.
