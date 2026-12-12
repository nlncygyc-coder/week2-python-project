# movies
movies = {
    "Fight Club": {
        "movie_type": {"Drama", "Thriller"},
        "time": "18:00",
        "price": 8.0,
        "seats": 50
    },
    "Titanic": {
        "movie_type": {"Romance", "Drama"},
        "time": "19:00",
        "price": 9.0,
        "seats": 80
    },
    "Seven": {
        "movie_type": {"Crime", "Thriller"},
        "time": "20:00",
        "price": 7.5,
        "seats": 40
    },
    "The Green Mile": {
        "movie_type": {"Drama", "Fantasy"},
        "time": "17:00",
        "price": 8.5,
        "seats": 50
    }
}

# customers
customers = ["Nalan", "Jesica", "Tim"]

# snacks
snack_menu = {"Popcorn": 6.0, "Cola": 3.5, "Hot_Chocolate": 2.5, "Chips": 5.0}

# empty order
order = {}


# show available movies
def show_movies():
    for name_movie in movies:
        print(name_movie)
        print(movies[name_movie])


# add a new movie
def add_movie():
    name_movie = input("Movie name: ")

    if name_movie in movies:
        print("Movie already exists")
        return

    movie_type = input("Genres separated by commas: ")
    movie_type = set(movie_type.split(","))

    time = input("Showtime: ")
    price = float(input("Ticket price: "))
    seats = int(input("Number of seats: "))

    if price < 0 or seats <= 0:
        print("Invalid price or seats")
        return

    movies[name_movie] = {
        "movie_type": movie_type,
        "time": time,
        "price": price,
        "seats": seats
    }

    print("Movie added")


# search by genre
def search_genre():
    movie_type = input("Genre: ")
    result = []

    for name_movie in movies:
        if movie_type in movies[name_movie]["movie_type"]:
            result.append(name_movie)

    if len(result) == 0:
        print("No results")
    else:
        print(result)


# search by price
def search_price():
    max_price = float(input("Maximum price: "))
    result = []

    for name_movie in movies:
        if movies[name_movie]["price"] <= max_price:
            result.append(name_movie)

    if len(result) == 0:
        print("No results")
    else:
        print(result)


# add customer
def add_customer():
    name = input("Customer name: ")

    if name in customers:
        print("Customer already exists")
    else:
        customers.append(name)
        print("Customer added")


# book tickets
def book_tickets():
    if order:
        print("Finish the current order first")
        return

    name = input("Customer name: ")

    if name not in customers:
        print("Customer not found")
        return

    show_movies()
    name_movie = input("Movie name: ")

    if name_movie not in movies:
        print("Movie not found")
        return

    quantity = int(input("Number of tickets: "))

    if quantity <= 0:
        print("Invalid number")
        return

    if quantity > movies[name_movie]["seats"]:
        print("Not enough seats")
        return

    # save order
    order["customer"] = name
    order["movie"] = name_movie
    order["quantity"] = quantity
    order["ticket_cost"] = quantity * movies[name_movie]["price"]
    order["snacks"] = []

    print("Tickets added")


# add snacks
def add_snack():
    if not order:
        print("Select a movie first")
        return

    print(snack_menu)
    snack = input("Snack name: ")

    if snack not in snack_menu:
        print("Snack not found")
        return

    quantity = int(input("Quantity: "))

    if quantity <= 0:
        print("Invalid quantity")
        return

    # snack name, quantity and cost
    order["snacks"].append((snack, quantity, quantity * snack_menu[snack]))

    print("Snack added")


# calculate snack cost
def snack_cost():
    total = 0

    for snack in order["snacks"]:
        total = total + snack[2]

    return total


# calculate fees
def apply_fees(total):
    total = total * 1.05
    total = total * 1.02
    total = total * 1.01

    return total


# checkout
def checkout():
    if not order:
        print("No movie selected")
        return

    subtotal = order["ticket_cost"] + snack_cost()
    total = apply_fees(subtotal)

    print("Receipt")
    print("Customer:", order["customer"])
    print("Movie:", order["movie"])
    print("Tickets:", order["quantity"])
    print("Ticket cost:", order["ticket_cost"])

    for snack in order["snacks"]:
        print(snack[0], "x", snack[1], "$", snack[2])

    print("Subtotal:", subtotal)
    print("Total with fees:", round(total, 2))

    # update seats
    name_movie = order["movie"]
    movies[name_movie]["seats"] -= order["quantity"]

    order.clear()


# main menu
while True:
    print("Cinema")
    print("1. Show movies")
    print("2. Add movie")
    print("3. Search by genre")
    print("4. Search by price")
    print("5. Add customer")
    print("6. Book tickets")
    print("7. Add snacks")
    print("8. Checkout")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_movies()
    elif choice == "2":
        add_movie()
    elif choice == "3":
        search_genre()
    elif choice == "4":
        search_price()
    elif choice == "5":
        add_customer()
    elif choice == "6":
        book_tickets()
    elif choice == "7":
        add_snack()
    elif choice == "8":
        checkout()
    elif choice == "0":
        break
    else:
        print("Invalid option")