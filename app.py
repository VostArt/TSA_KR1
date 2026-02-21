from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User, UserInput, UserAgeResponse, Feedback

app = FastAPI()

feedbacks_storage = []

# З_1.2: HTML ответ
@app.get("/")
def read_root():
    return FileResponse("index.html")

# З_1.3: Калькулятор
@app.post("/calculate")
def calculate(num1: float, num2: float):
    return {"result": num1 + num2}

# З_1.4: Пользователь
@app.get("/users")
def get_users():
    return User(name="Козин Артём", id=1)

# З_1.5: Проверка возраста
@app.post("/user", response_model=UserAgeResponse)
def check_user_age(user: UserInput):
    is_adult = user.age >= 18
    return UserAgeResponse(name=user.name, age=user.age, is_adult=is_adult)

# З_2.1 и 2.2: Отзывы
@app.post("/feedback")
def send_feedback(feedback: Feedback):
    feedbacks_storage.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
