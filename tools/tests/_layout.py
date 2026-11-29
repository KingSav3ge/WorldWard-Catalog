"""Find a component folder in either repository layout.

Since 3.5.3 the folders are fulcrum/, app/ and catalog/. Pinned historical
Engine/App/Catalog snapshots used by consumer tests keep IRGS_3_3/, IRGS_Web/
and IRGS_Catalog/, so paths into another repository accept both.
"""
from pathlib import Path

OLD_NAMES = {'fulcrum': 'IRGS_3_3', 'app': 'IRGS_Web', 'catalog': 'IRGS_Catalog'}


def component_dir(base, name):
    current = Path(base) / name
    return current if current.exists() else Path(base) / OLD_NAMES[name]
