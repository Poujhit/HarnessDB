

"""OpenViking Console (standalone web dashboard).

This package contains the FastAPI app and static frontend assets.
"""

from .app import create_console_app  # noqa: F401
from .config import ConsoleConfig, load_console_config  # noqa: F401
