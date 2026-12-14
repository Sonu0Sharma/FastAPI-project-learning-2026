from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Hii there , greeting from backend server!"


product_list = [
    Product(id=1, name="Phone", description="A Smartphone",price=699.99 ,quantity=50),
    Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product(id=5, name="Ball", description="A tennis ball", price=2.99, quantity=200),
    Product(id=6, name="A4 Sheets", description="A packet of A4 sheets", price=10.99, quantity=800),
    Product(id=4, name="Table", description="A wodden table", price=199.99,quantity=20)
]

# ======================================
# Working directly on a list in python code
# ======================================

# ======================================
# Now Adding the DataBase:

# DB selected - PostgreSQL
# SQLAlchemy - python toolkit and object relation mapper(ORM)
# GUI - Postico 2
# ======================================

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
        


def init_db():
    db = session()
    count = db.query(database_models.Product).count()

    if count == 0:
        for product in product_list:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()

init_db()


@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id:int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "Product not found in inventory"


@app.post("/products")
def add_product(product:Product, db:Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product


# @app.put("/product")
# def update_product(id:int, product:Product):
#     for item in product_list:
#         if item.id == id :
#             item = product
#             return "product updated sucessfully"

#     return "no product fount"

# ISSUE -
# - item = product → changes only the local variable.
# - product_list[index] = product → replaces the actual element in the list.

@app.put("/products/{id}")
def update_product(id:int, product:Product, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated sucessfully"
    else:
        return "no product fount"


@app.delete("/products")
def delete_product(id:int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted sucessfully"
    else:
        return "Product not fount in inventory"






