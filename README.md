# Descriptif Numérique — Arsène Gaby Mbabeh Meye

CV en ligne interactif, construit avec **Streamlit** : profil, compétences,
projets data et contact, dans un thème blanc et vert clair, motifs animés en arrière-plan.

## Profil

**Data Analyst & Business Intelligence** — Master 2 Mégadonnées & Analyse
Sociale, 4 ans d'expérience. Je transforme des données complexes en
décisions claires : architecture de données, ETL, tableaux de bord
décisionnels.

- **Bases de données :** SQL avancé, PostgreSQL, Oracle, Sybase, data
  warehouse (constellation, étoile), ETL
- **BI & dataviz :** Power BI, Tableau, Apache Superset, SAS Visual Analytics
- **Programmation :** Python (Pandas, NumPy, Matplotlib, Streamlit), R,
  SAS Viya, HTML/CSS/PHP, Git/GitHub, Onyxia
- **Méthodologie :** statistiques, gouvernance des données, contrôles
  qualité, vulgarisation décisionnelle

## Projets

| Projet | Description | Stack |
|---|---|---|
| [Business Intelligence au SYDESL](https://github.com/LaPouleFolle/Descriptif-Num-rique) | Solution décisionnelle pour les tableaux de bord communaux : data warehouse en constellation, consolidation Oracle (foreign tables) + fichiers Enedis, restitution Superset | PostgreSQL, Oracle, Superset, ETL |
| [Analyse de survie des dirigeants politiques](https://github.com/LaPouleFolle/projet-analyse-survie) | Durée de maintien au pouvoir, focus Afrique : Kaplan-Meier, log-rank, modèle de Cox, risques concurrents | R, Quarto |
| [Reporting automatisé Vélib' Métropole](https://github.com/LaPouleFolle/reporting_velib) | Reporting sur les 1 511 stations Vélib' (Paris Open Data) : disponibilité, occupation par commune | Python, Excel, open data |
| [Interface CODM — communauté gabonaise](https://github.com/LaPouleFolle/CODM) | Interface pour accompagner la progression des joueurs Call of Duty Mobile | Python |

## Lancer le site en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Structure

```
app.py                  # le site (accueil, compétences, projets, contact)
requirements.txt        # dépendances (streamlit)
assets/
  style.css             # thème blanc + vert clair, grille/nœuds/courbes animés
  photo.jpg             # photo de profil (petite, en haut de page)
  CV_Arsene_Mbabeh_Meye.pdf
  schema_bdd.png        # modèle en constellation du projet SYDESL
  rapport_sydesl.png    # extrait du tableau de bord Superset
```

## Contact

- LinkedIn : https://www.linkedin.com/in/arsène-mbabeh-meye-4823a9258
- GitHub : https://github.com/LaPouleFolle
