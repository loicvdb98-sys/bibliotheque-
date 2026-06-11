from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from dal.models.base import Base

class DetailsLivre(Base):
    __tablename__ = "details_livre"

    id = Column(Integer, primary_key=True)
    resume = Column(String(500))
    pages = Column(Integer)
    note = Column(Integer)

    livre_id = Column(Integer, ForeignKey("livres.id"), unique=True)
    livre = relationship("Livre", back_populates="details")

    def __repr__(self):
        return f"<DetailsLivre pages={self.pages}>"
