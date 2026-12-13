# pip install psycopg   >> postgresql driver
# pip install dotenv    >> read environment variables from .env file
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

print(os.getenv("DATABASE_URL"))  # Print the database URL to verify it's loaded correctly  
database_url = os.getenv("DATABASE_URL")
# connct to the database using psycopg
import psycopg

conn = psycopg.connect(database_url)
print("Connected to the database successfully!")
print(conn)  # Print the connection object to verify the connection