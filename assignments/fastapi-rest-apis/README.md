# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI that creates, reads, updates, and deletes book records while practicing routes, Pydantic models, validation, and HTTP responses.

## 📝 Tasks

### 🛠️ Create the API and Basic Routes

#### Description
Set up a FastAPI application and add routes that demonstrate how clients send requests and receive responses.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application.
- Provide a `GET /` route that returns a welcome message.
- Provide a `GET /health` route that returns a health status.
- Store book records in an in-memory list.
- Run locally with `uvicorn main:app --reload`.

### 🛠️ Implement Book CRUD Operations

#### Description
Create Pydantic models and routes that allow clients to list, retrieve, create, update, and delete books.

#### Requirements
Completed program should:

- Define a Pydantic model for creating and updating a book.
- Provide `GET /books` to return all books.
- Provide `GET /books/{book_id}` to return one book.
- Provide `POST /books` to create and add a book.
- Provide `PUT /books/{book_id}` to replace an existing book.
- Provide `DELETE /books/{book_id}` to remove an existing book.
- Assign each newly created book a unique integer ID.

### 🛠️ Validate Requests and Handle Errors

#### Description
Improve the API with field validation and clear responses for invalid requests or missing books.

#### Requirements
Completed program should:

- Require a non-empty book title and author.
- Require the publication year to be a positive integer.
- Return an appropriate HTTP error for an unknown book ID.
- Return a success status for creating a book.
- Test at least one successful request and one invalid request using `/docs`, Swagger UI, or `curl`.
