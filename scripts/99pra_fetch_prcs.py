"""Puerto Rico spotlight (Eric, 2026-12-10): ACS 5-year tract tables for Puerto Rico (state 72).
The Census Bureau publishes Puerto Rico through the same ACS 5-year API (the Puerto Rico Community Survey).
Same tables and vintages as 01_fetch_acs.py; reuses its code with the state list set to Puerto Rico only and
output under data/raw/pr/acs/<year>/, so the 50-state files and every published post stay untouched."""
import importlib.util, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import RAW

spec = importlib.util.spec_from_file_location("fetch_acs", Path(__file__).parent / "01_fetch_acs.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.STATES = ["72"]
m.RAW = RAW / "pr"
m.main()
