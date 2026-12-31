"""Articles package: importing it registers every article so cross-links and listings see the full set."""
from . import al_ain_aviation_noc, al_ain_heritage_approval, al_ain_business_licence, al_ain_pest_control_permit, al_ain_farm_licence_economic_activities, al_ain_holiday_home_licence, al_ain_livestock_farm_permit, al_ain_padel_court_permit, al_ain_shop_sign_permit, al_ain_ramadan_tent_permit_2027, al_ain_urban_plan_2040, circular_9_2026, civil_defense, emirate_dna_al_ain, environmental, municipality, trade_license  # noqa: F401  (registration side effect)
from .base import ARTICLES, by_date, post_card  # noqa: F401

MODULES = (al_ain_aviation_noc, al_ain_heritage_approval, al_ain_business_licence, al_ain_pest_control_permit, al_ain_farm_licence_economic_activities, al_ain_holiday_home_licence, al_ain_padel_court_permit, al_ain_shop_sign_permit, al_ain_livestock_farm_permit, al_ain_ramadan_tent_permit_2027, al_ain_urban_plan_2040, emirate_dna_al_ain, circular_9_2026, municipality, civil_defense, environmental, trade_license)


def build():
    pages = []
    for mod in MODULES:
        pages.extend(mod.build())
    return pages
