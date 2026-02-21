from pydantic import BaseModel, Field, field_validator

# З_1.4 ===
class User(BaseModel):
    name: str
    id: int

# З_1.5 (Входные данные) ===
class UserInput(BaseModel):
    name: str
    age: int

# З_1.5 (Ответ с полем is_adult) ===
# Наследуем от UserInput, чтобы не писать name и age заново
class UserAgeResponse(UserInput):
    is_adult: bool

# З_2.1 и 2.2 (Отзывы с валидацией) ===
class Feedback(BaseModel):
    # Валидация длины (З_2.2)
    name: str = Field(..., min_length=2, max_length=50) 
    message: str = Field(..., min_length=10, max_length=500)

    # Каст.валидатор на запреток (З_2.2)
    @field_validator('message')
    def check_bad_words(cls, v):
        bad_words = ["кринж", "рофл", "вайб"]
        message_lower = v.lower()
        
        for word in bad_words:
            if word in message_lower:
                raise ValueError("Использование недопустимых слов")
        return v
