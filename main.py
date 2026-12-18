import requests
from lib.generate_log import generate_log

def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    if response.status_code == 200:
        return response.json()

    return {}

if __name__ == "__main__":
    post = fetch_data()

    if post:
        log_data = [
            f"Post title: {post.get('title')}",
            f"Post body: {post.get('body')}"
        ]

        generate_log(log_data)
        print("API data successfully saved!")
    else:
        print("Could not fetch API data.")