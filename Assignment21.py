import json
from pathlib import Path
from typing import Optional
import requests
from pydantic import BaseModel, ValidationError

BASE_URL = "https://6b2ece5be8db50601fe2348a.mockapi.io/api/1"


class BookIn(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    pages: int
    price: float
    in_stock: bool


class Book(BookIn):
    id: str


def load_and_validate_books(file_path: str = "books.json") -> list[BookIn]:
    with Path(file_path).open("r", encoding="utf-8") as f:
        data = json.load(f)
    return [BookIn.model_validate(record) for record in data]


class BookAPI:
    def __init__(self, base_url: str, timeout: float = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def upload_books(self, books: list[BookIn]) -> list[Book]:
        url = f"{self.base_url}/books"
        uploaded = []
        for idx, book in enumerate(books, start=1):
            try:
                r = requests.post(url, json=book.model_dump(), timeout=self.timeout)
                r.raise_for_status()
                created = Book.model_validate(r.json())
                uploaded.append(created)
                print(f"აიტვირთა: {idx} - {created.title} (id={created.id})")
            except requests.exceptions.RequestException as e:
                print(f"ვერ აიტვირთა: {idx} - {book.title} ({e})")
        return uploaded

    def get_books(self) -> list[Book]:
        r = requests.get(f"{self.base_url}/books", timeout=self.timeout)
        r.raise_for_status()
        return [Book.model_validate(item) for item in r.json()]

    def get_book(self, book_id: int | str) -> Optional[Book]:
        try:
            r = requests.get(f"{self.base_url}/books/{book_id}", timeout=self.timeout)
            r.raise_for_status()
            return Book.model_validate(r.json())
        except requests.exceptions.HTTPError as e:
            print(e)
            return None

    def get_books_page(self, page: int, limit: int) -> list[Book]:
        r = requests.get(
            f"{self.base_url}/books",
            params={"page": page, "limit": limit},
            timeout=self.timeout,
        )
        r.raise_for_status()
        return [Book.model_validate(item) for item in r.json()]

    def find_by_genre(self, genre: str) -> list[Book]:
        try:
            r = requests.get(
                f"{self.base_url}/books",
                params={"genre": genre},
                timeout=self.timeout,
            )
            r.raise_for_status()
            return [Book.model_validate(item) for item in r.json()]
        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                print(f"ჟანრით '{genre}' წიგნები ვერ მოიძებნა (404).")
                return []
            raise

    # 5. PUT: წიგნის განახლება
    def update_book(self, book_id: int | str, data: dict) -> Optional[Book]:
        url = f"{self.base_url}/books/{book_id}"
        try:
            r = requests.put(url, json=data, timeout=self.timeout)
            r.raise_for_status()
            return Book.model_validate(r.json())
        except (
            requests.exceptions.HTTPError,
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError,
        ) as e:
            print(e)
            return None

    # 6. DELETE: წიგნის წაშლა
    def delete_book(self, book_id: int | str) -> bool:
        url = f"{self.base_url}/books/{book_id}"
        try:
            r = requests.delete(url, timeout=self.timeout)
            r.raise_for_status()
            print(f"წიგნი {book_id} წაიშალა")
            return True
        except requests.exceptions.HTTPError as e:
            print(f"შეცდომა: {e}")
            return False
        except requests.exceptions.Timeout:
            print(f"დრო ამოიწურა (Timeout) წიგნის {book_id} წაშლისას")
            return False
        except requests.exceptions.ConnectionError:
            print(f"კავშირის შეცდომა (ConnectionError) წიგნის {book_id} წაშლისას")
            return False


if __name__ == "__main__":
    api = BookAPI(BASE_URL)


    # --- 5. PUT: წიგნების განახლება ---
    print("=== ამოცანა 5: PUT ===")
    book = api.update_book(7, {"price": 19.99})
    print(book)
    print(api.get_book(7).price)
    print(api.update_book(9999, {"price": 10}))

    # ფასდაკლება (გაუშვი მხოლოდ ერთხელ! მერე დააკომენტარე):
    all_books = api.get_books()
    discounted_count = 0
    for b in all_books:
        if b.year < 1950:
            new_price = round(b.price * 0.8, 2)
            if api.update_book(b.id, {"price": new_price}):
                discounted_count += 1
    print(f"ფასდაკლება გავრცელდა {discounted_count} წიგნზე")

    # --- 6. DELETE: წიგნების წაშლა ---
    print("\n=== ამოცანა 6: DELETE ===")
    print(api.delete_book(1))
    print(api.get_book(1))
    print(api.delete_book(9999))

    # მარაგში არმყოფი წიგნების წაშლა:
    deleted_count = 0
    for b in api.get_books():
        if not b.in_stock:
            if api.delete_book(b.id):
                deleted_count += 1
    print(f"წაიშალა მარაგში არმყოფი წიგნები: {deleted_count}")

    remaining_books = api.get_books()
    print(f"კატალოგში დარჩა: {len(remaining_books)} წიგნი")

    # timeout-ის შემოწმება (0.001 წამი):
    print("\n=== Timeout შემოწმება ===")
    slow_api = BookAPI(BASE_URL, timeout=0.001)
    print(slow_api.delete_book(2))