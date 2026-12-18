"""Dedicated Al Ain authority guide pages (one per authority / approval topic)."""
from .base import GUIDES, guide_page  # noqa: F401
from . import (aadc_noc, adcd_approval, completion_certificate, itc_traffic, municipality_approval,  # noqa: F401
               tamm_building_permit, villa_permit)

MODULES = (municipality_approval, adcd_approval, aadc_noc, tamm_building_permit, itc_traffic, villa_permit,
           completion_certificate)

from .extra_sections import EXTRA  # noqa: E402

for _g in GUIDES:
    _g["sections"] = list(_g["sections"]) + EXTRA.get(_g["slug"], [])


def build():
    return [guide_page(m.GUIDE) for m in MODULES]
