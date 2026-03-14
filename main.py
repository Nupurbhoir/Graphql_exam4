from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from schema import schema

# Create FastAPI app
app = FastAPI()

# Create GraphQL router
graphql_app = GraphQLRouter(schema)

# Add GraphQL endpoint
app.include_router(graphql_app, prefix="/graphql")
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from schema import schema

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Pet Adoption GraphQL API is running"}

graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")