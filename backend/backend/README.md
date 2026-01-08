Book Management API:

This is a backend API built using Django REST Framework and MongoDB.  
It provides authentication and CRUD operations for managing books.

This project was developed as part of a backend machine test.

Technology Used:

- Python  
- Django 4.2  
- Django REST Framework  
- MongoDB  
- pymongo  
- DRF Token Authentication  

Features:

- User Signup  
- User Login  
- Token-based Authentication  
- Get Logged-in User  
- Create Book  
- List Books  
- Filter Books by Genre  
- Get Book by ID  
- Delete Book (Owner Only)  
- MongoDB Integration  
- UUID-based IDs


Signup:
POST /auth/signup/

Request:
```json
{
  "email": "test@gmail.com",
  "password": "1234"
}
