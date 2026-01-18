import os
import sys
import logging

logging.StreamHandler(sys.stdout)
logging.FileHandler('app.log')

logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
                    handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler('app.log')])

class Onboarding:
    def __init__(self, first_name=None, last_name=None, email=None, salary=None):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.salary = salary
        logging.info(f"Onboarding process started for user: {self.first_name} {self.last_name}")
    
    def insert_user_to_db(self):
        # Placeholder for database insertion logic
        query = f"INSERT INTO company.employees (first_name, last_name, salary) VALUES ('{self.first_name}', '{self.last_name}', '{self.salary}');"
        # Simulate database insertion
        return query
    
    def delete_user_from_db(self):
        # Placeholder for database deletion logic
        query = f"DELETE FROM company.employees WHERE email = '{self.email}';"
        # Simulate database deletion
        return query

