from fastapi import FastAPI

app = FastAPI(
    title="Sample Static API",
    description="A simple FastAPI project with five static GET API responses.",
    version="1.0.0",
)


@app.get("/", tags=["Health"])
def read_root():
    """Return a welcome message for the API."""
    return {
        "message": "Welcome to the Sample Static API",
        "docs": "/docs",
        "status": "running",
    }


@app.get("/api/users", tags=["Users"])
def get_users():
    """Return sample users."""
    return {
        "users": [
            {"id": 1, "name": "Aarav Sharma", "email": "aarav@example.com"},
            {"id": 2, "name": "Meera Patel", "email": "meera@example.com"},
            {"id": 3, "name": "Rohan Gupta", "email": "rohan@example.com"},
        ]
    }


@app.get("/api/products", tags=["Products"])
def get_products():
    """Return sample products."""
    return {
        "products": [
            {"id": 101, "name": "Wireless Mouse", "price": 799, "currency": "INR"},
            {"id": 102, "name": "Mechanical Keyboard", "price": 2499, "currency": "INR"},
            {"id": 103, "name": "USB-C Hub", "price": 1599, "currency": "INR"},
        ]
    }


@app.get("/api/orders", tags=["Orders"])
def get_orders():
    """Return sample orders."""
    return {
        "orders": [
            {"id": "ORD-1001", "user_id": 1, "total": 3298, "status": "confirmed"},
            {"id": "ORD-1002", "user_id": 2, "total": 1599, "status": "shipped"},
        ]
    }


@app.get("/api/status", tags=["Status"])
def get_status():
    """Return static application status."""
    return {
        "service": "sample-static-api",
        "environment": "development",
        "healthy": True,
        "uptime": "static-demo",
    }

