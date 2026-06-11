from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from dal.models.base import Base

class Auteur(Base):
    __tablename__ = "auteurs"

    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)
    pays = Column(String(100))

    # Relation 1:N → Livres
    livres = relationship("Livre", back_populates="auteur")

    def __repr__(self):
        return f"<Auteur {self.nom}>"
