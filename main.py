
from watchdog.observers import Observer
from file_organiser import MyHandler
import time
import os

from rich.console import Console
from rich.panel import Panel

console = Console()

# Banner
console.print(Panel(
    "[bold cyan]FILE ORGANISER[/bold cyan]\n"
    "[white]Your personal file management system[/white]",
    border_style="cyan"
))

console.print("\n[bold green]Welcome to File Organiser![/bold green]")

# Get folder paths
src = input("\nEnter the folder you want to watch: ")
dst = input("Enter the destination folder: ")

# Create handler and observer
event_handler = MyHandler(dst)
observer = Observer()
observer.schedule(event_handler, src, recursive=True)

console.print("\n[bold cyan]Starting File Oganiser...[/bold cyan]")

observer.start()

console.print(Panel(
    "[bold green]✓ File Organiser is running![/bold green]\n"
    f"Monitoring {os.path.relpath(src)} for new files.\n\n"
    "[yellow]Press CTRL + C to stop.[/yellow]",
    border_style="green"
))

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    console.print("\n[yellow]Stopping File Organiser...[/yellow]")
    observer.stop()

observer.join()

console.print("[bold green] File Organiser stoppped successfully![/bold green]")


# improve user_interface (create better cli interfaces python)
# add a banner as well
