# P13 - AJOUT - Streamlit
# Création de l'application BottleNeck

import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="BottleNeck - Pilotage des stocks",
    layout="wide"
)

st.title("BottleNeck - Pilotage des stocks")

st.write("Bienvenue dans l'outil d'aide à la décision pour la gestion des stocks.")

# Chargement automatique du fichier Excel de démonstration
# Le chemin est relatif au script, indépendamment du dossier de lancement.
fichier_par_defaut = Path(__file__).resolve().with_name("BottleNeck_Streamlit.xlsx")

# Un fichier importé manuellement reste prioritaire.
fichier = st.file_uploader(
    "Importer un autre fichier Excel BottleNeck (facultatif)",
    type=["xlsx"]
)

chargement_automatique = fichier is None and fichier_par_defaut.is_file()

if chargement_automatique:
    fichier = fichier_par_defaut
elif fichier is None:
    st.info("Le fichier de démonstration est indisponible. Importez un fichier Excel BottleNeck pour continuer.")

if fichier is not None:

    # Lecture du fichier Excel
    try:
        donnees = pd.read_excel(fichier, sheet_name=None)
    except Exception:
        st.error("Impossible de lire le fichier Excel.")
        st.stop()

    # Contrôle des feuilles attendues
    feuilles_attendues = [
        "Stock_ERP",
        "Analyse_Stock",
        "Surstocks",
        "Faibles_Ventes",
        "Sans_Vente",
        "Alertes_Stock"
    ]

    feuilles_manquantes = [
        feuille for feuille in feuilles_attendues
        if feuille not in donnees
    ]

    if feuilles_manquantes:
        st.error("Fichier non conforme. Feuilles manquantes : "
                 + ", ".join(feuilles_manquantes))
        st.stop()

    if chargement_automatique:
        st.success("Fichier de démonstration chargé automatiquement. Les six feuilles attendues sont présentes.")
    else:
        st.success("Fichier importé avec succès. Les six feuilles attendues sont présentes.")

    # Récupération des données
    stock_erp = donnees["Stock_ERP"]
    analyse_stock = donnees["Analyse_Stock"]
    surstocks = donnees["Surstocks"]
    faibles_ventes = donnees["Faibles_Ventes"]
    sans_vente = donnees["Sans_Vente"]
    alertes_stock = donnees["Alertes_Stock"]

    # Création des trois onglets
    onglet1, onglet2, onglet3 = st.tabs([
        "Vue globale",
        "Gestion des stocks",
        "Analyse des ventes"
    ])

    # ONGLET 1 - Vue globale
    with onglet1:

        st.subheader("Indicateurs clés")

        valeur_stock = (
            stock_erp["stock_quantity"] *
            stock_erp["purchase_price"]
        ).sum()

        col1, col2 = st.columns(2)

        col1.metric(
            "Valeur totale du stock ERP",
            f"{valeur_stock:,.2f} €".replace(",", " ").replace(".", ",")
        )

        col2.metric(
            "Nombre de références ERP",
            stock_erp["product_id"].nunique()
        )

        col3, col4 = st.columns(2)

        col3.metric(
            "Références rapprochées",
            analyse_stock["product_id"].nunique()
        )

        col4.metric(
            "Produits en surstock",
            surstocks["product_id"].nunique()
        )

    # ONGLET 2 - Gestion des stocks
    with onglet2:

        st.subheader("Questions métier")

        st.write(
            "Sélectionnez une question pour identifier "
            "les références nécessitant votre attention."
        )

        st.caption(
            "Analyse des ventes Web du mois d'octobre "
            "et des stocks au 31 octobre."
        )

        question = st.selectbox(
            "Quelle information souhaitez-vous consulter ?",
            [
                "Quels produits sont en surstock ?",
                "Quels produits sont en stock épuisé ?",
                "Quels produits risquent une rupture de stock ?",
                "Quels produits se vendent peu ?",
                "Quels produits sont en stock sans aucune vente Web ?"
            ],
            index=None,
            placeholder="Sélectionnez une question"
        )

        # Colonnes communes aux réponses
        colonnes = [
            "product_id",
            "post_title",
            "stock_quantity",
            "total_sales",
            "jours_stock",
            "valorisation_stock_euros"
        ]

        # Traitement associé à chaque question
        if question == "Quels produits sont en surstock ?":

            resultat = surstocks.sort_values(
                "valeur_excedentaire",
                ascending=False
            )

            colonnes += [
                "stock_cible",
                "quantite_excedentaire",
                "valeur_excedentaire"
            ]

        elif question == "Quels produits sont en stock épuisé ?":

            resultat = alertes_stock[
                alertes_stock["situation_stock"] == "Stock épuisé"
            ].sort_values("total_sales", ascending=False)

        elif question == "Quels produits risquent une rupture de stock ?":

            resultat = alertes_stock[
                alertes_stock["situation_stock"] == "Risque de rupture"
            ].sort_values("jours_stock")

        elif question == "Quels produits se vendent peu ?":

            resultat = faibles_ventes.sort_values(
                "valorisation_stock_euros",
                ascending=False
            )

        elif question == "Quels produits sont en stock sans aucune vente Web ?":

            resultat = sans_vente.sort_values(
                "valorisation_stock_euros",
                ascending=False
            )

        # Affichage de la réponse
        if question is not None:

            st.metric(
                "Nombre de références concernées",
                resultat["product_id"].nunique()
            )

            tableau = resultat[colonnes].copy()

            # Traduction des noms de colonnes
            tableau = tableau.rename(columns={
                "product_id": "Référence",
                "post_title": "Nom du produit",
                "stock_quantity": "Stock disponible",
                "total_sales": "Ventes Web",
                "jours_stock": "Couverture (jours)",
                "valorisation_stock_euros": "Valeur du stock (€)",
                "stock_cible": "Stock cible",
                "quantite_excedentaire": "Quantité excédentaire",
                "valeur_excedentaire": "Valeur excédentaire (€)"
            })

            st.subheader("Liste détaillée des produits")

            st.dataframe(
                tableau.round(2),
                hide_index=True,
                width="stretch"
            )

    # ONGLET 3 - Analyse des ventes
    with onglet3:

        st.subheader("Analyse des ventes Web")

        st.caption(
            "Ventes du mois d'octobre sur les références "
            "rapprochées entre l'ERP et le Web."
        )

        # Indicateurs de ventes
        chiffre_affaires = analyse_stock["ca_par_article"].sum()
        quantite_vendue = analyse_stock["total_sales"].sum()

        col1, col2 = st.columns(2)

        col1.metric(
            "Chiffre d'affaires Web",
            f"{chiffre_affaires:,.2f} €".replace(",", " ").replace(".", ",")
        )

        col2.metric(
            "Unités vendues",
            f"{quantite_vendue:,.0f}".replace(",", " ")
        )

        # Répartition des ventes par catégorie
        st.subheader("Ventes par type de produit")

        ventes_categories = (
            analyse_stock.assign(
                product_type=analyse_stock["product_type"].fillna("Non renseigné")
            )
            .groupby("product_type")["total_sales"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(
            ventes_categories,
            x_label="Type de produit",
            y_label="Unités vendues"
        )

        # Colonnes des tableaux de ventes
        colonnes_ventes = [
            "product_id",
            "post_title",
            "total_sales",
            "stock_quantity",
            "ca_par_article"
        ]

        noms_colonnes = {
            "product_id": "Référence",
            "post_title": "Nom du produit",
            "total_sales": "Ventes Web",
            "stock_quantity": "Stock disponible",
            "ca_par_article": "Chiffre d'affaires (€)"
        }

        # Top 10 des produits les plus vendus
        st.subheader("Top 10 des produits les plus vendus")

        top_ventes = analyse_stock.nlargest(
            10, "total_sales"
        )[colonnes_ventes]

        st.dataframe(
            top_ventes.rename(columns=noms_colonnes).round(2),
            hide_index=True,
            width="stretch"
        )

        # Top 10 des produits les moins vendus avec stock positif
        st.subheader("10 produits en stock les moins vendus")

        st.caption(
            "Produits ayant enregistré au moins une vente Web. "
            "Les produits sans vente sont accessibles "
            "dans l'onglet Gestion des stocks."
        )

        petites_ventes = analyse_stock[
            (analyse_stock["total_sales"] > 0) &
            (analyse_stock["stock_quantity"] > 0)
        ].sort_values(
            ["total_sales", "valorisation_stock_euros"],
            ascending=[True, False]
        ).head(10)[colonnes_ventes]

        st.dataframe(
            petites_ventes.rename(columns=noms_colonnes).round(2),
            hide_index=True,
            width="stretch"
        )
