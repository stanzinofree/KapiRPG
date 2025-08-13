# KapiRPG

Benvenuti in KapiRPG, un framework per la creazione di giochi di ruolo testuali (Text-Based RPG) con un'interfaccia a riga di comando (CLI) moderna e accattivante. Questo progetto è sviluppato con un approccio modulare e progressivo, focalizzandosi sulla manutenibilità e l'espandibilità.

## Caratteristiche Principali

*   **Interfaccia Utente Testuale (TUI) con Textual:** Un'interfaccia utente robusta e interattiva, costruita con il framework `Textual` per una gestione avanzata di widget, eventi e layout.
*   **Banner Dinamico:** Banner di benvenuto personalizzabile con testo ASCII generato da `pyfiglet` e colori "fosforescenti", visualizzato tramite `Textual`'s `Static` widgets.
*   **Sistema di Salvataggio e Caricamento Dati:** Gestione automatica dei salvataggi con compressione in archivi `.zip` e decompressione al caricamento. Supporta fino a 3 salvataggi recenti.
*   **Configurazione Flessibile:** Dati del gioco e configurazioni gestiti tramite file `manifest.toml`.
*   **Comandi di Base:** Funzionalità iniziali per la gestione della versione, autore e test di configurazione.
*   **Architettura Modulare:** Codice organizzato in moduli dedicati (`cli/`, `core/`, `data/`, `entities/`, `systems/`) per una facile manutenzione e aggiunta di nuove funzionalità.

## Installazione

Per avviare il progetto, assicurati di avere Python 3 installato.

1.  **Clona il repository:**
    ```bash
    git clone https://github.com/stanzinofree/KapiRPG.git
    cd KapiRPG
    ```

2.  **Prepara l'ambiente virtuale e installa le dipendenze:**
    Utilizza il `Makefile` per automatizzare il processo:
    ```bash
    make venv
    ```
    Questo creerà un ambiente virtuale (`.venv`) e installerà tutte le librerie necessarie (`rich`, `toml`, `pyfiglet`, `textual`).

## Avvio del Gioco

Dopo l'installazione, puoi avviare il gioco tramite il `Makefile`:

```bash
make run
```

Questo comando avvierà l'applicazione, mostrerà il banner e ti porterà al prompt interattivo.

## Articoli di Sviluppo

Per comprendere meglio l'approccio di sviluppo e i progressi fatti, consulta i nostri articoli:

*   [0. Inizio del Progetto: Un Approccio Progressivo alla CLI](docs/0_start.md)
*   [1. Transizione a Textual: Costruire un'Interfaccia Utente Robusta](docs/1_tui.md)

---

**Autore:** Alex
**Versione:** 0.0.0.1
**Ramo:** alpha