from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config import settings
from database import Product, CartItem, create_tables, get_db


class ProductCreateDTO(BaseModel):
    name: str
    price: float
    stock: int = 0


class ProductUpdateDTO(BaseModel):
    name: str
    price: float
    stock: int = 0
    description: str | None = None


class ProductDTO(BaseModel):
    id: int
    name: str
    price: float
    stock: int
    description: str | None = None


class CartItemCreateDTO(BaseModel):
    product_id: int
    quantity: int = 1


class CartItemUpdateDTO(BaseModel):
    quantity: int


class CartItemDTO(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: ProductDTO

    class Config:
        from_attributes = True


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # 04_market dev server
        "http://localhost:5174",  # 05_design dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/products/", response_model=List[ProductDTO])
async def get_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product))
    products = result.scalars().all()
    return products


@app.get("/products/{product_id}", response_model=ProductDTO)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/products/", response_model=ProductDTO)
async def create_product(product: ProductCreateDTO, db: AsyncSession = Depends(get_db)):
    db_product = Product(name=product.name, price=product.price, stock=product.stock)
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product


@app.put("/products/{product_id}", response_model=ProductDTO)
async def update_product(product_id: int, product: ProductUpdateDTO, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == product_id))
    db_product = result.scalar_one_or_none()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name
    db_product.price = product.price
    db_product.stock = product.stock
    db_product.description = product.description
    await db.commit()
    await db.refresh(db_product)

    return db_product

@app.delete("/products/{product_id}")
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == product_id))
    db_product = result.scalar_one_or_none()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    await db.delete(db_product)
    await db.commit()
    return {"detail": "Product deleted successfully"}


# Cart endpoints
@app.get("/cart/", response_model=List[CartItemDTO])
async def get_cart_items(db: AsyncSession = Depends(get_db)):
    from sqlalchemy.orm import selectinload
    result = await db.execute(
        select(CartItem).options(selectinload(CartItem.product))
    )
    cart_items = result.scalars().all()
    return cart_items


@app.post("/cart/", response_model=CartItemDTO)
async def add_to_cart(cart_item: CartItemCreateDTO, db: AsyncSession = Depends(get_db)):
    from sqlalchemy.orm import selectinload
    
    # Check if product exists and has enough stock
    result = await db.execute(select(Product).filter(Product.id == cart_item.product_id))
    product = result.scalar_one_or_none()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.stock < cart_item.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock available")
    
    # Check if item already exists in cart
    result = await db.execute(select(CartItem).filter(CartItem.product_id == cart_item.product_id))
    existing_cart_item = result.scalar_one_or_none()
    
    if existing_cart_item:
        # Update existing cart item quantity
        if product.stock < existing_cart_item.quantity + cart_item.quantity:
            raise HTTPException(status_code=400, detail="Not enough stock available")
        existing_cart_item.quantity += cart_item.quantity
        await db.commit()
        await db.refresh(existing_cart_item)
        # Load the product relationship
        result = await db.execute(
            select(CartItem).options(selectinload(CartItem.product)).filter(CartItem.id == existing_cart_item.id)
        )
        return result.scalar_one()
    else:
        # Create new cart item
        db_cart_item = CartItem(product_id=cart_item.product_id, quantity=cart_item.quantity)
        db.add(db_cart_item)
        await db.commit()
        await db.refresh(db_cart_item)
        # Load the product relationship
        result = await db.execute(
            select(CartItem).options(selectinload(CartItem.product)).filter(CartItem.id == db_cart_item.id)
        )
        return result.scalar_one()


@app.put("/cart/{cart_item_id}", response_model=CartItemDTO)
async def update_cart_item(cart_item_id: int, cart_item_data: CartItemUpdateDTO, db: AsyncSession = Depends(get_db)):
    from sqlalchemy.orm import selectinload
    
    result = await db.execute(select(CartItem).filter(CartItem.id == cart_item_id))
    cart_item = result.scalar_one_or_none()
    
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    # Check if product has enough stock
    result = await db.execute(select(Product).filter(Product.id == cart_item.product_id))
    product = result.scalar_one_or_none()
    
    if product.stock < cart_item_data.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock available")
    
    cart_item.quantity = cart_item_data.quantity
    await db.commit()
    await db.refresh(cart_item)
    
    # Load the product relationship
    result = await db.execute(
        select(CartItem).options(selectinload(CartItem.product)).filter(CartItem.id == cart_item.id)
    )
    return result.scalar_one()


@app.delete("/cart/{cart_item_id}")
async def remove_from_cart(cart_item_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(CartItem).filter(CartItem.id == cart_item_id))
    cart_item = result.scalar_one_or_none()
    
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    await db.delete(cart_item)
    await db.commit()
    return {"detail": "Item removed from cart"}


@app.post("/cart/checkout")
async def checkout(db: AsyncSession = Depends(get_db)):
    from sqlalchemy.orm import selectinload
    
    # Get all cart items
    result = await db.execute(
        select(CartItem).options(selectinload(CartItem.product))
    )
    cart_items = result.scalars().all()
    
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")
    
    # Check stock availability and update product stock
    for cart_item in cart_items:
        result = await db.execute(select(Product).filter(Product.id == cart_item.product_id))
        product = result.scalar_one_or_none()
        
        if not product:
            raise HTTPException(status_code=404, detail=f"Product with id {cart_item.product_id} not found")
        
        if product.stock < cart_item.quantity:
            raise HTTPException(status_code=400, detail=f"Not enough stock for {product.name}")
        
        # Decrease product stock
        product.stock -= cart_item.quantity
    
    # Clear cart after checkout
    for cart_item in cart_items:
        await db.delete(cart_item)
    
    await db.commit()
    return {"detail": "Checkout successful", "message": "Cart has been cleared and product stock updated"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
