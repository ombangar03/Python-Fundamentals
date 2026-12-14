from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def home():
    return {"message": "Welcome to the FastAPI application."}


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

@app.post("/users")
def create_user():
    return {"message": "User Created successfully."}

# path parameter: A path parameter is a variable part of the URL.("/users/{user_id}")
# Query parameters: are optional or required values passed in the URL after a question mark (?) to filter, 
# search, sort or customize the requested data.
