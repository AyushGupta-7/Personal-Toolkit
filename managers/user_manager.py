from models.user import User

class UserManager:
    def __init__(self):
        self.users = []
    
    def create_profile(self):
        name = str(input("Enter your name: ")).strip()
        username = str(input("Enter your username: ")).strip()
        email = str(input("Enter your email: ")).strip()
        skills = str(input("Enter your skills: ")).strip(",").strip()
        city = str(input("Enter your city: ")).strip()


        user = User(
            name = name,
            username = username,
            email = email,
            skills = skills,
            city = city
        )

        self.users.append(user)
        return user