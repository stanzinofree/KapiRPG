# main.py - Punto d'ingresso del gioco.
import toml
import random
import os

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Input
from textual.containers import VerticalScroll
from textual.reactive import reactive
from rich.console import Group

# Importa funzioni dai nuovi moduli cli
from cli.commands import show_version, show_author, check_update, run_tests
from cli.display import display_banner

# Importa funzioni del gestore dei salvataggi
from core.save_manager import create_new_game, load_game, manage_saves_initial, save_game

class KapiRPGApp(App):
    """Applicazione Textual di KapiRPG."""

    BINDINGS = [
        ("q", "quit", "Esci"),
    ]

    CSS_PATH = "style.css"

    game_state = reactive(None)
    available_saves = reactive([]) # Per memorizzare i salvataggi disponibili per la selezione
    current_mode = reactive("initial") # "initial", "game_loop", "save_selection"

    def compose(self) -> ComposeResult:
        """Crea i widget figli per l'applicazione."""
        yield Header()
        yield Footer()
        yield VerticalScroll(
            Static(id="game_output", classes="box"),
            Static(id="actions_display", classes="box"), # Rinominato da game_state_display
            id="main_content_area" # Aggiunge un ID a VerticalScroll
        )
        yield Input(placeholder="Inserisci comando...", id="command_input")

    def on_mount(self) -> None:
        """Chiamato quando l'applicazione è montata."""
        self.query_one("#command_input", Input).focus()
        
        # Carica i dati del manifesto
        self.manifest_data = self.load_manifest()
        
        # Mostra il banner
        banner_content = display_banner(self.manifest_data) 

        # Gestisce i salvataggi inizialmente
        saves, messages, available_saves_list = manage_saves_initial()
        self.available_saves = available_saves_list # Memorizza per uso futuro

        # Combina banner e messaggi in un singolo Gruppo
        combined_content = Group(banner_content, messages) 
        self.query_one("#game_output", Static).update(combined_content)

        if saves is None: # Nessun salvataggio trovato, forza nuova partita
            self.current_mode = "game_loop" # Passa direttamente al loop di gioco dopo aver creato una nuova partita
            self.create_and_start_new_game()
        else: # Salvataggi trovati, chiede la selezione
            self.current_mode = "save_selection"
            self.query_one("#command_input", Input).placeholder = "Digita il numero del salvataggio da caricare o 'nuovo' per iniziare una nuova partita"


    def load_manifest(self):
        """Carica i dati del manifesto del gioco da config/manifest.toml."""
        manifest_path = os.path.join(os.path.dirname(__file__), "config", "manifest.toml")
        with open(manifest_path, "r") as f:
            return toml.load(f)

    def create_and_start_new_game(self):
        game_state, message = create_new_game()
        self.game_state = game_state
        self.query_one("#game_output", Static).update(Group(self.query_one("#game_output", Static).renderable, message))
        self.query_one("#actions_display", Static).update("[bold blue]Azioni disponibili:[/bold blue] (Non implementato)")
        self.query_one("#command_input", Input).placeholder = "Enter command..."
        self.current_mode = "game_loop"


    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Chiamato quando l'utente invia del testo nell'input."""
        command = event.value.strip().lower()
        self.query_one("#command_input", Input).value = "" # Pulisce l'input

        output_widget = self.query_one("#game_output", Static)
        
        if self.current_mode == "save_selection":
            if command == "nuovo":
                self.create_and_start_new_game()
            else:
                try:
                    index = int(command) - 1
                    if 0 <= index < len(self.available_saves):
                        selected_game_id = self.available_saves[index]['id']
                        game_state, message = load_game(selected_game_id)
                        if game_state:
                            self.game_state = game_state
                            output_widget.update(Group(output_widget.renderable, message))
                            self.query_one("#actions_display", Static).update("[bold blue]Azioni disponibili:[/bold blue] (Non implementato)")
                            self.query_one("#command_input", Input).placeholder = "Enter command..."
                            self.current_mode = "game_loop"
                        else:
                            output_widget.update(Group(output_widget.renderable, message)) # Mostra messaggio di errore
                    else:
                        output_widget.update(Group(output_widget.renderable, "[red]Scelta non valida. Inserisci un numero valido o 'nuovo'.[/red]"))
                except ValueError:
                    output_widget.update(Group(output_widget.renderable, "[red]Input non valido. Inserisci un numero o 'nuovo'.[/red]"))
            return # Esci dopo aver gestito la selezione del salvataggio

        # Comandi del loop di gioco
        if command == "versione":
            output_widget.update(Group(output_widget.renderable, show_version(self.manifest_data)))
        elif command == "autore":
            output_widget.update(Group(output_widget.renderable, show_author(self.manifest_data)))
        elif command == "update":
            output_widget.update(Group(output_widget.renderable, check_update()))
        elif command == "test":
            output_widget.update(Group(output_widget.renderable, run_tests(self.manifest_data)))
        elif command == "quit":
            if self.game_state: # Salva solo se c'è uno stato di gioco valido
                save_message = save_game(self.game_state)
                output_widget.update(Group(output_widget.renderable, save_message))
            self.exit()
        else:
            output_widget.update(Group(output_widget.renderable, "[red]Comando sconosciuto. Digita 'versione', 'autore', 'update', 'test' o 'quit'.[/red]"))

    def action_quit(self) -> None:
        """Un'azione per uscire dall'applicazione."""
        if self.game_state: # Salva anche se si esce tramite keybinding (es. 'q')
            save_message = save_game(self.game_state)
            # In action_quit, non abbiamo output_widget direttamente, quindi non possiamo aggiornarlo facilmente.
            # Per ora, salva ed esci. Una soluzione più robusta prevederebbe una finestra di dialogo di conferma.
        self.exit()

if __name__ == "__main__":
    app = KapiRPGApp()
    app.run()