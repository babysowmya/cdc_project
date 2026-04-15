CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(255)
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    description TEXT,
    price NUMERIC,
    category_id INT
);

ALTER TABLE products REPLICA IDENTITY FULL;

CREATE TABLE inventory (
    inventory_id SERIAL PRIMARY KEY,
    product_id INT,
    quantity INT
);

ALTER TABLE inventory REPLICA IDENTITY FULL;

CREATE PUBLICATION my_publication FOR ALL TABLES;