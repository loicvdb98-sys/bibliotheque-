from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from dal.models.base import Base
from dal.models.association import livres_genres

class Livre(Base):
    __tablename__ = "livres"

    id = Column(Integer, primary_key=True)
    titre = Column(String(200), nullable=False)

    # Relation 1:N → Auteur
    auteur_id = Column(Integer, ForeignKey("auteurs.id"), nullable=False)
    auteur = relationship("Auteur", back_populates="livres")

    # Relation 1:1 → DetailsLivre
    details = relationship(
        "DetailsLivre",
        back_populates="livre",
        uselist=False,
        cascade="all, delete"
    )

    # Relation N:N → Genres
    genres = relationship(
        "Genre",
        secondary=livres_genres,
        back_populates="livres"
    )

    def __repr__(self):
        return f"<Livre {self.titre}>"
