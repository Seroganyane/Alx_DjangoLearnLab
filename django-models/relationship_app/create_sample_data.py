import os
import sys
import django

# Add the project directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_models.settings')
django.setup()

from relationship_app.models import Author, Book, Library, Librarian


def create_sample_data():
    """Create sample data for testing queries."""
    print("Creating sample data...\n")
    
    # Create authors
    author1 = Author.objects.create(name="J.K. Rowling")
    author2 = Author.objects.create(name="George Orwell")
    author3 = Author.objects.create(name="Jane Austen")
    print(f"Created authors: {author1.name}, {author2.name}, {author3.name}")
    
    # Create books
    book1 = Book.objects.create(title="Harry Potter and the Philosopher's Stone", author=author1)
    book2 = Book.objects.create(title="Harry Potter and the Chamber of Secrets", author=author1)
    book3 = Book.objects.create(title="1984", author=author2)
    book4 = Book.objects.create(title="Animal Farm", author=author2)
    book5 = Book.objects.create(title="Pride and Prejudice", author=author3)
    print(f"Created {Book.objects.count()} books")
    
    # Create libraries
    library1 = Library.objects.create(name="Central Library")
    library2 = Library.objects.create(name="City Library")
    print(f"Created libraries: {library1.name}, {library2.name}")
    
    # Add books to libraries
    library1.books.add(book1, book2, book3, book5)
    library2.books.add(book3, book4, book5)
    print(f"Added books to libraries")
    
    # Create librarians
    librarian1 = Librarian.objects.create(name="Alice Johnson", library=library1)
    librarian2 = Librarian.objects.create(name="Bob Smith", library=library2)
    print(f"Created librarians: {librarian1.name}, {librarian2.name}")
    
    print("\nSample data created successfully!")


if __name__ == "__main__":
    # Clear existing data (optional)
    print("Clearing existing data...")
    Librarian.objects.all().delete()
    Library.objects.all().delete()
    Book.objects.all().delete()
    Author.objects.all().delete()
    print("Existing data cleared.\n")
    
    # Create new sample data
    create_sample_data()
