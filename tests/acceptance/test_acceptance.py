from drivers.booking_driver import BookingDriver


# --- Successful Scenarios ---

def test_successful_booking_reduces_available_seats():
    # Given a movie has 20 available seats and a customer is 25 years old
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When the customer books 2 tickets
    driver.book_tickets(2)

    # Then the booking is successful and 18 seats remain available
    assert driver.booking_succeeded() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.booked_ticket_count() == 2
    assert driver.remaining_seats() == 18
    assert driver.is_sold_out() is False


def test_minimum_age_customer_books_all_remaining_seats():
    # Given a movie has 4 available seats and a customer is 13 years old
    driver = BookingDriver()
    driver.create_movie("Dune", 4)
    driver.create_customer("Alex", 13)

    # When the customer books 4 tickets
    driver.book_tickets(4)

    # Then the booking is successful and the movie becomes sold out
    assert driver.booking_succeeded() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.booked_ticket_count() == 4
    assert driver.remaining_seats() == 0
    assert driver.is_sold_out() is True


# --- Failure Scenarios ---

def test_underage_customer_cannot_book_tickets():
    # Given a movie has 20 available seats and a customer is 12 years old
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 12)

    # When the customer attempts to book 1 ticket
    driver.book_tickets(1)

    # Then the booking fails and seat count is unchanged
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Customer does not meet age requirement"
    assert driver.remaining_seats() == 20


def test_zero_ticket_quantity_is_rejected():
    # Given a movie has 20 available seats and a customer is 25 years old
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When the customer attempts to book 0 tickets
    driver.book_tickets(0)

    # Then the booking fails and seat count is unchanged
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_negative_ticket_quantity_is_rejected():
    # Given a movie has 20 available seats and a customer is 25 years old
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When the customer attempts to book -3 tickets
    driver.book_tickets(-3)

    # Then the booking fails and seat count is unchanged
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_booking_more_tickets_than_available_seats_is_rejected():
    # Given a movie has 5 available seats and a customer is 25 years old
    driver = BookingDriver()
    driver.create_movie("Inception", 5)
    driver.create_customer("John", 25)

    # When the customer attempts to book 6 tickets
    driver.book_tickets(6)

    # Then the booking fails and seat count is unchanged
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.remaining_seats() == 5


def test_sold_out_movie_cannot_accept_additional_bookings():
    # Given a movie has 0 available seats and a customer is 25 years old
    driver = BookingDriver()
    driver.create_movie("Interstellar", 0)
    driver.create_customer("John", 25)

    # When the customer attempts to book 1 ticket
    driver.book_tickets(1)

    # Then the booking fails and the movie remains sold out
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.remaining_seats() == 0
    assert driver.is_sold_out() is True
