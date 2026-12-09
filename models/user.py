from faker import Faker
from datetime import date
from db import connection


faker = Faker()

def generate_dob():
    return faker.date_between(
        start_date=date(1960, 1, 1),
        end_date=date(2005, 5, 5)
    )

def generate_user():
    name = faker.name()
    dob = generate_dob()
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO users (name, dob) VALUES (%s, %s)",
            (name, dob)
        )
        user_id = cursor.lastrowid
        connection.commit()
        print("User added...")
    return user_id, name


