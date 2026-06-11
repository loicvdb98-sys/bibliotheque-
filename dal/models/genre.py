from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from dal.models.base import Base
from dal.models.association import livres_genres

class Genre(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False, unique=True)

    livres = relationship(
        "Livre",
        secondary=livres_genres,
        back_populates="genres"
    )

    def __repr__(self):
        return f"<Genre {self.nom}>"
