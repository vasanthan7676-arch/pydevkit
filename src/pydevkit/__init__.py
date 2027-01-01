"""PyDevKit — a small, beginner-friendly Python developer toolkit.

Everything here uses only the Python standard library, so the package
works anywhere Python 3.9+ is available, with nothing extra to install.
"""

from .text_analyzer import analyze_text
from .json_tools import format_json, validate_json
from .passwords import generate_password
from .file_organizer import organize_files
from .duplicates import find_duplicates
from .log_analyzer import analyze_log

__version__ = "0.1.0"

__all__ = [
    "analyze_text",
    "format_json",
    "validate_json",
    "generate_password",
    "organize_files",
    "find_duplicates",
    "analyze_log",
    "__version__",
]
