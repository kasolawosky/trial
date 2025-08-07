import requests
from bs4 import BeautifulSoup

def get_title(url):
    """
    Makes a request to a URL and returns the title of the page.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.text, 'html.parser')
        return soup.title.string
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

if __name__ == "__main__":
    target_url = "http://example.com"
    title = get_title(target_url)
    if title:
        print(f"The title of {target_url} is: '{title}'")
    else:
        print(f"Could not retrieve the title from {target_url}")
