import os
import json
import glob
import zipfile # New import
import shutil # New import

# from rich.console import Console # Remove direct console usage
from rich.prompt import Prompt
from rich.text import Text
from rich.panel import Panel
from rich.columns import Columns
from rich.align import Align

# console = Console() # Remove direct console usage
SAVE_DIR = "data/save"
C_SAVE_DIR = "data/c_save" # New constant for compressed saves

def get_next_game_id():
    """Determines the next progressive game ID."""
    existing_saves = glob.glob(os.path.join(C_SAVE_DIR, "game*.zip")) # Look in compressed saves
    if not existing_saves:
        return "game001"
    
    max_id = 0
    for save_path in existing_saves:
        file_name = os.path.basename(save_path)
        try:
            # Extract number from "gameXXX.zip"
            num = int(file_name[4:-4]) # -4 to remove .zip
            if num > max_id:
                max_id = num
        except ValueError:
            # Ignore files not matching the pattern
            continue
    return f"game{max_id + 1:03d}"

def create_new_game():
    """Creates a new game save directory and initial data.json."""
    game_id = get_next_game_id()
    game_save_path = os.path.join(SAVE_DIR, game_id)
    os.makedirs(game_save_path, exist_ok=True) # Ensure directory exists

    initial_data = {
        "game_id": game_id,
        "player_name": "Hero",
        "current_room": "start_room",
        "inventory": [],
        "progress": {}
    }
    data_file_path = os.path.join(game_save_path, "data.json")
    with open(data_file_path, "w") as f:
        json.dump(initial_data, f, indent=4)
    
    # Immediately save the newly created game to compressed format
    save_message = save_game(initial_data) # Call save_game to compress
    return initial_data, f"[green]Nuova partita '{game_id}' creata e compressa.[/green]\n{save_message}"

