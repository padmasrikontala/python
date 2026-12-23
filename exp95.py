movies = {
    "1": ("Movie A", 200),
    "2": ("Movie B", 250),
    "3": ("Movie C", 300)
}

seats = {
    "1": ("Regular", 0),
    "2": ("Premium", 100),
    "3": ("VIP", 200)
}

print("Movies:")
for key, (name, price) in movies.items():
    print(f"{key}. {name} - ₹{price} per ticket")

movie_choice = input("Select a movie (1-3): ")
quantity = int(input("Enter ticket quantity: "))

print("\nSeat categories:")
for key, (name, extra) in seats.items():
    print(f"{key}. {name} - ₹{extra} extra per ticket")

seat_choice = input("Select a seat category (1-3): ")

if movie_choice in movies and seat_choice in seats and quantity > 0:
    movie_name, ticket_price = movies[movie_choice]
    seat_name, seat_extra = seats[seat_choice]
    total = quantity * (ticket_price + seat_extra)

    print(f"{quantity} {seat_name} ticket(s) for {movie_name}")
    print(f"Total amount: ₹{total}")
else:
    print("Invalid selection or ticket quantity.")