import random
from faker import Faker
from connect import engine, session
from models import Base, Group, Student, Teacher, Subject, Grade

fake = Faker()

groups = [Group(name=f"Group-{i}") for i in range(1, 4)]
session.add_all(groups)

teachers = [Teacher(name=fake.name()) for _ in range(5)]
session.add_all(teachers)

subjects = [Subject(name=fake.word().capitalize(), teacher=random.choice(teachers)) for _ in range(7)]
session.add_all(subjects)

students = [Student(name=fake.name(), group=random.choice(groups)) for _ in range(10)]
session.add_all(students)
session.commit()

for student in students:
    for _ in range(random.randint(10, 20)):
        grade = Grade(
            student=student,
            subject=random.choice(subjects),
            grade=random.randint(60, 100),
            date_received=fake.date_time_this_year()
        )
        session.add(grade)
session.commit()
print("Database seeded!")