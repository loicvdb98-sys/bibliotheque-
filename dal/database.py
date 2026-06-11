from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from dal.models.base import Base

# ⚠️ IMPORTS DES MODÈLES (OBLIGATOIRE)
from dal.models.auteur import Auteur
from dal.models.livre import Livre
from dal.models.details_livre import DetailsLivre
from dal.models.genre import Genre
from dal.models.association import livres_genres

SERVER = r"MSI\DATAVIZ"
DATABASE = "bibliotheque"

CONNECTION_STRING = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes"
)

engine = create_engine(CONNECTION_STRING, echo=False)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

def get_session():
    return SessionLocal()

def init_db(delete=False):
    if delete:
        Base.metadata.drop_all(bind=engine)
        print("❌ Tables supprimées.")

    Base.metadata.create_all(bind=engine)
    print("✅ Tables créées / mises à jour.")

def test_connexion():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            print("✅ Connexion OK")
    except Exception as e:
        print("❌ Erreur :", e)
