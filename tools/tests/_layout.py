"""Find a component folder in any of its repository layouts.

Current folders are FulcrumEngine/, WorldWard/ and catalog/. Pinned historical
Engine/App/Catalog snapshots used by consumer tests may still use the 3.5.3
names (fulcrum/, app/) or the original ones (IRGS_3_3/, IRGS_Web/,
IRGS_Catalog/), so paths into another repository accept all of them.
"""
from pathlib import Path

LAYOUTS = {'FulcrumEngine': ('FulcrumEngine', 'fulcrum', 'IRGS_3_3'),
           'WorldWard': ('WorldWard', 'app', 'IRGS_Web'),
           'catalog': ('catalog', 'IRGS_Catalog')}


def component_dir(base, name):
    for candidate in LAYOUTS[name]:
        if (Path(base) / candidate).exists():
            return Path(base) / candidate
    return Path(base) / LAYOUTS[name][0]
