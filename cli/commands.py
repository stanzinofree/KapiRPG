import os
import toml

def load_manifest():
    """Carica i dati del programma da mostrare dal file config/manifest.toml."""
    manifest_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "manifest.toml")
    with open(manifest_path, "r") as f:
        return toml.load(f)

def show_version(manifest):
    """Mostra la versione attuale, prende in input manifest letto dal toml"""
    version = manifest.get("game", {}).get("version", "N/A")
    return f"[bold green]Versione:[/bold green] {version}"

def show_author(manifest):
    """Mostra l'autore, prende in input manifest letto dal toml"""
    author = manifest.get("game", {}).get("author", "Unknown")
    return f"[bold green]Autore:[/bold green] {author}"

def check_update():
    """Mostra se ci sono versioni nuove, al momento non implementato"""
    return "[yellow]Controllo aggiornamenti non implementato.[/yellow]"

def run_tests(manifest):
    """Esegue i test sui file di configurazione, attualmente testa solo il manifest"""
    output = "[bold green]Esecuzione test...[/bold green]\n"
    try:
        # Try to reload manifest to check if it's valid
        load_manifest()
        output += "[green]Test configurazione: OK[/green]"
    except Exception as e:
        output += f"[red]Test configurazione: ERRORE - {e}[/red]"
    return output