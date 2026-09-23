# Huzaifa Navaid
# 
# main.py
#
# An application for querying the Chicago Lobbyist Database.
# Allows for look up of lobbysits by name/ID, top earners
# regestering lobbysits for new years, and writing new salutations.
#
import sqlite3
import objecttier


# command1: Look up lobbyists by first or last name
def command1(dbConn):
    pattern = input("\nEnter lobbyist name (first or last, wildcards _ and % supported): ")
    lobbyists = objecttier.get_lobbyists(dbConn, pattern)
    print()
    print(f"Number of lobbyists found: {len(lobbyists)}\n")
    if len(lobbyists) == 0:
        return
    for l in lobbyists:
        print(f"{l.Lobbyist_ID} : {l.First_Name} {l.Last_Name} Phone: {l.Phone}")


# command2: Look up details on a specific lobbyist by ID
def command2(dbConn):
    lobbyist_id = input("\nEnter Lobbyist ID: ")
    details = objecttier.get_lobbyist_details(dbConn, lobbyist_id)
    print()
    if details is None:
        print("No lobbyist with that ID was found.")
        return

    # Build full name
    sal = details.Salutation if details.Salutation else ""
    mid = details.Middle_Initial if details.Middle_Initial else ""
    suf = details.Suffix if details.Suffix else ""
    full_name = f"{sal} {details.First_Name} {mid} {details.Last_Name} {suf}"

    # Build address
    addr2 = details.Address_2 if details.Address_2 else ""
    address_line = f"{details.Address_1} {addr2} , {details.City} , {details.State_Initial} {details.Zip_Code} {details.Country}"

    print(f"{details.Lobbyist_ID} :")
    print(f"  Full Name: {full_name}")
    print(f"  Address: {address_line}")
    print(f"  Email: {details.Email}")
    print(f"  Phone: {details.Phone}")
    print(f"  Fax: {details.Fax if details.Fax else ''}")

    years_str = ", ".join(str(y) for y in details.Years_Registered) + (", " if details.Years_Registered else "")
    print(f"  Years Registered: {years_str}")

    employers_str = ", ".join(details.Employers) + (", " if details.Employers else "")
    print(f"  Employers: {employers_str}")

    print(f"  Total Compensation: ${details.Total_Compensation:,.2f}")



# command3: Find the top N lobbyists by total compensation in a given year
def command3(dbConn):
    n = int(input("\nEnter the value of N: "))
    if n <= 0:
        print("Please enter a positive value for N...")
        return
    year = input("Enter the year: ")
    lobbyists = objecttier.get_top_N_lobbyists(dbConn, n, year)
    print()
    if len(lobbyists) == 0:
        return
    for i, l in enumerate(lobbyists, 1):
        print(f"{i} . {l.First_Name} {l.Last_Name}")
        print(f"  Phone: {l.Phone}")
        print(f"  Total Compensation: ${l.Total_Compensation:,.2f}")
        clients_str = ", ".join(l.Clients) + (", " if l.Clients else "")
        print(f"  Clients: {clients_str}")



# command4: Insert a new registration year for a lobbyist
def command4(dbConn):
    year = input("\nEnter year: ")
    lobbyist_id = input("Enter the lobbyist ID: ")
    result = objecttier.add_lobbyist_year(dbConn, lobbyist_id, year)
    print()
    if result == 1:
        print("Lobbyist successfully registered.")
    else:
        print("No lobbyist with that ID was found.")



# command5: Set the salutation of a lobbyist
def command5(dbConn):
    lobbyist_id = input("\nEnter the lobbyist ID: ")
    salutation = input("Enter the salutation: ")
    result = objecttier.set_salutation(dbConn, lobbyist_id, salutation)
    print()
    if result == 1:
        print("Salutation successfully set.")
    else:
        print("No lobbyist with that ID was found.")



# main
def main():
    print("** Welcome to the Chicago Lobbyist Database Application **")
    dbConn = sqlite3.connect("Chicago_Lobbyists.db")

    print("\nGeneral Statistics:")
    print(f"  Number of Lobbyists: {objecttier.num_lobbyists(dbConn):,}")
    print(f"  Number of Employers: {objecttier.num_employers(dbConn):,}")
    print(f"  Number of Clients: {objecttier.num_clients(dbConn):,}")
    print()

    while True:
        cmd = input("Please enter a command (1-5, x to exit): ").strip()
        if cmd == "x":
            break
        elif cmd == "1":
            command1(dbConn)
        elif cmd == "2":
            command2(dbConn)
        elif cmd == "3":
            command3(dbConn)
        elif cmd == "4":
            command4(dbConn)
        elif cmd == "5":
            command5(dbConn)
        else:
            print("**Error, unknown command, try again...")
        print()

    dbConn.close()

main()


#
# done
#
