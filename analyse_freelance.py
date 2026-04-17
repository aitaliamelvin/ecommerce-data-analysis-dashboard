import pandas as pd
import matplotlib.pyplot as plt
import os
dossier = os.path.dirname(__file__)
fichier = os.path.join(dossier, "data.csv")
images_path = os.path.join(dossier, "images")
os.makedirs(images_path, exist_ok=True)

# Chargement des données
df = pd.read_csv(fichier)
print(df.head())

# Nettoyage
df = df.dropna(subset=["CustomerID"])
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

# Conversion date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Création du chiffre d'affaires
df["CA"] = df["Quantity"] * df["UnitPrice"]

print("\n----- KPI GLOBAUX -----")

# Chiffre d'affaires total = performance globale du business
ca_total = df["CA"].sum()

# Nombre de commandes = volume d'activité
nb_commandes = df["InvoiceNo"].nunique()

# Nombre de clients = taille de la base client
nb_clients = df["CustomerID"].nunique()

# Panier moyen = valeur moyenne par commande
panier_moyen = ca_total / nb_commandes

print(f"\nCA total : {ca_total:.2f}")
print(f"Nombre de commandes : {nb_commandes}")
print(f"Nombre de clients : {nb_clients}")
print(f"Panier moyen : {panier_moyen:.2f}")

print("\n----- ANALYSE -----")

print("\nLe chiffre d'affaires global permet d’évaluer la performance globale du business.")
print("Le panier moyen permet de comprendre la valeur des commandes.")

print("\n----- ANALYSE PRODUITS -----")

# CA par produit = chiffre d'affaires généré par produit
ca_produits = df.groupby("Description")["CA"].sum().sort_values(ascending=False)

# Top 10 produits par CA
top_produits_ca = ca_produits.head(10)

print("\nTop 10 produits par chiffre d'affaires :")
print(top_produits_ca)

# Quantité vendue par produit = volume de vente
quantite_produits = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False)

# Top 10 produits les plus vendus
top_produits_quantite = quantite_produits.head(10)

print("\nTop 10 produits les plus vendus :")
print(top_produits_quantite)

print("\n----- GRAPHE TOP PRODUITS -----")

top_produits_ca.plot(kind="bar")
plt.title("Top 10 produits par chiffre d'affaires")
plt.xlabel("Produits")
plt.ylabel("Chiffre d'affaires")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig(os.path.join(images_path,"top_produits.png"))
plt.show()

print("\n----- INSIGHTS PRODUITS -----")

print("\nCertains produits génèrent un fort chiffre d'affaires malgré un volume de vente plus faible, ce qui peut indiquer des produits premium.")
print("Les produits les plus vendus ne sont pas forcément les plus rentables.")

print("\n----- ANALYSE CLIENTS -----")

# CA par client = chiffre d'affaires généré par chaque client
ca_clients = df.groupby("CustomerID")["CA"].sum().sort_values(ascending=False)

# Top 10 clients
top_clients = ca_clients.head(10)

print("\nTop 10 clients par chiffre d'affaires :")
print(top_clients)


# Nombre de commandes par client = fidélité
commandes_clients = df.groupby("CustomerID")["InvoiceNo"].nunique().sort_values(ascending=False)

print("\nClients les plus actifs (nombre de commandes) :")
print(commandes_clients.head(10))

# Analyse de concentration du CA
ca_total = ca_clients.sum()

top_20 = ca_clients.head(int(len(ca_clients) * 0.2)).sum()

part_top_20 = (top_20 / ca_total) * 100

print(f"\nLes 20% meilleurs clients génèrent {part_top_20:.2f}% du chiffre d'affaires.")

print("\n----- GRAPHE TOP CLIENTS -----")

top_clients.head(10).plot(kind="bar")
plt.title("Top 10 clients par chiffre d'affaires")
plt.xlabel("Clients")
plt.ylabel("Chiffre d'affaires")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(images_path, "top_clients.png"))
plt.show()

print("\n----- INSIGHTS CLIENTS -----")

