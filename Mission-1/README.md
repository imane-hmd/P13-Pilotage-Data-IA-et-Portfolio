# Mission 1 – Pilotage d'un projet data augmenté avec l'IA

## BottleNeck – Fiabilisation des données et optimisation de la gestion des stocks

**Projet 13 – Formation Data Analyst | OpenClassrooms**

---

## Sommaire

1. [Contexte et besoins métiers](#1-contexte-et-besoins-métiers)
2. [Données et périmètre](#2-données-et-périmètre)
3. [Démarche et méthodologie](#3-démarche-et-méthodologie)
4. [Outils et technologies](#4-outils-et-technologies)
5. [Résultats et améliorations apportées](#5-résultats-et-améliorations-apportées)
6. [Impact métier et recommandations](#6-impact-métier-et-recommandations)
7. [Limites et perspectives](#7-limites-et-perspectives)
8. [Compétences mobilisées](#8-compétences-mobilisées)
9. [Livrables et preuves associées](#9-livrables-et-preuves-associées)

---

## 1. Contexte et besoins métiers

BottleNeck est un marchand de vin souhaitant améliorer
l'exploitation de ses données et optimiser la gestion
de ses stocks.

Dans le cadre du projet 13, j'ai repris un projet
d'analyse de données existant, le [projet 6 – Optimisation de la gestion des données de BottleNeck](https://github.com/imane-hmd/P6-Optimisation-Gestion-Donnees-BottleNeck), afin de l'améliorer
à l'aide de nouvelles méthodes d'analyse et de
l'intelligence artificielle.

Deux besoins métiers prioritaires ont été identifiés :

- **Besoin 1 – Fiabiliser et faciliter l'exploitation
  des données :** renforcer les contrôles qualité,
  détecter les anomalies et faciliter le rapprochement
  des données issues de plusieurs systèmes.

- **Besoin 2 – Optimiser la gestion des stocks :**
  améliorer les indicateurs de pilotage, identifier
  les surstocks, les risques de rupture et les produits
  à faible rotation.

Un enjeu complémentaire consiste à faciliter l'accès
aux résultats pour les utilisateurs non techniques,
afin de favoriser leur autonomie et la prise de décision.

## 2. Données et périmètre

L'analyse repose sur trois sources de données :

- **ERP :** référentiel produits, prix d'achat,
  prix de vente et quantités en stock.
- **Web :** données produits et quantités vendues.
- **Liaison :** correspondance entre les identifiants
  ERP et Web.

| Indicateurs de périmètre | Description |
|---|---|
| Références ERP | 825 |
| Références rapprochées ERP / Web | 714 |
| Références non rapprochées | 111 |
| Période des ventes | Du 1er au 31 octobre |
| Situation des stocks | Au 31 octobre |

Les principales problématiques de qualité concernent
les doublons, les valeurs manquantes, les incohérences
de prix et de stock ainsi que les difficultés de
rapprochement entre les différentes sources.

La disponibilité d'un seul mois de données de ventes
constitue une limite pour l'analyse de la saisonnalité
et l'évaluation des tendances à long terme.

Les données sources ont été conservées sans modification.

## 3. Démarche et méthodologie

La démarche adoptée s'inscrit dans une logique
d'amélioration continue, structurée autour des étapes
suivantes :

1. **Cadrage du projet :** identification des parties
   prenantes, recueil et priorisation des besoins métiers,
   définition du périmètre, des contraintes et des
   indicateurs de performance.

2. **Veille métier et technologique :** recherche de
   nouvelles méthodes d'analyse, comparaison des solutions
   et justification des choix selon des critères définis.

3. **Analyse de l'existant :** identification des limites
   du notebook initial et des pistes d'amélioration.

4. **Expérimentation :** utilisation de l'intelligence
   artificielle comme assistant de code, comparaison
   des approches et validation des solutions retenues.

5. **Mise en œuvre :** renforcement des contrôles qualité,
   amélioration des indicateurs de gestion des stocks
   et développement d'une application Streamlit.

6. **Tests et validation :** vérification de la cohérence
   des résultats, comparaison des restitutions Excel
   et Streamlit et contrôle de la reproductibilité.

7. **Accompagnement des utilisateurs :** élaboration
   d'un mini-plan de formation et d'un support pédagogique
   adaptés aux publics non techniques, en tenant compte
   des besoins d'accessibilité.

L'ensemble de la démarche, des expérimentations,
des choix techniques et des résultats est documenté
afin d'assurer leur traçabilité et leur reproductibilité.

## 4. Outils et technologies

| Outils et technologies | Utilisation dans le projet |
|---|---|
| Python | Traitement, analyse et automatisation des contrôles |
| Pandas | Préparation, rapprochement et fiabilisation des données |
| Pandera | Expérimentation d'une solution alternative de validation des données |
| Jupyter Notebook | Développement, expérimentation et documentation du code |
| ChatGPT | Assistance au code, exploration de solutions et amélioration des méthodes d'analyse |
| Streamlit | Développement d'une application interactive accessible aux utilisateurs non techniques |
| Excel | Restitution des résultats et vérification de leur cohérence |
| Google Alerts | Automatisation partielle de la veille métier et technologique |
| PowerPoint | Création d'un support de formation destiné aux utilisateurs |

L'intelligence artificielle a été utilisée comme outil
d'assistance. Les propositions générées ont fait l'objet
d'une analyse critique, de tests et d'une validation humaine
avant leur intégration dans le projet.

## 5. Résultats et améliorations apportées

### Fiabilisation des données

- Renforcement et automatisation des contrôles qualité.
- Détection systématique des doublons, des valeurs
  manquantes et des incohérences.
- Amélioration des contrôles de rapprochement ERP / Web.
- Comparaison des approches Pandas et Pandera.

### Optimisation de la gestion des stocks

- Amélioration du calcul de la couverture de stock,
  adapté à la période réelle des ventes.
- Prise en compte des cas particuliers dans le calcul
  et l'interprétation des indicateurs.
- Identification des surstocks, des risques de rupture,
  des produits à faibles ventes et des produits sans vente.

### Accessibilité et exploitation des résultats

Développement d'une application Streamlit organisée
autour de trois espaces :

- Vue globale.
- Gestion des stocks.
- Analyse des ventes.

L'application permet également de répondre à cinq
questions métiers prédéfinies, sans connaissance
du langage Python.

### Accompagnement des utilisateurs

- Élaboration d'un mini-plan de formation.
- Création d'un support pédagogique PowerPoint.
- Prise en compte des besoins des publics non techniques
  et des principes d'accessibilité.

### Validation des améliorations

- Comparaison des résultats avant et après amélioration.
- Vérification de la cohérence des restitutions
  Excel et Streamlit.
- Réexécution du notebook pour vérifier la reproductibilité.
- Documentation des expérimentations et des choix retenus.

## 6. Impact métier et recommandations

### Impact métier

Les améliorations apportées contribuent à :

- Renforcer la fiabilité des données utilisées
  pour la prise de décision.
- Faciliter l'identification des anomalies.
- Améliorer la visibilité sur la situation des stocks.
- Faciliter la priorisation des actions opérationnelles.
- Favoriser l'autonomie des utilisateurs non techniques.
- Faciliter l'actualisation et la reproductibilité
  des analyses.

### Recommandations

- Mettre en place des contrôles qualité réguliers
  sur les données ERP et Web.
- Suivre les indicateurs de couverture et de rotation
  des stocks.
- Prioriser les actions selon la valeur des stocks
  et les risques identifiés.
- Adapter les décisions de réapprovisionnement
  aux ventes et aux niveaux de stock.
- Accompagner les utilisateurs dans la prise en main
  de l'application Streamlit.
- Inscrire les analyses dans une démarche
  d'amélioration continue.

Les bénéfices présentés correspondent aux apports
fonctionnels de la solution. Leur impact financier
et les gains de temps en conditions réelles restent
à mesurer.

## 7. Limites et perspectives

### Limites

- Données de ventes limitées à un seul mois,
  ne permettant pas d'analyser la saisonnalité.
- Absence de rapprochement ERP / Web pour
  111 références.
- Indicateurs de couverture dépendants des ventes
  observées sur la période étudiée.
- Application Streamlit limitée à cinq questions
  métiers prédéfinies.
- Absence de mesure des gains de temps et de l'impact
  financier en conditions réelles d'utilisation.

### Perspectives d'amélioration

- Étendre l'analyse à un historique de ventes
  plus représentatif.
- Approfondir les contrôles de qualité et améliorer
  le rapprochement des données.
- Automatiser davantage l'actualisation des analyses.
- Enrichir les indicateurs et les fonctionnalités
  de l'application selon les retours des utilisateurs.
- Évaluer les bénéfices opérationnels de la solution
  en conditions réelles.
- Poursuivre la veille sur les nouveaux outils
  et méthodes d'analyse.

## 8. Compétences mobilisées

| Domaines | Compétences mobilisées |
|---|---|
| Analyse métier | Identification, formalisation et priorisation des besoins métiers |
| Gestion de projet | Cadrage, définition du périmètre, planification et suivi des expérimentations |
| Qualité des données | Nettoyage, rapprochement, détection des anomalies et automatisation des contrôles |
| Analyse de données | Construction d'indicateurs, analyse des stocks et interprétation des résultats |
| Visualisation et restitution | Création d'une application interactive et restitution des résultats |
| Intelligence artificielle | Formulation de prompts, analyse critique des réponses et validation des solutions |
| Veille métier et technologique | Recherche, évaluation et comparaison des outils et méthodes |
| Tests et validation | Contrôle de cohérence, reproductibilité et documentation des résultats |
| Communication et pédagogie | Vulgarisation, formation et accompagnement des utilisateurs |
| Compétences comportementales | Autonomie, rigueur, organisation, gestion des priorités et respect des échéances |

**[Consulter mon référentiel de compétences dans le portfolio professionnel](https://github.com/imane-hmd#compétences-et-preuves-associées)**

## 9. Livrables et preuves associées

### Livrables principaux

| Livrables | Description | Accès |
|---|---|---|
| Documentation de la démarche | Cadrage, cahier des charges, veille, expérimentations, tests, mini-plan de formation et annexes | [Consulter le PDF](./Livrables/Hamidouche_Imane_2_documentation_122026.pdf) |
| Notebook Python amélioré | Contrôles qualité, analyses, améliorations et résultats | [Consulter le notebook](./Livrables/Hamidouche_Imane_1_projet%20ameliore_122026.ipynb) |
| Synthèse opérationnelle de la démarche | Synthèse des besoins métier, de la veille, du pilotage, des expérimentations, des résultats et des recommandations | [Consulter la synthèse (PDF)](./Livrables/Hamidouche_Imane_synthese_documentation_122026.pdf) |

### Livrables complémentaires

| Livrables | Description | Accès |
|---|---|---|
| Application Streamlit | Interface interactive de pilotage des stocks et d'analyse des ventes | [Accéder à l'application](https://bottleneck-pilotage-stocks-imane.streamlit.app) |
| Code source Streamlit | Script Python de l'application | [Consulter le code Python](./Application-Streamlit/app_bottleneck.py) |
| Fichier Excel | Restitution des résultats et tableaux d'analyse | [Télécharger le fichier Excel](./Application-Streamlit/BottleNeck_Streamlit.xlsx) |
| Support de formation PowerPoint | Accompagnement des utilisateurs non techniques | [Consulter le support (PDF)](./Formation/Hamidouche_Imane_support_formation_P13_actualise.pptx.pdf) |

---

**[Retour au projet 13](../README.md)**

**[Retour au portfolio professionnel](https://github.com/imane-hmd)**
