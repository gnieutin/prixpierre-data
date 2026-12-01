# Note de conjoncture PrixPierre - octobre 2026

*Document interne fictif, rédigé pour la formation. Toute ressemblance avec des données réelles serait fortuite.*

## Message clé

Le prix moyen au m² des annonces publiées sur PrixPierre a progressé de **+18,1 %** entre les dix premiers mois de 2025 et les dix premiers mois de 2026. Le marché accélère nettement, porté par toutes les grandes métropoles.

## Méthode

Calcul réalisé sur la base `data/prixpierre.db`, avec la requête suivante :

```sql
SELECT ROUND(
  (AVG(CASE WHEN a.date_publication >= '2026-01-01' THEN a.prix / a.surface END)
   / AVG(CASE WHEN a.date_publication <  '2026-01-01' THEN a.prix / a.surface END) - 1) * 100, 1
) AS evolution_pct
FROM annonces a
JOIN villes v ON v.ville = a.ville;
```

## Recommandation

Relever de 15 % les estimations de prix proposées aux clients pour 2027.
