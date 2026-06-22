from repository import UrlRepo
from services import UrlServices
from database import get_connection

conn = get_connection()

repo = UrlRepo(conn)
service = UrlServices(repo)

while True:

    print("1. Shorten URL")
    print("2. Get Original URL")
    print("3. Exit")

    ch = input("Enter Choice: ")

    if ch == "1":

        long_url = input("Enter URL: ")

        code = service.createShortURL(long_url)

        print("Short Code:", code)

    elif ch == "2":

        code = input("Enter Short Code: ")

        url = service.getLongURL(code)

        print(url)

    elif ch == "3":
        break