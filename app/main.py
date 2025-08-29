from fastapi import FastAPI
from app.models import InputData
from app.utils import is_number, is_alpha, is_special, alternate_caps

app = FastAPI()

@app.post("/bfhl")
def bfhl(data: InputData):
    even_numbers = []
    odd_numbers = []
    alphabets = []
    special_characters = []
    total_sum = 0

    for item in data.data:
        if is_number(item):
            num = int(item)
            total_sum += num
            (even_numbers if num % 2 == 0 else odd_numbers).append(item)
        elif is_alpha(item):
            alphabets.append(item.upper())
        elif is_special(item):
            special_characters.append(item)

    concat_string = alternate_caps("".join(alphabets))

    return {
        "is_success": True,
        "user_id": "john_doe_17091999",
        "email": "john@xyz.com",
        "roll_number": "ABCD123",
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": special_characters,
        "sum": str(total_sum),
        "concat_string": concat_string
    }
