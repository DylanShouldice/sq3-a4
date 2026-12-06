from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    """Application Driver that decouples acceptance tests from movie_booking internals."""

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # --- Given (setup) ---
    def create_movie(self, title: str, available_seats: int) -> None:
        self.movie = Movie(title, available_seats)

    def create_customer(self, name: str, age: int) -> None:
        self.customer = Customer(name, age)

    # --- When (action) ---
    def book_tickets(self, quantity: int) -> None:
        if self.movie is None or self.customer is None:
            raise ValueError("Movie and customer must be created before booking.")
        self.result = self.system.book_ticket(self.customer, self.movie, quantity)

    # --- Then (queries / outcomes) ---
    def booking_succeeded(self) -> bool:
        return bool(self.result and self.result["success"])

    def booking_message(self) -> str:
        return self.result["message"] if self.result else ""

    def booked_ticket_count(self) -> int:
        return self.result.get("tickets", 0) if self.result else 0

    def remaining_seats(self) -> int:
        return self.movie.available_seats

    def is_sold_out(self) -> bool:
        return self.movie.available_seats == 0