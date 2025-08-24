"""
Database setup script for the retail inventory system.
Run this script to create the database schema and populate with sample data.
"""

import mysql.connector
import pandas as pd
import os
from config import Config

def create_database_schema():
    """Create the database schema for the retail system."""
    
    # Database schema
    schema_sql = """
    -- Create database if not exists
    CREATE DATABASE IF NOT EXISTS {db_name};
    USE {db_name};

    -- T-shirts table
    CREATE TABLE IF NOT EXISTS t_shirts (
        t_shirt_id INT PRIMARY KEY,
        brand VARCHAR(100) NOT NULL,
        color VARCHAR(50) NOT NULL,
        size VARCHAR(10) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        stock_quantity INT NOT NULL DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        INDEX idx_brand (brand),
        INDEX idx_color (color),
        INDEX idx_size (size)
    );

    -- Discounts table
    CREATE TABLE IF NOT EXISTS discounts (
        discount_id INT AUTO_INCREMENT PRIMARY KEY,
        t_shirt_id INT,
        pct_discount DECIMAL(5,2) NOT NULL DEFAULT 0.00,
        start_date DATE,
        end_date DATE,
        active BOOLEAN DEFAULT TRUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (t_shirt_id) REFERENCES t_shirts(t_shirt_id) ON DELETE CASCADE,
        INDEX idx_t_shirt_id (t_shirt_id),
        INDEX idx_active (active)
    );
    """.format(db_name=Config.DB_NAME)
    
    return schema_sql

def populate_sample_data():
    """Populate the database with sample data from CSV."""
    try:
        # Connect to database
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        
        cursor = connection.cursor()
        
        # Load and insert t-shirt data
        csv_path = os.path.join(os.path.dirname(__file__), 'CSV', 'T-shirts.csv')
        if os.path.exists(csv_path):
            df = pd.read_csv(csv_path)
            
            # Clear existing data
            cursor.execute("DELETE FROM discounts")
            cursor.execute("DELETE FROM t_shirts")
            
            # Insert t-shirt data
            for _, row in df.iterrows():
                insert_query = """
                INSERT INTO t_shirts (t_shirt_id, brand, color, size, price, stock_quantity)
                VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(insert_query, tuple(row))
            
            # Add some sample discounts
            sample_discounts = [
                (1, 10.0),  # 10% discount on t_shirt_id 1
                (5, 15.0),  # 15% discount on t_shirt_id 5
                (10, 20.0), # 20% discount on t_shirt_id 10
            ]
            
            for t_shirt_id, discount in sample_discounts:
                discount_query = """
                INSERT INTO discounts (t_shirt_id, pct_discount)
                VALUES (%s, %s)
                """
                cursor.execute(discount_query, (t_shirt_id, discount))
            
            connection.commit()
            print(f"✅ Successfully populated database with {len(df)} t-shirts and {len(sample_discounts)} discounts")
            
        else:
            print("❌ CSV file not found. Please ensure T-shirts.csv exists in the CSV directory.")
        
    except Exception as e:
        print(f"❌ Error populating data: {e}")
        connection.rollback()
    
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def setup_database():
    """Complete database setup including schema and data."""
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD
        )
        
        cursor = connection.cursor()
        
        # Execute schema creation
        schema_sql = create_database_schema()
        for statement in schema_sql.split(';'):
            if statement.strip():
                cursor.execute(statement)
        
        connection.commit()
        print(f"✅ Database schema created successfully")
        
        cursor.close()
        connection.close()
        
        # Populate with sample data
        populate_sample_data()
        
    except Exception as e:
        print(f"❌ Database setup failed: {e}")

if __name__ == "__main__":
    print("🚀 Setting up retail database...")
    setup_database()
    print("✅ Database setup complete!")
