# 1. Transizione a Textual: Costruire un'Interfaccia Utente Robusta

Dopo aver gettato le basi con una CLI funzionale basata su `rich`, abbiamo preso una decisione strategica per il futuro del progetto: migrare l'intera interfaccia utente al framework `Textual`. Questa scelta, sebbene abbia comportato un significativo refactoring iniziale, è stata dettata dalla volontà di costruire un'applicazione con un'interfaccia utente testuale (TUI) più robusta, interattiva e manutenibile a lungo termine.

## Perché Textual, e Perché Ora?

`rich` è una libreria eccellente per l'output formattato e la creazione di CLI accattivanti. Tuttavia, per un'applicazione complessa come un RPG, che richiederà finestre multiple, input utente sofisticati, gestione degli eventi e aggiornamenti dinamici dell'interfaccia, `Textual` offre un'architettura molto più adatta.

I motivi principali per questa transizione precoce sono stati:

*   **Architettura Basata su Widget:** `Textual` fornisce un modello di programmazione basato su widget, simile a quello delle GUI tradizionali. Questo rende la creazione di interfacce complesse molto più strutturata e gestibile.
*   **Gestione degli Eventi:** `Textual` ha un sistema di gestione degli eventi integrato che semplifica la reazione agli input dell'utente (tastiera, mouse) e agli aggiornamenti dello stato dell'applicazione.
*   **Layout Flessibile:** Permette di definire layout complessi e reattivi, essenziali per un'esperienza utente ricca in un ambiente testuale.
*   **Manutenibilità a Lungo Termine:** Affrontare il refactoring dell'interfaccia utente in una fase iniziale del progetto riduce il rischio di dover riscrivere grandi quantità di codice in futuro, quando la codebase sarà più estesa e complessa. Costruire su una base solida fin da subito è cruciale.
*   **Interattività Avanzata:** `Textual` abilita funzionalità come input testuali dedicati, aree di output scrollabili e interazioni più complesse, che sarebbero state difficili o impossibili da implementare efficacemente solo con `rich`.

## Il Processo di Migrazione e i Risultati

La migrazione ha trasformato `main.py` in una vera e propria applicazione `Textual`, definendo una classe `KapiRPGApp` che gestisce il ciclo di vita dell'applicazione, il layout dei widget e la logica di interazione.

### Componenti Chiave della Nuova Interfaccia:

*   **`Header` e `Footer`:** Elementi standard di `Textual` per la visualizzazione di informazioni fisse nella parte superiore e inferiore dello schermo.
*   **`VerticalScroll`:** Un contenitore scrollabile che ospita l'output principale del gioco (`#game_output`) e l'area delle azioni (`#actions_display`). Questo garantisce che il testo non vada mai fuori schermo e che l'utente possa rivedere la cronologia degli eventi.
*   **`Static` Widgets:** Utilizzati per visualizzare il banner iniziale, i messaggi di sistema e l'output dei comandi. Questi widget sono stati aggiornati per accettare direttamente i renderable di `rich` (come `Group` di `Panel` e `Text`), garantendo che la formattazione e i colori "fosforescenti" siano mantenuti.
*   **`Input` Widget:** Sostituisce `rich.prompt.Prompt` per l'inserimento dei comandi utente, offrendo un'esperienza più integrata e reattiva.

### Integrazione del Sistema di Salvataggio/Caricamento:

Parallelamente alla migrazione dell'interfaccia, abbiamo integrato un robusto sistema di salvataggio e caricamento dei dati. Questo sistema è ora pienamente compatibile con l'architettura `Textual` e gestisce:

*   **Compressione/Decompressione:** I salvataggi sono compressi in archivi `.zip` (es. `data/c_save/gameXXX.zip`) per ottimizzare lo spazio e la portabilità. Al caricamento, l'archivio viene decompresso temporaneamente in `data/save/gameXXX`.
*   **Gestione dei Salvataggi:** Il sistema elenca i salvataggi disponibili, permettendo all'utente di scegliere quale caricare o di iniziare una nuova partita. Viene mantenuto un massimo di 3 salvataggi più recenti, eliminando automaticamente quelli più vecchi per mantenere l'ordine.
*   **Persistenza dei Dati:** Le modifiche ai file di salvataggio (come `data.json`) sono ora correttamente catturate e persistite nell'archivio compresso al momento del salvataggio, anche se modificate manualmente sul disco.

## Prossimi Passi

Con un'interfaccia utente solida e un sistema di persistenza dei dati funzionante, siamo ora pronti a concentrarci sull'implementazione della logica di gioco vera e propria, come la gestione delle stanze, degli oggetti, dei personaggi e delle interazioni. La base tecnica è ora ben consolidata.
