# main.py - Punto d'ingresso del gioco.
import toml
from rich.console import Console
from rich.prompt import Prompt
import random
import os

# Import functions from new cli modules
from cli.commands import show_version, show_author, check_update, run_tests, show_help
from cli.display import display_banner

# Initialize console globally for game_loop
console = Console()

PROMPT_ICONS = ["⚔️", "🛡️", "🔥", "🌈", "🐍"]

def load_manifest():
    """Loads game manifest data from config/manifest.toml."""
    manifest_path = os.path.join(os.path.dirname(__file__), "config", "manifest.toml")
    with open(manifest_path, "r") as f:
        return toml.load(f)

def game_loop(manifest):
    """Main interactive game loop."""
    console.print("[bold yellow]Digita 'exit' per uscire.[/bold yellow]")
    while True:
        icon = random.choice(PROMPT_ICONS)
        if icon == "➕":
            icon_styled = f"[bold bright_green]{icon}[/bold bright_green]"
        else:
            icon_styled = f"[bold yellow]{icon}[/bold yellow]"
        command = Prompt.ask(f"{icon_styled} [bold green]KapiRPG[/bold green]").strip().lower()

        if command == "help":
            show_help()
        elif command == "versione":
            show_version(manifest)
        elif command == "autore":
            show_author(manifest)
        elif command == "update":
            check_update()
        elif command == "test":
            run_tests(manifest)
        elif command == "exit":
            console.print("[bold red]Uscita dal gioco. Arrivederci![/bold red]")
            break
        else:
            console.print("[red]Comando sconosciuto. Digita 'versione', 'autore', 'update', 'test' o 'exit'.[/red]")


if __name__ == "__main__":
    manifest_data = load_manifest()
    display_banner(manifest_data)
    game_loop(manifest_data)
