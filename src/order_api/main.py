"""
FastAPI application entry point for order_api.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from order_api.api.v1.endpoints import ninos

app = FastAPI(
    title="Order API",
    description="API for managing orders and Binary Search Tree for kids",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Welcome to Order API"}


@app.get("/hello")
async def hello():
    """Hello world endpoint."""
    return {"message": "Hello world"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


# Include routers
app.include_router(ninos.router, prefix="/api/v1")


# Test comment
