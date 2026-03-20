# Manual API Testing Project

A professional demonstration of manual API testing using Python's **requests** library. This project showcases CRUD operations, response validation, and query parameter handling for RESTful APIs.

API used: [https://dummyjson.com/products](https://dummyjson.com/products)

---

## Key Features

- **GET**: Retrieve all products or a product by ID  
- **POST**: Add new products  
- **PUT**: Fully update existing products  
- **PATCH**: Partially update product fields  
- **DELETE**: Remove products by ID  
- **GET with Query Parameters**: Pagination using `skip` & `limit`

---

## Endpoints Overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/products` | List all products |
| GET    | `/products/{id}` | Retrieve product by ID |
| POST   | `/products/add` | Create a new product |
| PUT    | `/products/{id}` | Full update of a product |
| PATCH  | `/products/{id}` | Partial update of a product |
| DELETE | `/products/{id}` | Delete a product |
| GET    | `/products?skip=&limit=` | Fetch paginated products |

---
