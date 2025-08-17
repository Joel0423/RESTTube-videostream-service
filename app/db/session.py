from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

MYSQL_USER = os.getenv('MYSQL_USER', 'root')
MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'password')
MYSQL_HOST = os.getenv('MYSQL_HOST', 'db')
MYSQL_DB = os.getenv('MYSQL_DB', 'videoservice')

# Create database and table if not exist
import pymysql
conn = pymysql.connect(host=MYSQL_HOST, user=MYSQL_USER, password=MYSQL_PASSWORD)
cur = conn.cursor()
cur.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB}")
conn.select_db(MYSQL_DB)
cur.execute("""
CREATE TABLE IF NOT EXISTS videos (
	video_id INT AUTO_INCREMENT PRIMARY KEY,
	user_id INT,
	title VARCHAR(255),
	description TEXT,
	video_path VARCHAR(255),
	thumbnail_path VARCHAR(255)
)
""")
cur.close()
conn.close()

SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
