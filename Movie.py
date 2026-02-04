# -------- LOAD MOVIES ----------
def load_movies():
    movies = []
    file = open("movies.txt", "r")
    for line in file:
        movies.append(line.strip())
    file.close()
    return movies


# -------- SAVE BOOKING ----------
def save_booking(data):
    file = open("bookings.txt", "a")
    file.write(data + "\n")
    file.close()


# -------- SHOW MOVIES ----------
def show_movies(movies):
    print("\n--- AVAILABLE MOVIES ---")
    for m in movies:
        print(m)


# -------- PAYMENT SYSTEM ----------
def payment(amount):
    print("\nTotal Amount: Rs.", amount)
    print("1. Cash")
    print("2. UPI")

    choice = input("Choose payment method: ")

    if choice == "1":
        print("Cash Payment Successful!")
        return "Cash"

    elif choice == "2":
        upi = input("Enter UPI ID: ")
        print("Processing Payment...")
        print("UPI Payment Successful!")
        return "UPI"

    else:
        print("Invalid Payment Option!")
        return None


# -------- BOOK TICKET ----------
def book_ticket(movies):
    name = input("Enter Your Name: ")
    movie = input("Enter Movie Name: ")

    if movie in movies:
        tickets = int(input("Number of Tickets: "))
        price_per_ticket = 150
        total = tickets * price_per_ticket

        method = payment(total)

        if method:
            record = name + "," + movie + "," + str(tickets) + "," + str(total) + "," + method
            save_booking(record)
            print("Ticket Booked Successfully!")
        else:
            print("Payment Failed!")

    else:
        print("Movie Not Available!")


# -------- VIEW BOOKINGS ----------
def view_bookings():
    print("\n--- BOOKINGS ---")
    file = open("bookings.txt", "r")
    data = file.read()
    file.close()

    if data == "":
        print("No bookings yet.")
    else:
        print(data)


# -------- CANCEL BOOKING ----------
def cancel_booking():
    name = input("Enter your name to cancel booking: ")

    file = open("bookings.txt", "r")
    lines = file.readlines()
    file.close()

    file = open("bookings.txt", "w")
    found = False

    for line in lines:
        if not line.startswith(name + ","):
            file.write(line)
        else:
            found = True

    file.close()

    if found:
        print("Booking Cancelled Successfully!")
    else:
        print("Booking Not Found!")


# -------- MAIN PROGRAM ----------
movies = load_movies()

while True:
    print("\n===== MOVIE TICKET BOOKING SYSTEM =====")
    print("1. Show Movies")
    print("2. Book Ticket")
    print("3. View Bookings")
    print("4. Cancel Booking")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_movies(movies)

    elif choice == "2":
        book_ticket(movies)

    elif choice == "3":
        view_bookings()

    elif choice == "4":
        cancel_booking()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")