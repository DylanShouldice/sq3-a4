Feature: Movie Ticket Booking

  Scenario: Successful ticket booking reduces available seats
    Given a movie "The Batman" has 20 available seats
    And a customer "John" is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 2 tickets are booked
    And 18 seats remain available

  Scenario: Customer at minimum age books all remaining seats
    Given a movie "Dune" has 4 available seats
    And a customer "Alex" is 13 years old
    When the customer books 4 tickets
    Then the booking is successful
    And 4 tickets are booked
    And 0 seats remain available
    And the movie is sold out

  Scenario: Underage customer cannot book tickets
    Given a movie "The Batman" has 20 available seats
    And a customer "Tim" is 12 years old
    When the customer attempts to book 1 ticket
    Then the booking fails with message "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario: Zero ticket quantity is rejected
    Given a movie "The Batman" has 20 available seats
    And a customer "John" is 25 years old
    When the customer attempts to book 0 tickets
    Then the booking fails with message "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: Negative ticket quantity is rejected
    Given a movie "The Batman" has 20 available seats
    And a customer "John" is 25 years old
    When the customer attempts to book -3 tickets
    Then the booking fails with message "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: Booking more tickets than available seats is rejected
    Given a movie "Inception" has 5 available seats
    And a customer "John" is 25 years old
    When the customer attempts to book 6 tickets
    Then the booking fails with message "Not enough seats available"
    And 5 seats remain available

  Scenario: Sold-out movie cannot accept additional bookings
    Given a movie "Interstellar" has 0 available seats
    And a customer "John" is 25 years old
    When the customer attempts to book 1 ticket
    Then the booking fails with message "Movie sold out"
    And 0 seats remain available
