from fastapi import FastAPI, Depends, HTTPException;
from db import SessionLocal, engine;
from sqlalchemy.orm import Session;
from typing import List;
from uuid import UUID;
import product_schema;
import schema;

schema.Base.metadata.create_all(bind=engine);

app = FastAPI(
    title="Products APIs",
    description="Full Stack RestFul Products APIs",
    version="1.0.0"
);

def get_db():
    db = SessionLocal();
    try:
        yield db;
    finally:
        db.close();

@app.post("/products", response_model=product_schema.ProductResponse, tags=["Products"])
def create_product(product: product_schema.ProductCreate, db: Session = Depends(get_db)):
    db_product = schema.Product(**product.model_dump());
    db.add(db_product);
    db.commit();
    db.refresh(db_product);
    return db_product;

@app.get("/products", response_model=List[product_schema.ProductResponse], tags=["Products"])
def get_products(db: Session = Depends(get_db)):
    return db.query(schema.Product).all();

@app.get("/products/{product_id}", response_model=product_schema.ProductResponse, tags=["Products"])
def get_product(product_id: UUID, db: Session = Depends(get_db)):
    product = db.query(schema.Product).filter(schema.Product.id == product_id).first();

    if not product:
        raise HTTPException(status_code=404, detail="Product Not Found");
        
    return product;

@app.put("/products/{product_id}", response_model=product_schema.ProductResponse, tags=["Products"])
def update_product(product_id: UUID, updated_data: product_schema.ProductUpdate, db: Session = Depends(get_db)):
    product = db.query(schema.Product).filter(schema.Product.id == product_id).first();

    if not product:
        raise HTTPException(status_code=404, detail="Product Not Found");

    for key, value in updated_data.model_dump(exclude_unset=True).items():
        setattr(product, key, value);

    db.commit();
    db.refresh(product);
    return product;

@app.delete("/products/{product_id}", tags=["Products"])
def delete_product(product_id: UUID, db: Session = Depends(get_db)):
    product = db.query(schema.Product).filter(schema.Product.id == product_id).first();

    if not product:
        raise HTTPException(status_code=404, detail="Product Not Found");

    db.delete(product);
    db.commit();
    return {"message": "Product Deleted Successfully"};