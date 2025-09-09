#!/usr/bin/env python3
"""
Sample data script to add test products to the database
"""
import asyncio
import aiosqlite
import sqlite3

async def add_sample_products():
    """Add sample products to the database"""
    
    # Connect to the database
    async with aiosqlite.connect("app.db") as db:
        
        # Sample products with stock
        sample_products = [
            ("Laptop", 999.99, 10, "High-performance laptop for work and gaming"),
            ("Smartphone", 599.99, 25, "Latest model smartphone with advanced features"),
            ("Headphones", 199.99, 50, "Wireless noise-canceling headphones"),
            ("Tablet", 349.99, 15, "10-inch tablet perfect for reading and browsing"),
            ("Mouse", 29.99, 100, "Ergonomic wireless mouse"),
            ("Keyboard", 79.99, 75, "Mechanical keyboard with RGB lighting"),
            ("Monitor", 299.99, 20, "24-inch Full HD monitor"),
            ("Webcam", 89.99, 40, "4K webcam for video calls and streaming"),
        ]
        
        for name, price, stock, description in sample_products:
            await db.execute(
                "INSERT OR IGNORE INTO products (name, price, stock, description) VALUES (?, ?, ?, ?)",
                (name, price, stock, description)
            )
        
        await db.commit()
        print("Sample products added successfully!")

if __name__ == "__main__":
    asyncio.run(add_sample_products())
