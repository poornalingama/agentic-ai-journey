import requests


def get_github_user(username):

    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:

            data = response.json()

            return {
                "name": data["name"],
                "location": data["location"],
                "repositories": data["public_repos"],
                "followers": data["followers"]
            }

        elif response.status_code == 404:

            return {
                "error": "User not found"
            }

        else:

            return {
                "error": f"API error: {response.status_code}"
            }

    except requests.exceptions.RequestException:

        return {
            "error": "Unable to connect to GitHub"
        }


user = get_github_user("octocat")

print(user)