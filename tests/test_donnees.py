from prixpierre_data.chargement import charger_annonces


def test_chargement_annonces():
    df = charger_annonces()
    assert len(df) > 2000
    assert {"id_annonce", "ville", "code_postal", "surface", "prix", "description"} <= set(df.columns)
