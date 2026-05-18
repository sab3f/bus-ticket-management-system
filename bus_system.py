from Bus import Bus
fixed_fare = 500
from passenger import Passenger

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