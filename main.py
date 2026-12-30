from models.user import User
from managers.user_manager import UserManager


manager = UserManager()

user = manager.create_profile()



print("\n----- Profile created successfully! -----")
print("Name: ", user.name)
print("Username: ", user.username)
print("Email: ", user.email)
print("Skills: ", user.skills)
print("City: ", user.city)

print("Total users: ", len(manager.users))