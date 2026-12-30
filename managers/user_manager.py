import json
import os
from models.user import User

class UserManager:
    def __init__(self, file_path = "data/users.json"):
        self.file_path = file_path
        self.users = []
        self.load_users()


    def load_users(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as f:
                try:
                    data = json.load(f)
                    self.users = [User(**item) for item in data]

                except json.JSONDecodeError:
                    self.users = []


    def save_users(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        data = [users.__dict__ for users in self.users]

        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)


    def view_profiles(self):
        if not self.users:
            print("\nNo profiles found")
            return

        print(f"\n----- All Profiles ({len(self.users)}) -----")
        for index, user in enumerate(self.users, start=1):
            print(f"\n[{index}] {user.name}")
            print(f"    Username : @{user.username}")
            print(f"    Email : {user.email}")
            print(f"    Skills: {user.skills}")
            print(f"    City  : {user.city}")

    def update_profile(self):
        username = input("Enter username to update: ").strip()

        for user in self.users:
            if user.username == username:
                print("\nLeave blank and press Enter to keep the current value.")

                new_name = input(f"Name [{user.name}]: ").strip()
                new_username = input(f"Username [{user.username}]: ").strip()
                new_email = input(f"Email [{user.email}]: ").strip()
                new_skills = input(f"Skills [{user.skills}]: ").strip()
                new_city = input(f"City [{user.city}]: ").strip()

                if new_name:
                    user.name = new_name
                if new_username:
                    user.username = new_username
                if new_email:
                    user.email = new_email
                if new_skills:
                    user.skills = new_skills
                if new_city:
                    user.city = new_city

                self.save_users()
                print("\nProfile updated successfully!")
                return

        print("User not found")

    def delete_profile(self):
        username = str(input('Enter username: ')).strip()

        for user in self.users:
            if user.username == username:
                self.users.remove(user)
                self.save_users()
                print("User deleted successfully!")
                return

        print("User not found")


    
    def create_profile(self):
        name = str(input("Enter your name: ")).strip()
        username = str(input("Enter your username: ")).strip()
        email = str(input("Enter your email: ")).strip()
        skills = str(input("Enter your skills: ")).strip()
        city = str(input("Enter your city: ")).strip()


        user = User(
            name = name,
            username = username,
            email = email,
            skills = skills,
            city = city
        )

        self.users.append(user)
        self.save_users()
        return user
    