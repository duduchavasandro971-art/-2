
from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    published_year = Column(Integer)
    is_available = Column(Boolean, default=True)

    def __repr__(self):
        return f"Book(id={self.id}, title='{self.title}', author='{self.author}')"
