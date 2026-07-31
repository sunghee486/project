# Annotation
# num: int = 1
# name: str = "홍길동"
# numbers: list = [1, 2, 3]

def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> str:
    return f"안녕하세요, {name} 님!!"

def get_user_info(user_id: int) -> dict:
    return {"id": user_id, "name": "홍길동"}