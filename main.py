from dal.database import init_db, get_session
from dal.models.auteur import Auteur
from dal.models.livre import Livre

def menu():
    init_db()
    session = get_session()

    while True:
        print("\n--- MENU BIBLIOTHÈQUE ---")
        print("1. Créer un livre")
        print("2. Lister les livres")
        print("0. Quitter")

        choix = input("Choix : ")

        if choix == "1":
            creer_livre(session)
        elif choix == "2":
            lister_livres(session)
        elif choix == "0":
            break

def creer_livre(session):
    titre = input("Titre du livre : ")
    nom_auteur = input("Nom de l'auteur : ")

    auteur = Auteur(nom=nom_auteur)
    livre = Livre(titre=titre, auteur=auteur)

    session.add(livre)
    session.commit()
    print("📘 Livre créé.")

def lister_livres(session):
    livres = session.query(Livre).all()
    for l in livres:
        print(f"{l.id} - {l.titre} ({l.auteur.nom})")

if __name__ == "__main__":
    menu()
