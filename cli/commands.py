from rich.console import Console
import os
import toml

console = Console()

def load_manifest():
    """Loads game manifest data from config/manifest.toml."""
    manifest_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "manifest.toml")
    with open(manifest_path, "r") as f:
        return toml.load(f)

def show_version(manifest):
    version = manifest.get("game", {}).get("version", "N/A")
    console.print(f"[bold green]Versione:[/bold green] {version}")

def show_author(manifest):
    author = manifest.get("game", {}).get("author", "Unknown")
    console.print(f"[bold green]Autore:[/bold green] {author}")

def check_update():
    console.print("[yellow]Controllo aggiornamenti non implementato.[/yellow]")

def show_help():
    console.print("[bold green]I comandi abilitati sono:[/bold green]")
    console.print("[bold green]  - version[/bold green] - Mostra la versione del gioco")
    console.print("[bold green]  - author[/bold green] - Mostra l'autore del gioco")
    console.print("[bold green]  - update[/bold green] - Controlla se ci sono aggiornamenti disponibili")
    console.print("[bold green]  - help[/bold green] - Mostra questa guida")
    console.print("[bold green]  - test[/bold green] - Esegue i test del gioco")

def run_tests(manifest):
    console.print("[bold green]Esecuzione test...[/bold green]")
    try:
        # Try to reload manifest to check if it's valid
        load_manifest()
        console.print("[green]Test configurazione: OK[/green]")
    except Exception as e:
        console.print(f"[red]Test configurazione: ERRORE - {e}[/red]")
