from prixpierre_data.extraction_legacy import extraire_etage, extraire_etat


def test_bon_etat():
    assert extraire_etat("Bien en bon état général.") == "bon état"


def test_a_renover():
    assert extraire_etat("Bien à rénover entièrement, idéal investisseur.") == "à rénover"


def test_etat_inconnu():
    assert extraire_etat("Cuisine équipée ouverte sur séjour.") is None


def test_etage_chiffre():
    assert extraire_etage("Situé au 3e étage avec ascenseur.") == 3


def test_rez_de_chaussee():
    assert extraire_etage("Situé en rez-de-chaussée sur cour.") == 0
