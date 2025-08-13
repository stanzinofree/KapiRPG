from rich.panel import Panel
from rich.text import Text
from rich.columns import Columns
from rich.align import Align
import pyfiglet

from textual.widgets import Static # New import
from rich.console import Group # New import

def display_banner(manifest):
    """Displays the game banner and information using rich."""
    game_info = manifest.get("game", {})
    title = game_info.get("title", "Kapibara RPG")
    author = game_info.get("author", "Unknown")
    version = game_info.get("version", "N/A")
    branch = game_info.get("branch", "N/A")
    description = game_info.get("description", "A fantasy RPG framework.")
    motto = game_info.get("motto", "Unleash your inner hero!")

    # Generate ASCII art for title and motto
    fig = pyfiglet.Figlet(font='slant')
    title_art = fig.renderText(title)
    motto_art = fig.renderText(motto)

    # Apply phosphorescent colors
    colored_title = Text(title_art, style="bold bright_green on black")
    colored_motto = Text(motto_art, style="bold bright_magenta on black")

    # Create a panel for the textual logo
    header_content = Columns(
        [
            Align(colored_title, align="center"),
            Align(colored_motto, align="center"),
        ],
        align="center",
        expand=True
    )

    # Instead of console.print, return a Static widget
    banner_panel = Panel(header_content, title="[bold yellow]Welcome to[/bold yellow]", border_style="blue")
    
    # Display game details
    details = Text()
    details.append(f"Author: ", style="bold cyan")
    details.append(f"{author}\n")
    details.append(f"Version: ", style="bold cyan")
    details.append(f"{version}\n")
    details.append(f"Branch: ", style="bold cyan")
    details.append(f"{branch}\n")
    details.append(f"Description: ", style="bold cyan")
    details.append(f"{description}\n")

    details_panel = Panel(details, title="[bold yellow]Game Info[/bold yellow]", border_style="green")

    # Return a Group of rich renderables
    return Group(banner_panel, details_panel)