from fastapi import FastAPI, HTTPException
import sqlite3
from pydantic import BaseModel

app = FastAPI(title="Product Service")

class Product(BaseModel):
    name: str
    price: float

def init_db():
    conn = sqlite3.connect("products.db")
    conn.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price REAL)")
    conn.commit()
    conn.close()

init_db()

@app.post("/products/")
def create_product(product: Product):
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", (product.name, product.price))
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    return {"id": product_id, "name": product.name, "price": product.price}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, price FROM products WHERE id = ?", (product_id,))
    product = cursor.fetchone()
    conn.close()
    if product:
        return {"id": product[0], "name": product[1], "price": product[2]}
    raise HTTPException(status_code=404, detail="Product not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)