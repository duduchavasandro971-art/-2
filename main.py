
from database import engine, Base, SessionLocal
from models import Book

from crud import (
    add_book,
    get_available_books,
    find_books_by_author,
    get_all_books,
    borrow_book,
    delete_book
)


# ცხრილის შექმნა
Base.metadata.create_all(bind=engine)


# 5 წიგნის დამატება
db = SessionLocal()

try:
    if db.query(Book).count() == 0:

        add_book("ვეფხისტყაოსანი", "შოთა რუსთაველი", 1712)
        add_book("ჯაყოს ხიზნები", "მიხეილ ჯავახიშვილი", 1924)
        add_book("დიდოსტატის მარჯვენა", "კონსტანტინე გამსახურდია", 1939)
        add_book("ალუდა ქეთელაური", "ვაჟა-ფშაველა", 1888)
        add_book("ოთარაანთ ქვრივი", "ილია ჭავჭავაძე", 1887)

finally:
    db.close()


# ყველა წიგნის გამოტანა
get_all_books()


# ხელმისაწვდომი წიგნების გამოტანა
get_available_books()


# ავტორის მიხედვით ძიება
find_books_by_author("ილია ჭავჭავაძე")


print("\nProgram finished successfully!")
