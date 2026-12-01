"""Extraction d'informations depuis la description des annonces.

Code historique à base d'expressions régulières, en production depuis 2019.
Il fonctionne « plutôt bien » mais personne n'a mesuré sa qualité récemment.
"""
import re

# L'ordre compte : la première règle qui correspond l'emporte.
REGLES_ETAT = [
    ("à rénover", re.compile(r"travaux|à rénover|rénovation complète", re.IGNORECASE)),
    ("refait à neuf", re.compile(r"refait à neuf|rénové", re.IGNORECASE)),
    ("à rafraîchir", re.compile(r"rafraîchissement|rafraîchir", re.IGNORECASE)),
    ("bon état", re.compile(r"bon état", re.IGNORECASE)),
]

REGEX_ETAGE = re.compile(r"(\d+)\s*(?:e|er|ème)\s+étage", re.IGNORECASE)
REGEX_RDC = re.compile(r"rez-de-chaussée", re.IGNORECASE)


def extraire_etat(description: str) -> str | None:
    """Renvoie l'état du bien (refait à neuf, bon état, à rafraîchir, à rénover) ou None."""
    for etat, regle in REGLES_ETAT:
        if regle.search(description):
            return etat
    return None


def extraire_etage(description: str) -> int | None:
    """Renvoie l'étage mentionné dans la description (0 pour le rez-de-chaussée) ou None."""
    if REGEX_RDC.search(description):
        return 0
    trouve = REGEX_ETAGE.search(description)
    return int(trouve.group(1)) if trouve else None
