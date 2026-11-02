"""Articles package: importing it registers every article so cross-links and listings see the full set."""
from . import civil_defense, environmental, municipality, trade_license  # noqa: F401  (registration side effect)
from .base import ARTICLES, by_date, post_card  # noqa: F401

MODULES = (municipality, civil_defense, environmental, trade_license)


def build():
    pages = []
    for mod in MODULES:
        pages.extend(mod.build())
    return pages
