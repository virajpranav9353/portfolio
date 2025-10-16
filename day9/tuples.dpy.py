# Location Tracker using tuples

# Sample data: list of tuples
locations = [
    (37.7749, -122.4194, "San Francisco"),
    (34.0522, -118.2437, "Los Angeles"),
    (40.7128, -74.0060, "New York")
]

def show_locations():
    print("\nVisited Locations:")
    for lat, lon, name in locations:
        print(f"{name} - (Lat: {lat}, Lon: {lon})")

def add_location():
    name = input("Enter location name: ")
    lat = float(input("Enter latitude: "))
    lon = float(input("Enter longitude: "))
    new_location = (lat, lon, name)
    locations.append(new_location)
    print(f"Added {name}!")

def search_location():
    search = input("Enter name to search: ").lower()
    found = False
    for lat, lon, name in locations:
        if search in name.lower():
            print(f"Found: {name} - (Lat: {lat}, Lon: {lon})")
            found = True
    if not found:
        print("No matching location found.")

def menu():
    while True:
        print("\n1. Show Locations\n2. Add Location\n3. Search\n4. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            show_locations()
        elif choice == '2':
            add_location()
        elif choice == '3':
            search_location()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

# Run the program
menu()
