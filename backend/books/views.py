from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from backend.mongo import books_collection
from uuid import uuid4
from datetime import datetime


class BookCreateView(APIView):
    # Protected endpoint to create a new book for the logged-in user
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Extract book details from request body
        title = request.data.get("title")
        author = request.data.get("author")
        genre = request.data.get("genre")

        # Validate required fields
        if not title or not author:
            return Response(
                {"error": "Title and author are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Prepare book document with ownership and timestamp
        book = {
            "id": str(uuid4()),
            "title": title,
            "author": author,
            "genre": genre,
            "user_id": request.user.username,
            "created_at": datetime.utcnow()
        }

        # Insert book record into MongoDB
        books_collection.insert_one(book)

        return Response(
            {"message": "Book created successfully"},
            status=status.HTTP_201_CREATED
        )


class BookListView(APIView):
    # Protected endpoint to list all books with optional genre filtering
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Read optional genre filter from query parameters
        genre = request.GET.get("genre")

        # Build MongoDB query dynamically
        query = {}
        if genre:
            query["genre"] = genre

        # Fetch books and exclude MongoDB internal _id field
        books = list(books_collection.find(query, {"_id": 0}))

        return Response(books)


class BookDetailView(APIView):
    # Protected endpoint to fetch a single book by its ID
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        # Retrieve book details using UUID
        book = books_collection.find_one({"id": id}, {"_id": 0})

        # Handle case where book does not exist
        if not book:
            return Response(
                {"error": "Book not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(book, status=status.HTTP_200_OK)


class BookDeleteView(APIView):
    # Protected endpoint to delete a book (owner only)
    permission_classes = [IsAuthenticated]

    def delete(self, request, id):
        # Fetch book to validate existence and ownership
        book = books_collection.find_one({"id": id})

        # Handle case where book does not exist
        if not book:
            return Response(
                {"error": "Book not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Ensure only the creator of the book can delete it
        if book["user_id"] != request.user.username:
            return Response(
                {"error": "You are not allowed to delete this book"},
                status=status.HTTP_403_FORBIDDEN
            )

        # Delete book from MongoDB
        books_collection.delete_one({"id": id})

        return Response(
            {"message": "Book deleted successfully"},
            status=status.HTTP_200_OK
        )
