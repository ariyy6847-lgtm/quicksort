"""QuickSort: A portable file organizer that sorts downloads by type, date or extension rules."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]