# 🎬 Base de données relationnelle – Studio Mappa

*[English version](README.md)*

## 🚀 Présentation
Projet réalisé dans le cadre du **semestre S3 – Informatique (bases de données relationnelles) à l'ENIB**.
Objectif : concevoir et implémenter une base de données permettant d'**analyser les paramètres qui influencent le succès des saisons d'animés** produites par un studio.

![Schéma relationnel](docs/schema.png)

## 👥 Auteurs

* **Théo de Morais**
* **Yann Weber Segarra**

---

## 📌 Cahier des charges

Le studio Mappa souhaite un système d'information permettant de gérer :

* Les **studios** (nom, capital, saisons produites)
* Les **animés** (titre, genre, score moyen, nombre de saisons)
* Les **saisons** (titre, score, visionnages, date de diffusion, nombre d'épisodes, personnel, personnages)
* Les **personnes** (nom, prénom, date de naissance)
* Le **personnel** (rôle, lien avec une personne et une saison)
* Les **personnages** (nom, rôle, doubleur associé)

---

## 🏗️ Conception

### 1. Entités et associations

* Un **animé** est composé de plusieurs saisons
* Une **saison** est produite par un ou plusieurs studios
* Des personnes **participent** aux saisons
* Un **personnage** appartient à un animé et est doublé par une personne

### 2. Modélisation UML

Plusieurs versions successives ont permis de définir :

* Les entités et leurs attributs
* Les cardinalités
* Les tables associatives (gestion des relations N-N)

---

## 🗄️ Structure SQL (`crtbl.sql`)

### Tables principales

* **Anime** (anime_id, titre, nombre_saisons, genre, score_moyen)
* **Saison** (saison_id, titre, score, nombre_visionnages, date_diffusion, nombre_episodes, #anime_id)
* **Studio** (studio_id, nom, capital)
* **Personne** (personne_id, nom, prenom, date_naissance)
* **Personnel** (#personne_id, role)
* **Personnage** (personnage_id, role, nomp, prenomp, #anime_id, #personne_id)

### Tables associatives

* **Participants** (#saison_id, #personne_id)
* **Production** (#studio_id, #saison_id)

---

## 🔎 Cas d'usage

Exemples de requêtes (`requete.sql`, `arbReq1.sql` à `arbReq7.sql`) :

1. Studios dont le capital est compris entre 0 et 10 000 €
2. Personnages de l'animé *Tokyo Revengers*
3. Personnes ayant participé à une saison sans être doubleurs
4. Saisons ayant le moins de participants
5. Requêtes avec `JOIN`, `GROUP BY`, `HAVING`, vues, etc.

Chaque requête `arbReq*` est accompagnée de son arbre d'algèbre relationnelle (`.png`, et `.json` modifiable). Par exemple, la requête 2 (personnages de *Tokyo Revengers*) : restriction sur le titre de l'animé, jointure interne avec `Personnage`, projection sur les noms.

![Arbre de la requête 2](ArbReq2.png)

---

## 🚀 Utilisation

Les scripts ciblent **SQLite** (ils utilisent des commandes `sqlite3` comme `.headers on`).

```bash
git clone https://github.com/Theodemo/data_base_studio.git
cd data_base_studio
sqlite3 mappa.db < crtbl.sql     # création des tables
sqlite3 mappa.db < finsert.sql   # insertion des données d'exemple
sqlite3 mappa.db < requete.sql   # exécution des requêtes
```

`base.db` est une base SQLite prête à l'emploi avec les données d'exemple. `docs/plot_schema.py` redessine le schéma ci-dessus à partir de `crtbl.sql`.

---

## 📁 Fichiers

| Fichier | Contenu |
|---|---|
| `crtbl.sql` | Création des tables |
| `finsert.sql` | Données d'exemple |
| `requete.sql`, `arbReq1.sql` … `arbReq7.sql` | Requêtes |
| `ArbReq*.png`, `ArbReq*.json` | Arbres d'algèbre relationnelle |
| `DEMORAIS_WEBERSEGARA_presentation.sql`, `entreprises_presentation.sql` | Scripts utilisés pour la soutenance |
| `S3P_DEMORAIS_WEBER_SEGARA.pdf` | Rapport du projet |
| `WEBER_SEGARRA_DE_MORAIS_presentation.pdf`, `entreprises_presentation.pdf` | Supports de présentation |

---

## 📚 Technologies utilisées

* **UML** pour la modélisation
* **SQL** pour la structure de la base
* **SQLite**

---

## 🌟 Licence

Projet académique – ENIB – 2022.
