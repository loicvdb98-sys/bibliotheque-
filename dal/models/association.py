from sqlalchemy import Table, Column, Integer, ForeignKey
from dal.models.base import Base

livres_genres = Table(
    "livres_genres",
    Base.metadata,
    Column("livre_id", Integer, ForeignKey("livres.id"), primary_key=True),
    Column("genre_id", Integer, ForeignKey("genres.id"), primary_key=True)
)
