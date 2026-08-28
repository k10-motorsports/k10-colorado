"""Put .engine on sys.path so tests can ``import scripts...`` under pytest."""

import sys
from pathlib import Path

# The scripts/ package lives inside the pinned engine checkout at .engine/
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".engine"))
