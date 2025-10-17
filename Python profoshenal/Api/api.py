# inspector
#  python -m venv .venv
import requests
import random

url = "https://dog.ceo/api/breeds/list/all"
response = requests.get(url=url) # .content
print(response)
print(response.text)

print(response.json()["massage"]["bulldog"])

def random_dog_read(): # url:str
    if response.status_code == 200:
        all_breeds = list(response.json()["massage"].keys())
        print(all_breeds)
        print(all_breeds[random.randint(0, len(all_breeds) - 1)])

random_dog_read()
# .content