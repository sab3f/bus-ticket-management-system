from bus_system import BusSystem
from admin import Admin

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