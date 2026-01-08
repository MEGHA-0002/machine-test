#  Book Management API

A backend REST API built using Django and MongoDB for managing books with secure authentication.



# Tech Stack

* Python
* Django 4.2
* Django REST Framework (DRF)
* MongoDB
* PyMongo




# Features

* User Signup & Login
* Token-based Authentication
* Get Logged-in User Details
* Create, Read & Delete Books
* Filter Books by Genre
* Owner-only Delete Access
* MongoDB Integration (NoSQL)
* UUID-based Book IDs



## 🔐 Authentication

For protected endpoints, include the token in request headers:


Authorization: Token 27f0e06a20923560c452a3a3e483be1d773c68cf




# API Endpoints

# User Signup

**POST** `/auth/signup/`

**Request Body**

```json
{
  "email": "test@gmail.com",
  "password": "1234"
}
```

---

## User Login

**POST** `/auth/login/`

**Request Body**

```json
{
  "email": "test@gmail.com",
  "password": "1234"
}


## Get Logged-in User

**GET** `/auth/me/`


##Create Book

**POST** `/books/`



## List All Books

**GET** `/books/`

---

## Filter Books by Genre

**GET** `/books/?genre=fiction`

---

## Get Book by ID

**GET** `/books/<book_id>/`

---

##Delete Book

**DELETE** `/books/<book_id>/`

 Only the **owner** of the book can delete it

---