print("\nUne part importante du chiffre d'affaires est générée par un nombre limité de clients.")
print("Ces clients sont à forte valeur et doivent être fidélisés.")
print("Le développement de la base client pourrait permettre d'augmenter le chiffre d'affaires global.")

print("\n----- ANALYSE GÉOGRAPHIQUE -----")

# CA par pays = chiffre d'affaires généré par pays
ca_pays = df.groupby("Country")["CA"].sum().sort_values(ascending=False)

print("\nTop 10 pays par chiffre d'affaires :")
print(ca_pays.head(10))

# Nombre de commandes par pays = activité par pays
commandes_pays = df.groupby("Country")["InvoiceNo"].nunique().sort_values(ascending=False)

print("\nTop 10 pays par nombre de commandes :")
print(commandes_pays.head(10))

# Analyse de concentartion du CA par pays
ca_total = df["CA"].sum()

part_pays = (ca_pays / ca_total) * 100

print("\nPart du chiffre d'affaires par pays :")
print(part_pays.head(10))

print("\n----- GRAPHE CA PAR PAYS -----")

top_pays = ca_pays.head(10)

top_pays.plot(kind="bar")
plt.title("Top 10 pays par chiffre d'affaires")
plt.xlabel("Pays")
plt.ylabel("Chiffre d'affaires")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(images_path, "ca_pays.png"))
plt.show()

print("\n----- INSIGHTS GÉOGRAPHIQUES -----")

print("\nLe chiffre d'affaires est concentré sur certains pays clés.")
print("Ces marchés représentent des opportunités stratégiques de développement.")
print("Une diversification géographique pourrait réduire la dépendance à un seul marché.")

print("\n----- ANALYSE TEMPORELLE -----")

# Création d'une colonne mois = permet d’analyser l’évolution dans le temps
df["mois"] = df["InvoiceDate"].dt.to_period("M")

# Chiffre d'affaires par mois = évolution globale du business
ca_mensuel = df.groupby("mois")["CA"].sum().sort_index()

print("\nChiffre d'affaires par mois :")
print(ca_mensuel)

# Nombre de commandes par mois = volume d’activité dans le temps
commandes_mensuelles = df.groupby("mois")["InvoiceNo"].nunique().sort_index()

print("\nNombre de commandes par mois :")
print(commandes_mensuelles)

# Analyse de la croissance = variation du CA mois par mois
croissance = ca_mensuel.pct_change() * 100

print("\nCroissance mensuelle (%) :")
print(croissance)

print("\n----- GRAPHE ÉVOLUTION CA -----")

ca_mensuel.plot(kind="line")
plt.title("Évolution du chiffre d'affaires")
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires")
plt.tight_layout()
plt.savefig(os.path.join(images_path, "evolution_ca.png"))
plt.show()

print("\n----- INSIGHTS TEMPORELS -----")

print("\nL'analyse mensuelle permet d'identifier les périodes de forte activité.")
print("Les pics de ventes peuvent indiquer une saisonnalité ou des événements spécifiques.")
print("Une croissance régulière est un indicateur positif pour le business.")
print("Des baisses peuvent signaler des problèmes ou des opportunités d'amélioration.")

print("\n----- CONCLUSION & RECOMMANDATIONS -----")

print("\n1. Le chiffre d'affaires est concentré sur certains produits clés.")
print("→ Recommandation : mettre en avant ces produits et optimiser leur stock.")

print("\n2. Une part importante du chiffre d'affaires est générée par un nombre limité de clients.")
print("→ Recommandation : fidéliser ces clients (offres personnalisées, programmes de fidélité).")

print("\n3. Certains pays génèrent une grande partie du chiffre d'affaires.")
print("→ Recommandation : renforcer les actions marketing sur ces marchés.")

print("\n4. L'analyse temporelle montre des variations d'activité selon les périodes.")
print("→ Recommandation : adapter les campagnes marketing et la gestion des stocks en fonction des périodes fortes.")

print("\n5. Certains produits sont très vendus mais peu rentables.")
print("→ Recommandation : ajuster les prix ou mettre en avant les produits à forte marge.")