def save_game(game_state):
    """Saves the current game state by compressing its directory."""
    game_id = game_state.get("game_id")
    if not game_id:
        return "[red]Errore: Impossibile salvare la partita, ID non trovato.[/red]"

    game_save_path = os.path.join(SAVE_DIR, game_id)
    compressed_save_path = os.path.join(C_SAVE_DIR, f"{game_id}.zip")

    data_file_path = os.path.join(game_save_path, "data.json")
    if os.path.exists(data_file_path):
        try:
            with open(data_file_path, "r") as f:
                reloaded_game_state = json.load(f)
                game_state.update(reloaded_game_state) 
        except json.JSONDecodeError:
            return f"[red]Avviso: Il file '{data_file_path}' è corrotto. Salvataggio basato sullo stato in memoria.[/red]"

    # Ensure the data.json is up-to-date before compressing
    os.makedirs(game_save_path, exist_ok=True)
    # Use the potentially reloaded game_state for dumping
    with open(data_file_path, "w") as f:
        json.dump(game_state, f, indent=4)

    # --- New validation step ---
    if not os.path.exists(data_file_path):
        return f"[red]Errore: Il file '{data_file_path}' non esiste. Impossibile salvare.[/red]"
    # --- End new validation step ---

    # Create a zip archive of the game_save_path directory
    try:
        with zipfile.ZipFile(compressed_save_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(game_save_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, game_save_path)
                    zipf.write(file_path, arcname)
        
        # Delete the original directory after successful compression
        shutil.rmtree(game_save_path)
        return f"[green]Partita '{game_id}' salvata e compressa in '{compressed_save_path}'.[/green]"
    except Exception as e:
        return f"[red]Errore durante il salvataggio e la compressione di '{game_id}': {{e}}[/red]"


def list_saves():
    """Lists available save games from compressed archives, limited to 3 most recent."""
    saves = []
    messages = []
    
    # Get all save files and sort them by modification time (newest first)
    all_save_files = []
    for save_path in glob.glob(os.path.join(C_SAVE_DIR, "game*.zip")):
        all_save_files.append((os.path.getmtime(save_path), save_path))
    
    all_save_files.sort(key=lambda x: x[0], reverse=True) # Sort by modification time, newest first

    # Keep only the 3 most recent, delete older ones
    saves_to_keep = all_save_files[:3]
    saves_to_delete = all_save_files[3:]

    for mtime, save_path in saves_to_delete:
        try:
            os.remove(save_path)
            messages.append(f"[yellow]Rimosso salvataggio obsoleto: '{os.path.basename(save_path)}'.[/yellow]")
        except Exception as e:
            messages.append(f"[red]Errore durante la rimozione di '{os.path.basename(save_path)}': {{e}}[/red]")

    for mtime, save_path in saves_to_keep:
        file_name = os.path.basename(save_path)
        game_id = file_name[:-4] # Remove .zip extension
        
        try:
            with zipfile.ZipFile(save_path, 'r') as zipf:
                with zipf.open("data.json") as data_file:
                    data = json.load(data_file)
                    saves.append({
                        "id": game_id,
                        "player_name": data.get("player_name", "N/A"),
                        "current_room": data.get("current_room", "N/A")
                    })
        except (zipfile.BadZipFile, KeyError, json.JSONDecodeError) as e:
            messages.append(f"[yellow]Avviso: L'archivio '{file_name}' è corrotto o incompleto e verrà ignorato: {{e}}[/yellow]")
    
    # Ensure the returned saves are sorted by ID for consistent display
    
    return saves, messages

def load_game(game_id):
    """Loads a specific game save by decompressing its archive."""
    compressed_save_path = os.path.join(C_SAVE_DIR, f"{game_id}.zip")
    game_save_path = os.path.join(SAVE_DIR, game_id)

    if not os.path.exists(compressed_save_path):
        return None, f"[red]Errore: L'archivio di salvataggio '{game_id}.zip' non trovato."""

    # Delete existing uncompressed directory if it exists
    if os.path.exists(game_save_path):
        try:
            shutil.rmtree(game_save_path)
            # messages.append(f"[yellow]Cartella '{game_id}' esistente rimossa prima della decompressione.[/yellow]")
        except Exception as e:
            return None, f"[red]Errore: Impossibile rimuovere la cartella esistente '{game_id}': {{e}}[/red]"

    # Decompress the archive
    try:
        with zipfile.ZipFile(compressed_save_path, 'r') as zipf:
            zipf.extractall(game_save_path) # Extract to the specific game save path, not SAVE_DIR
        
        data_file_path = os.path.join(game_save_path, "data.json")
        with open(data_file_path, "r") as f:
            data = json.load(f)
            return data, f"[green]Partita '{game_id}' caricata con successo."""
    except (zipfile.BadZipFile, KeyError, json.JSONDecodeError, Exception) as e:
        # Clean up potentially corrupted extracted directory
        if os.path.exists(game_save_path):
            shutil.rmtree(game_save_path)
        return None, f"[red]Errore durante il caricamento e la decompressione di '{game_id}': {{e}}[/red]"

def manage_saves_initial():
    """Manages game saves: lists available saves and returns them with messages."""
    available_saves, list_messages = list_saves()
    
    output_messages = []
    output_messages.extend(list_messages) # Add messages from listing saves

    if not available_saves:
        output_messages.append("[bold yellow]Nessun salvataggio trovato. Creazione di una nuova partita...[/bold yellow]")
        # We don't create here, just indicate that a new game will be created
        return None, "\n".join(output_messages), [] # game_state, display_message, available_saves
    
    output_messages.append("[bold blue]Salvataggi disponibili:[/bold blue]")
    for i, save in enumerate(available_saves):
        output_messages.append(f"  [cyan]{i+1}.[/cyan] [bold]{save['id']}[/bold] - Giocatore: {save['player_name']}, Stanza: {save['current_room']}")
    
    return available_saves, "\n".join(output_messages), available_saves # game_state, display_message, available_saves
