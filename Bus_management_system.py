fixed_fare = 500

class Bus:
    def __init__(self,number,route,total_seats):
        self.number = number
        self.route = route
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seat(self):
        if self.available_seats() > 0:
            self.booked_seats += 1
            return True
        return False

class Passenger:
    def __init__(self,name,phone,bus):
        self.name = name
        self.phone = phone 
        self.bus = bus 

class Admin:
    def __init__(self,username,password):
        self.username = username
        self.password = password 

    def login(self,username,password):
        return self.username == username and self.password == password    
    
class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []   

    def add_bus(self,number,route,seats):
        for bus in self.buses:
            if bus.number == number:
                print('Bus already exists!')
                return 
        new_bus = Bus(number,route,seats)
        self.buses.append(new_bus) 
        print('Bus added successfully!')
    
    def book_ticket(self,bus_number,name,phone):
        for bus in self.buses:
            if bus.number == bus_number:
                if bus.book_seat():
                    passenger = Passenger(name,phone,bus)
                    self.passengers.append(passenger)

                    print('\n------ TICKET BOOKED SUCCESSFULLY ------')
                    print(f'Passenger Name : {name}')
                    print(f'Phone Number   : {phone}')
                    print(f'Bus Number     : {bus.number}')
                    print(f'Route          : {bus.route}')
                    print(f'Seat Number    : {bus.booked_seats}')
                    print(f'Fare           : BDT {fixed_fare}')
                    print('======================================')
                    
                else:
                    print('No seats available.')
                return
        
        print('Bus not found!(invalid bus number)')    
    
    def show_buses(self):
        if len(self.buses) == 0:
            print('\nNo buses available.')
            return
        
        print('\n--------- BUS LIST ---------')
        for bus in self.buses:
            print(f'Bus Number     : {bus.number}')
            print(f'Route          : {bus.route}')
            print(f'Total Seats    : {bus.total_seats}')
            print(f'Available Seats: {bus.available_seats()}')
            print('-------------------------------')       

system = BusSystem()
admin = Admin('admin','1234')

while True:
    print('\n========= MAIN MENU =========')
    print('1.Admin Login')
    print('2.Book Ticket')
    print('3.View Buses')
    print('4.Exit')
    
    choice = int(input('Enter your choice : '))

    if choice == 1:
        username = input('Enter username : ')
        password = input('Enter password : ')

        if admin.login(username,password):
            print('\nAdmin Login Successfull!')

            while True:
                print('\n========= ADMIN MENU =========')
                print('1.Add Bus')
                print('2.View All Buses')
                print('3.Logout')

                admin_choice = int(input('Enter your choice : '))

                if admin_choice == 1:
                    
                    number = input('Enter bus number : ')
                    route = input('Enter route : ')
                    seats = int(input('Enter total seats: '))
                    
                    system.add_bus(number,route,seats)

                elif admin_choice == 2:
                    system.show_buses()

                elif admin_choice == 3:
                    print('Logged out successfully.')
                    break 
                
                else:
                    print('Invalid choice.')
        else:
            print('Invalid username or password.')

    elif choice == 2:
        bus_number = input('Enter bus number : ')
        name = input('Enter passenger name : ')
        phone = input('Enter phone number : ')

        system.book_ticket(bus_number,name,phone)

    elif choice == 3:
        system.show_buses()

    elif choice == 4:
        print('Thank You')
        break    
    
    else:
        print('Invalid choice.')
    

    