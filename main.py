from managers.user_manager import UserManager
from managers.task_manager import TaskManager
from services.github_api import GitHub
from services.currency_api import Currency
from services.weather_api import Weather
import requests

def user_data(manager):
        
    user = manager.create_profile()

    print("\n----- Profile created successfully! -----")
    print("Name: ", user.name)
    print("Username: ", user.username)
    print("Email: ", user.email)
    print("Skills: ", user.skills)
    print("City: ", user.city)


    print("Total users: ", len(manager.users))

def task_data(task_manager):

    task = task_manager.create_tasks()

    print("\n----- Task Manager -----")
    print("ID: ", task.id)
    print("Name: ", task.name)
    print("Status: ", task.status)
    print("Priority: ", task.priority)

    print("Total tasks: ", len(task_manager.tasks))

def git_data(github_service):
    username = input("Enter Username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return

    try:
        data = github_service.git_view(username)
        github_service.display_user(data)
    except requests.exceptions.HTTPError as e:
        if e.response is not None and e.response.status_code == 404:
            print(f"User '{username}' not found on GitHub.")
        else:
            print(f"HTTP error occurred: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")

def currency_data(currency_service):
    base_currency = input("Enter base currency (e.g., USD, INR, EUR): ").strip().upper()
    target_currency = input("Enter target currency (e.g., EUR, INR, USD): ").strip().upper()

    if not base_currency or not target_currency:
        print("Currency codes cannot be empty.")
        return

    try:
        amount = float(input("Enter amount to convert: ").strip())
        if amount < 0:
            print("Amount cannot be negative.")
            return
    except ValueError:
        print("Invalid amount. Please enter a valid number.")
        return

    try:
        data = currency_service.get_base_currency(base_currency)

        if data.get("result") != "success":
            print(f"Could not fetch rates for '{base_currency}'.")
            return

        rates = data.get("rates", {})
        if target_currency not in rates:
            print(f"Target currency '{target_currency}' not found.")
            return

        rate = rates[target_currency]
        converted_amount = currency_service.convert_currency(amount, rate)
        currency_service.display_result(
            base_currency, target_currency, amount, rate, converted_amount
        )

    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")


def weather_data(weather_service):
    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    try:
        city_data = weather_service.get_coordinates(city)

        if not city_data.get("results"):
            print(f"City '{city}' not found.")
            return

        first_match = city_data["results"][0]
        latitude = first_match["latitude"]
        longitude = first_match["longitude"]

        weather_info = weather_service.get_weather(latitude, longitude)
        weather_service.display_weather(city_data, weather_info)

    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")



def main():

    manager = UserManager()
    task_manager = TaskManager()
    github_service = GitHub()
    currency_service = Currency()
    weather_service = Weather()
        
    while True:
        print("\n================================")
        print("         PERSONAL TOOLKIT         ")
        print("================================")
        print("1. User Profile Management")
        print("2. Task Manager")
        print("3. Developer Utilities")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            while True:
                print("\n======= USER PROFILE =======")
                print("1. Create Profile")
                print("2. View Profile")
                print("3. Update Profile")
                print("4. Delete Profile")
                print("5. Back to Main Menu")

                choice = input("Enter your choice: ")

                if choice == "1":
                    user_data(manager)

                elif choice == "2":
                    manager.view_profiles()

                elif choice == "3":
                    manager.update_profile()
                    manager.view_profiles()

                elif choice == "4":
                    manager.delete_profile()

                elif choice == "5":
                    break

                else:
                    print("Invalid choice. Try Again")


        elif choice == "2":
            while True:
                print("\n======= TASK MANAGER =======")
                print("1. Add Task")
                print("2. View All Task")
                print("3. Complete Task")
                print("4. Update Task")
                print("5. Delete Task")
                print("6. Back to Main Menu")

                choice = input("Enter your choice: ")
                
                if choice == "1":
                    task_data(task_manager)
                
                elif choice == "2":
                    task_manager.view_tasks()
                
                elif choice == "3":
                    task_manager.complete_task()
                    task_manager.view_tasks()
                
                elif choice == "4":
                    task_manager.update_task()
                
                elif choice == "5":
                    task_manager.delete_task()

                elif choice == "6":
                    break
                
                else:
                    print("Invalid choice. Try Again")


        elif choice == "3":

            while True:
                print("\n======= DEVELOPER UTILITIES =======")
                print("1. GitHub Profile Viewer")
                print("2. Weather Information")
                print("3. Currency Converter")
                print("4. Back to Main Menu")

                choice = input("Enter your choice: ")

                if choice == "1":
                    git_data(github_service)

                elif choice == "2":
                    weather_data(weather_service)

                elif choice == "3":
                    currency_data(currency_service)

                elif choice == "4":
                    break

                else:
                    print("Invalid choice. Try Again")


        elif choice == "4":
            print("Exiting Toolkit....")
            break


        else:
            print("Invalid choice. Try Again")

main()