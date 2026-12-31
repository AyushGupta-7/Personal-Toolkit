import requests

class GitHub:

    def git_view(self, username):

        url = "https://api.github.com/users"

        response = requests.get(f"{url}/{username}", timeout=10)
        response.raise_for_status()

        data = response.json()

        return data

    def display_user(self, data):
        print("\n========== GITHUB USER PROFILE ==========")

        print(f"Name: {data['name'] or 'Not Available'}")
        print(f"Username: {data['login']}")
        print(f"Followers: {data['followers']}")
        print(f"Following: {data['following']}")
        print(f"Public repositories: {data['public_repos']}")
        print(f"Profile URL: {data['html_url']}")