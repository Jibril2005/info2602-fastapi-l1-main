from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)

@app.get('/')
async def hello_world():
    return 'Hello, World!'

@app.get('/students')
async def get_students(pref = None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref:
                filtered_students.append(student)
        return filtered_students
    return data

@app.get('/students/id/{id}')
async def get_student(id):
    for student in data:
        if student['id'] == id:
            return student


# Exercise 1

@app.get('/stats')
async def stats():
    stats = {
        "Chicken": 0,
        "Fish": 0,
        "Vegetable": 0,
        "Computer Science (Major)" : 0,
        "Computer Science (Special)": 0,
        "Information Technology (Major)": 0,
        "Information Technology (Special)": 0
    }
    
    for student in data:
        if student['pref'] == 'Chicken':
            stats['Chicken'] += 1
            
        if student['pref'] == 'Fish':
            stats['Fish'] += 1
            
        if student['pref'] == 'Vegetable':
            stats['Vegetable'] += 1
            
        if student['programme'] == 'Computer Science (Major)':
            stats['Computer Science (Major)'] += 1
            
        if student['programme'] == 'Computer Science (Special)':
            stats['Computer Science (Special)'] += 1
            
        if student['programme'] == 'Information Technology (Major)':
            stats['Information Technology (Major)'] += 1
            
        if student['programme'] == 'Information Technology (Special)':
            stats['Information Technology (Special)'] += 1
    
    return stats

# Exercise 2

@app.get('/add/{a}/{b}')
async def add(a: int, b: int):
    return a + b

@app.get('/subtract/{a}/{b}')
async def subtract(a: int, b: int):
    return a - b

@app.get('/multiply/{a}/{b}')
async def multiply(a: int, b: int):
    return a * b

@app.get('/divide/{a}/{b}')
async def divide(a: int, b: int):
    return a / b