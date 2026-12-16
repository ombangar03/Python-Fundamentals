from fastapi import FastAPI, status, HTTPException

from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

# @app.get("/users")
# def home():
#     return {"message": "Welcome to the FastAPI application."}


"""1. app.get("/") registers the URL / as a GET route.
2. The decorator associates the home() function with that route.
3. When a client sends a GET request to /, FastAPI executes home().
4. FastAPI converts the returned dictionary into a JSON response."""

"""
HTTP methods: 

GET: Retrieve Data
POST: Create Data
PUT: Replace/Update
PATCH: Partially update data
DELETE: Delete the data.

Interview tip:
- PUT generally replaces the resource representation.
- PATCH applies partial modifications to a resource.

"""

# I want you to add a POST endpoint.

# Here are your requirements:
# 1. Create an endpoint at /users.
# 2. Use the POST method.
# 3. Create a function named create_user.
# 4. For now, return this response:

# @app.post("/users/{user_id}")  #user_id represents dynamic path parameter
# def create_user(user_id: int):
#     return {
#         "user_id": user_id,
#         "message": "User Created successfully."
#     }

# path parameter: A path parameter is a variable part of the URL.("/users/{user_id}")
# Query parameters: are optional or required values passed in the URL after a question mark (?) to filter, 
# search, sort or customize the requested data.

#A request body is the data sent by the client to the server as part of an HTTP request, commonly used when creating or updating resources.

"""What are path parameters?
Path parameters are variable values included directly 
in a URL path to identify a specific resource"""

"""When a client provides an invalid value for a path parameter declared as an integer,
FastAPI automatically performs validation using its type annotations. 
If validation fails, it returns a 422 response with error details, 
and the endpoint function is not executed."""

#path parameter
# @app.get("/employees/{employee_id}")
# def get_employee(employee_id: int):
#     return {
#         "employee_id": employee_id,
#         "message": "Employee created succuessfully."
#     }

#query parameter: GET /employees?city=Mumbai

# @app.get("/employees")
# def get_employees(department: str | None = None):
#     return {
#         "department": department,
#         "message": "Employee fetched successfully."
#     }


"""FastAPI examines the function parameters and the route definition.
- If a parameter appears inside the route path, FastAPI treats it as a path parameter.
- If a simple parameter (like str, int, or float) is not present in the route path, 
FastAPI generally treats it as a query parameter.
- If a parameter is a Pydantic model, FastAPI generally treats it as a request body."""

# Multiple Query Parameters
# @app.get("/products")
# def get_products(category: str, min_price: float):
#     return {
#         "category": category,
#         "min_price": min_price,
#     }

#Pydantic
# A Python library for data validation and parsing using type annotations.
# Pydantic checks whether the incoming data follows the structure and types we've defined.


# Advanced Field Validation using Pydantic
# Numeric validation
# Constraint	                     Meaning	                            Example
# gt	                            Greater than	                                                      gt=0
# ge	                            Greater than or equal to	                                           ge=0
# lt	                             Less than	                                                           lt=100
# le	                             Less than or equal to	                                                le=100

# class Products(BaseModel):
#     name: str = Field(min_length=3)
#     price: float = Field(gt=0)
#     quantity: int = Field(ge=0)
#     rating: float = Field(ge=1, le=5)


# @app.post("/products", status_code=status.HTTP_201_CREATED)
# def create_product(products: Products):
#     return {
#         "message": "Product created successfully.",
#         "product": products
#     }


class Employees(BaseModel):
    name: str = Field(min_length=3)
    email: EmailStr
    department:  str | None = None
    # age: int | None = None
    # is_active: bool = True

#repsonse model:
# So far, we've learned how to receive and validate incoming data using Pydantic.
# But what if we also want to control the structure of the data returned by our API?
# That's where Response Models come in.

# class EmployeeResponse(BaseModel):
#     id: int
#     name: str
#     email: EmailStr
#     department: str 

# @app.post(
#     "/employees", 
#     status_code=status.HTTP_201_CREATED,
#     response_model = EmployeeResponse
# )
# def create_employee(employee: Employee):
#     return {
#         "id": 101,
#         "name": employee.name,
#         "email": employee.email,
#         "department": employee.department,
#         "password": "secret123",
#         "salary": 45000
#         # "message": "Employee created successfully.",
        
#     }


# Optional Fields and Default Values in Pydantic

#PUT and PATCH endpoints
# - PUT – Full resource replacement.
# - PATCH – Partial resource modification.
# - DELETE – Removing a resource.
# - Handling 404 errors when a resource doesn't exist

# PUT replaces the employee's editable resource representation with the supplied data.

# PATCH – Partial modification

employees = {
    101: {
        "id": 101,
        "name": "Om",
        "email": "om@gmail.com",
        "department": "Engineering"
    },
    102: {
        "id": 102,
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "department": "HR"
    }
}

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    
    if employee_id not in employees:
        raise HTTPException(
            status_code=404, 
            detail="Employee not found"
        )
        
    return employees[emplyee_id]

# PUT: Update an entire employee record
# cenario: Employee 101 wants to update their complete details.

# Your task:
# 1. Use the PUT method.
# 2. Route: /employees/{employee_id}
# 3. Accept the complete employee details using a Pydantic model.
# 4. Check whether the employee exists.
# 5. If not, raise HTTP 404.
# 6. If found, replace the existing employee record with the new details.

@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employees):

    if employee_id not in employees:
        raise HTTPException(
            status_code=404,   
            detail="Employee not found."  
        )

    employees[employee_id] = {
    "id": employee_id,
    "name": employee.name,
    "email": employee.email,
    "department": employee.department
    }

    return employees[employee_id]