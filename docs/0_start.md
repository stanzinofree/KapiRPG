# 0. Inizio del Progetto: Un Approccio Progressivo alla CLI

Benvenuti nel diario di sviluppo di KapiRPG! Questo documento segna l'inizio del nostro viaggio nella creazione di un framework RPG testuale, adottando un approccio incrementale e modulare. L'obiettivo è costruire una base solida, partendo dalle funzionalità più visibili e interattive: la Command Line Interface (CLI).

## Filosofia di Sviluppo: Passo dopo Passo

Abbiamo scelto di procedere per piccoli passi verificabili. Invece di tentare di implementare tutte le funzionalità contemporaneamente, ci siamo concentrati sulla creazione di un'interfaccia utente funzionale e accattivante fin dall'inizio. Questo ci permette di avere un feedback immediato e di iterare rapidamente sul design e sull'usabilità.

## Il Primo Risultato: Una CLI Interattiva e Stilosa

Il nostro primo traguardo significativo è una CLI che accoglie l'utente con un banner personalizzato e offre un prompt interattivo per l'esecuzione di comandi di base.

### Caratteristiche Principali:

1.  **Banner di Benvenuto Dinamico:**
    *   All'avvio, l'applicazione presenta un banner generato dinamicamente.
    *   Il titolo del gioco ("Kapibara RPG") e un motto personalizzabile ("L'avventura ti aspetta!") sono visualizzati utilizzando caratteri ASCII stilizzati, resi con la libreria `pyfiglet`.
    *   I colori "fosforescenti" (verde brillante e magenta) sono applicati tramite la potente libreria `rich`, che gestisce anche la formattazione generale del testo e i pannelli.
    *   Le informazioni sul gioco (autore, versione, ramo di sviluppo, descrizione) sono caricate da un file di configurazione `manifest.toml`, garantendo flessibilità e facilità di aggiornamento.

2.  **Prompt Interattivo:**
    *   Dopo il banner, l'utente viene accolto da un prompt interattivo.
    *   L'icona del prompt cambia casualmente ad ogni iterazione, scegliendo tra una spada (⚔️), uno scudo (🛡️), una palla di fuoco (🔥) e una croce verde brillante (➕), aggiungendo un tocco visivo e ludico.
    *   Il prompt è gestito dalla funzionalità `Prompt` di `rich`, che semplifica l'input utente.

3.  **Comandi di Base Implementati:**
    *   **`versione`**: Mostra la versione corrente del gioco, letta dal `manifest.toml`.
    *   **`autore`**: Visualizza l'autore del progetto, anch'esso dal `manifest.toml`.
    *   **`update`**: Un comando placeholder che indica la futura funzionalità di controllo aggiornamenti.
    *   **`test`**: Esegue un test di base per verificare la validità del file di configurazione `manifest.toml`, garantendo che i dati essenziali siano sempre accessibili e corretti.
    *   **`exit`**: Permette all'utente di uscire dall'applicazione.

### Struttura del Codice per la CLI:

Per mantenere il codice pulito e manutenibile, abbiamo refactorizzato le funzionalità della CLI in una cartella dedicata `cli/`.

*   **`cli/display.py`**: Contiene la logica per la visualizzazione del banner e di altri elementi grafici.
*   **`cli/commands.py`**: Ospita le funzioni che gestiscono i comandi specifici (`show_version`, `show_author`, `check_update`, `run_tests`).
*   **`main.py`**: Agisce come punto d'ingresso principale, orchestrando il caricamento del manifest, la visualizzazione del banner e l'avvio del loop interattivo.

Questo approccio modulare ci permetterà di espandere facilmente le funzionalità della CLI e di integrare nuovi sistemi di gioco senza appesantire il codice principale.

## Prossimi Passi

Con una CLI robusta e interattiva come base, siamo pronti a procedere con l'implementazione dei sistemi di gioco veri e propri, a partire dal caricamento dei dati di gioco (stanze, oggetti) e dalla gestione del movimento del personaggio.
