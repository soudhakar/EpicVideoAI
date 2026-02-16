"""Pretty logging with rich console output."""
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def info(msg): console.print(f"[blue]ℹ[/blue] {msg}")
def success(msg): console.print(f"[green]✅[/green] {msg}")
def warn(msg): console.print(f"[yellow]⚠[/yellow] {msg}")
def error(msg): console.print(f"[red]❌[/red] {msg}")
