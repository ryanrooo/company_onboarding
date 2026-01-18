import os
import sys
import logging
import psycopg2
import dotenv

dotenv.load_dotenv()

logging.StreamHandler(sys.stdout)
logging.FileHandler('db.log')  

logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
                    handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler('db.log')])

class DB:
    def get_db_connection():
        try:
            conn = psycopg2.connect(
                dbname=os.getenv('DB_NAME', 'onboarding_db'),
                user=os.getenv('DB_USER', 'user'),
                password=os.getenv('DB_PASSWORD', 'password'),
                host=os.getenv('DB_HOST', 'localhost'),
                port=os.getenv('DB_PORT', '5432')
            )
            logging.info("Database connection established.")
            return conn
        except Exception as e:
            logging.error(f"Error connecting to the database: {e}")
            raise


    def close_db_connection(conn):
        try:
            if conn:
                conn.close()
                logging.info("Database connection closed.")
        except Exception as e:
            logging.error(f"Error closing the database connection: {e}")
            raise

    def execute_query(query, params=None):
        conn = None
        try:
            conn = DB.get_db_connection()
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            logging.info("Query executed successfully.")
        except Exception as e:
            logging.error(f"Error executing query: {e}")
            if conn:
                conn.rollback()
            raise
        finally:
            if conn:
                DB.close_db_connection(conn)