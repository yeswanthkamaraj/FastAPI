from pydantic import BaseModel,EmailStr

class Person(BaseModel):
    id: int
    name: str
    email: str

valid_person = Person(id=1, name="John Doe", email="john.doe@example.com")
print(valid_person)