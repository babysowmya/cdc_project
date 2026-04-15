import psycopg2
import time
import requests

# Wait for DB
while True:
    try:
        conn = psycopg2.connect(
            host="postgres",
            database="cdc_db",
            user="user",
            password="password"
        )
        print("Connected to DB ✅")
        break
    except Exception as e:
        print("Waiting for DB... ⏳", e)
        time.sleep(5)

cur = conn.cursor()

# Wait for table
while True:
    try:
        cur.execute("SELECT 1 FROM products LIMIT 1")
        break
    except Exception as e:
        print("Waiting for table... ⏳", e)
        time.sleep(5)

# Create Meili index
res = requests.post(
    "http://meili:7700/indexes",
    json={"uid": "products", "primaryKey": "id"}
)
print("Index creation:", res.status_code)

# Sync loop
while True:
    cur.execute("SELECT * FROM products ORDER BY product_id DESC LIMIT 5")
    rows = cur.fetchall()

    for row in rows:
        data = {
            "id": row[0],
            "name": row[1],
            "description": row[2],
            "price": float(row[3])
        }

        requests.put(
            "http://meili:7700/indexes/products/documents",
            json=[data]
        )
    print("Synced data...")
    time.sleep(5)