#           ------ Hotel Management System -------
import json
# load file if not found then create and put rooms data in json file
try:
    with open('hotel_room.json','r') as file:
        rooms = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    rooms = {
        100 : {"type": "Standard","price": 1500, "status": "Available"},
        101 : {"type": "Standard","price": 1500, "status": "Available"},
        102 : {"type": "Standard","price": 1500, "status": "Available"},

        103 : {"type": "Delux","price": 5000, "status": "Available"},
        104 : {"type": "Delux","price": 5000, "status": "Available"},
        105 : {"type": "Delux","price": 5000, "status": "Available"},

        106 : {"type": "Suite","price": 7000, "status": "Available"},
        107 : {"type": "Suite","price": 7000, "status": "Available"},
        108 : {"type": "Suite","price": 7000, "status": "Available"},
    }

    with open('hotel_room.json','w') as file:
        json.dump(rooms,file,indent=4)

    with open('hotel_room.json','r') as file:
        rooms = json.load(file)
# load customer data
try:
    with open("customer_data.json","r") as file:
        customer = json.load(file)
    if not isinstance(customer,list):
        customer = []
except (FileNotFoundError,json.JSONDecodeError):
    customer = []

# menu of this program
while True:
    print("1. View Available Rooms\n2. Check-in Customer\n3. Check-out Customer\n4. View All Customers\n5. Search Customers\n6. Delete Customer Record\n7. Exit")
    user_choice = int(input("Enter your choice (1-7): "))

    # 1. view available rooms 
    if user_choice == 1:
        with open('hotel_room.json','r') as file:
            rooms = json.load(file)
        found = False
        for room_no, details in rooms.items():   # loop through key-value pairs
            if details["status"] == "Available":
                print(f"Room No: {room_no} | Type: {details['type']} | Price: Rs {details['price']}\n")
                found = True
        if not found:
            print("No rooms are available")

    # 2. check- in customer
    elif user_choice == 2:
        with open('hotel_room.json','r') as file:
            rooms = json.load(file)
        found = False
        for room_no, details in rooms.items():
            if details["status"] == "Available":
                print(f"Room No: {room_no} | Type: {details['type']} | Price: Rs {details['price']}\n")
                found = True
        if not found:
            print('No rooms are available.') 
        try:
            room_num = int(input('Select the Room no to Book: '))
            if room_num not in rooms or rooms[room_num]["status"] != "Available":
                    print("❌ Room not available or invalid room number.")
            else:
                customer_name = input("Your Full Name: ").strip().title()
                phone_no = input('Your Phone Number: ')
                stay_days = int(input('How many days you stay?: '))
                price = rooms[room_num]['price']
                room_cost = price * stay_days

                customer_record = {
                    "Name":customer_name,
                    "Phone No": phone_no,
                    "Room No": room_num,
                    "Days": stay_days,
                    "Room Price": price,
                    "Room cost": room_cost,
                    "Food bill": 0 
                }
                rooms[room_num]['status'] = 'Occupied'
                
                customer.append(customer_record)
                with open("customer_data.json","w") as file:
                    json.dump(customer,file,indent=4)
                
                with open('hotel_room.json','w') as file:
                    json.dump(rooms,file,indent=4)
                
                print(f"\n✅ Room {room_num} booked successfully!\n")
                print(f"Customer Name: {customer_name} | Days: {stay_days} | Total Cost: Rs {room_cost}")
        except ValueError:
            print('Invalid Input!\nPlease Enter a Valid Input\n.')
    # 3. Check-out + Generating Bill's
    elif user_choice == 3:

        with open('hotel_room.json','r') as file:
            rooms = json.load(file)
            rooms = {k: v for k,v in rooms.items()}

        with open("customer_data.json","r") as file:
            customer = json.load(file)
        try:
            room_num  = int(input('Enter room no to check-out: '))
        except ValueError:
                print('❌ Please enter your valid room no.')
        else:
            found = None
            for record in customer:
                if record['Room No'] == room_num:
                    found = record
                    break
            if not found:
                print("❌ No Customer found in this room.")
            else:
                try:
                    food_bill = float(input('Enter Food Bill Amount: '))
                except ValueError:
                    print("❌ Invalid Input! Food bill must be a number.")    
                else:
                    found['Food bill'] = food_bill
                    room_cost = found['Room cost']
                    stay_days = found['Days']
                    total_cost = room_cost + food_bill
                    gst = total_cost * 0.18
                    final_bill = total_cost + gst
                    
                    print(f"______FINAL BILL______\nCustomer Name: {found['Name']}\nRoom No: {found['Room No']}\nDays Stayed: {found['Days']}\nRoom Cost: Rs.{found['Room Price']} x {found['Days']} = Rs.{room_cost}\nFood Bill: Rs.{food_bill}\nGST 18% : Rs.{gst}\nTotal Payable Amount: Rs.{final_bill}")
                #Remove customer from list
                customer.remove(found)
                
                #Mark room as Available
                rooms[room_num]['status'] = 'Available'
                
                #Save update data
                with open("customer_data.json", "w") as file:
                    json.dump(customer, file, indent=4)

                with open('hotel_room.json','w') as file:
                    json.dump(rooms,file,indent=4)
                print(f"✅ Customer Successfully Checked out from Room {room_num}.")
    # 4. Display the customer
    elif user_choice == 4:    
        with open("customer_data.json","r") as file:
            customer = json.load(file)

        if not customer:
            print('No customer record found!')
        else:
            for customers in customer:
                print(f"----- All customer Details -----\nCustomer Name: {customers['Name']}\nPhone No: {customers['Phone No']}\nRoom No: {customers['Room No']}\nRoom Price: {customers['Room Price']}\nDays Stayed: {customers['Days']}\nRoom Cost: {customers['Room cost']}\nFood Bill: {customers['Food bill']}\n")
    # 5. Search customer by name
    elif user_choice == 5:
        with open("customer_data.json","r") as file:
            customer = json.load(file)
        try:
            ask_name = input('Enter Customer Name to seach: ').strip().title()
            ask_room = int(input('Enter Room No to search: '))
        except ValueError:
            print('Please enter a valid input!')
        found = False
        for cust in customer:
            if ask_name in cust['Name'] and ask_room in cust['Room No']:
                print(f"--- Customer Found --- \nCustomer Name: {cust['Name']}\nPhone No: {cust['Phone No']}\nRoom No: {cust['Room No']}\nRoom Price: {cust['Room Price']}\nDays Stayed: {cust['Days']}\nRoom Cost: {cust['Room cost']}\nFood Bill: {cust['Food bill']}")
            found = True
        if not found:
            print("Customer Not found") 
    # 6. Delete customer record
    elif user_choice == 6:
        with open("customer_data.json","r") as file:
            customer = json.load(file)
        with open('hotel_room.json','r') as file:
            rooms = json.load(file)
        
        try:
            ask_name = input('Enter Customer Name to Delete record: ').strip().title()
            ask_room = int(input('Enter Room No to Delete record: '))
        except ValueError:
            print('Please enter a valid input!')
        found = False
        for cust in customer:
            if ask_name in cust['Name'] and ask_room in cust['Room No']:
                customer.remove(cust)
            found = True
            with open('customer_data.json','w') as file:
                json.dump(customer,file,indent=4)

            rooms[ask_room]['status'] = 'Available'
            with open('hotel_room.json','w') as file:
                json.dump(rooms,file,indent=4)
            
            print('Customer Record Delete Successfully ✅')

        if not found:
            print('Customer Record not found!')
    # 7.Exit
    elif user_choice == 7:
        print('Exiting From this Program...')
        break
    else:
        print('Try Again...')