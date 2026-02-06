# Inventory Management System

A database-driven Python application to manage inventory using MySQL.

## Features
- Add, update, delete products
- Low stock reporting
- Product count summary
- Bulk quantity updates
- Data validation and integrity

## Technologies Used
- Python
- MySQL
- mysql-connector-python

## Database Schema
Table: products  
Columns: product_id, name, category, quantity, price

## How to Run
1. Create database using db_schema.sql
2. Install dependency:
   pip install mysql-connector-python
3. Update DB credentials in inventory_management.py
4. Run:
   python inventory_management.py
