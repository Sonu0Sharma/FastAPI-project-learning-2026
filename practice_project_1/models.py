# this models file is for pydantic

from pydantic import BaseModel, Field



# without pydantic      -   these datatypes will be shown as grey placeholders only, while entering 
# input even wrong datatype will be accepted 

# class Product:
#     def __init__(self, id: int, name:str, discription:str, price:float, quantity:int):
#         self.id = id
#         self.name = name
#         self.discription = discription
#         self.price = price 
#         self.quantity = quantity



# here with pydantic basemodel , entering wrong datatype will not be accepted

# class Product(BaseModel):
#     id :int
#     name :str
#     discription :str
#     price :float
#     quantity :int



# here we also do edge case handling using feild, gt=0 (greater than 0), ge=0 (greater than and equal to 0)



class Product(BaseModel):
    id: int = Field(gt=0)
    name: str
    description: str
    price: float = Field(ge=0)
    quantity: int = Field(ge=0)