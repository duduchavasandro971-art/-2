
from database import SessionLocal
from models import Book


# 1. CREATE - წიგნის დამატება
def add_book(title, author, published_year):
    db = SessionLocal()

    try:
        new_book = Book(
            title=title,
            author=author,
            published_year=published_year
        )

        db.add(new_book)
        db.commit()
        db.refresh(new_book)

        print(f"Book added successfully: {new_book.title}")

    except Exception as e:
        db.rollback()
        print("Error adding book:", e)

    finally:
        db.close()


# 2. READ - ხელმისაწვდომი წიგნები
def get_available_books():
    db = SessionLocal()

    try:
        books = db.query(Book).filter(
            Book.is_available == True
        ).all()

        print("\nAvailable books:")

        for book in books:
            print(book.id, book.title, book.author)

        return books

    finally:
        db.close()


# 3. READ - ავტორის მიხედვით ძიება
def find_books_by_author(author):
    db = SessionLocal()

    try:
        books = db.query(Book).filter(
            Book.author.ilike(f"%{author}%")
        ).all()

        print(f"\nBooks by author: {author}")

        for book in books:
            print(book.id, book.title, book.author)

        return books

    finally:
        db.close()


# 4. READ - ყველა წიგნის ჩვენება
def get_all_books():
    db = SessionLocal()

    try:
        books = db.query(Book).all()

        print("\nAll books:")

        for book in books:
            print(
                f"ID: {book.id} | "
                f"Title: {book.title} | "
                f"Author: {book.author} | "
                f"Year: {book.published_year} | "
                f"Available: {book.is_available}"
            )

        return books

    finally:
        db.close()


# 5. UPDATE - წიგნის სესხება
def borrow_book(book_id):
    db = SessionLocal()

    try:
        book = db.query(Book).filter(
            Book.id == book_id
        ).first()

        if book is None:
            print("Book not found!")
            return

        if not book.is_available:
            print("Book is already borrowed!")
            return

        book.is_available = False

        db.commit()

        print(f"Book borrowed successfully: {book.title}")

    except Exception as e:
        db.rollback()
        print("Error borrowing book:", e)

    finally:
        db.close()


# 6. DELETE - წიგნის წაშლა
def delete_book(book_id):
    db = SessionLocal()

    try:
        book = db.query(Book).filter(
            Book.id == book_id
        ).first()

        if book is None:
            print("Book not found!")
            return

        db.delete(book)
        db.commit()

        print(f"Book deleted successfully: {book.title}")

    except Exception as e:
        db.rollback()
        print("Error deleting book:", e)

    finally:
        db.close()
