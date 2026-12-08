from pydantic import validate_call


@validate_call
def create_user(first_name: str, last_name: str, age: int) -> dict:
    email = f"{first_name.lower()}_{last_name.lower()}.@gmail.com"

# MANUAL DATA VALIDATION:
    # if not isinstance(first_name, str):
    #     raise TypeError("first_name must be a string")
    # if not isinstance(last_name, str):
    #     raise TypeError("last_name must be a string")
    # if not isinstance(age, int):
    #     raise TypeError("age must be an integer")

    return {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "age": age,
    }


user1: dict = create_user('abid', 'hasan', '20')
print(user1)
