"""Chargement des données d'annonces PrixPierre."""
from pathlib import Path

import pandas as pd

DOSSIER_DATA = Path(__file__).resolve().parents[2] / "data"


def charger_annonces(chemin: Path | None = None) -> pd.DataFrame:
    """Charge le fichier des annonces et convertit les types de base."""
    chemin = chemin or DOSSIER_DATA / "annonces.csv"
    df = pd.read_csv(chemin, dtype={"code_postal": str})
    df["date_publication"] = pd.to_datetime(df["date_publication"])
    df["etage"] = df["etage"].astype("Int64")
    return df
