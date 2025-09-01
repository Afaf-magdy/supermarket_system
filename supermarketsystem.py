     #supermarket_system
#class product:
class Product:
    def __init__(self, name, price, qty, expiry_days=30, offer=None):
        self.name = name
        self.price = price
        self.qty = qty
        self.expiry_days = expiry_days
        self.offer = offer

    def check_expiry(self):
        if self.expiry_days <= 0:
            print="Expired"
        elif self.expiry_days <= 7:
            return f"Expiring soon ({self.expiry_days} days)"
        return 
    
    def display_info(self):
        note = self.check_expiry()
        return f"{self.name} - Price: {self.price} - Stock: {self.qty} {note}"
#class section:
class Section:
    def __init__(self, name):
        self.name = name
        self.products = {}

    def add_product(self, product):
        self.products[product.name] = product

    def remove_product(self, product_name):
        if product_name in self.products:
            del self.products[product_name]

    def list_products(self):
        result = []
        for key in self.products:
            result.append(self.products[key])
        return result

    def save_to_file(self):
     "Save section inventory to file"
     try:
        filename = f"inventory_{self.name}.txt"
        with open(filename, "w") as file:
            file.write(f"{self.name} Section Inventory")
            file.write("="*20 + "\n")
            for product in self.products.values():
                file.write(product.display_info() + "\n")
        print(f"Inventory saved for {self.name} in file: {filename}")
        return True
     except Exception as e:
        print(f"Error saving file: {e}")
        return False
class Cart:
    def __init__(self):
        self.items = {}

    def add(self, product, qty):
        if product.name in self.items:
            self.items[product.name][1] += qty
        else:
            self.items[product.name] = [product, qty]

    def remove(self, product_name):
        if product_name in self.items:
            del self.items[product_name]

    def calculate_subtotal(self):
        subtotal = 0
        for key in self.items:
            product, qty = self.items[key]
            subtotal += product.price * qty
        return subtotal

    def total(self, seasonal_discount=False):
        total = 0
        for key in self.items:
            product, qty = self.items[key]
            qty_to_pay = (qty + 1) // 2 if product.offer == 'buy1get1' else qty
            total += qty_to_pay * product.price
        
        discounts = 0
        original_total = total
        
        if total > 3000:
            discount_5 = total * 0.05
            total -= discount_5
            discounts += discount_5
        
        if seasonal_discount:
            discount_10 = total * 0.1
            total -= discount_10
            discounts += discount_10
        
        return total, original_total, discounts

    def summary(self):
        lines = []
        subtotal = self.calculate_subtotal()
        lines.append(f"Subtotal: {subtotal:.2f} EGP")
        
        for key in self.items:
            product, qty = self.items[key]
            lines.append(f"{product.name} x{qty} = {product.price*qty}")
        
        total_after_discounts = self.total()[0]
        lines.append(f"Total after discounts: {total_after_discounts:.2f} EGP")
        return 

class Staff:
    def __init__(self, name, position, salary, password):
        self.name = name
        self.position = position
        self.salary = salary
        self.password = password
        self.attendance = {}
    
    def mark_attendance(self, date, status="present"):
        self.attendance[date] = status
    
    def get_attendance_report(self):
        total_days = len(self.attendance)
        present_days = 0
        for status in self.attendance.values():
            if status == "present":
                present_days += 1
        return total_days, present_days

    def display_info(self):
        return f"{self.name} - {self.position} - Salary: {self.salary} EGP"

class Manager(Staff):
    def __init__(self, name, salary, password):
        super().__init__(name, "Manager", salary, password)
    
    def add_staff_member(self, supermarket, staff):
        if staff.name not in supermarket.staff:
            supermarket.staff[staff.name] = staff
            return True
        return False
    
    def remove_staff_member(self, supermarket, staff_name):
        if staff_name in supermarket.staff:
            del supermarket.staff[staff_name]
            return True
        return False
    
    def generate_sales_report(self, supermarket):
        report = "Sales Report "
        report += f"Total Sales: {supermarket.sales:.2f} EGP\n"
        report += f"Daily Sales: {supermarket.daily_sales:.2f} EGP\n"
        report += f"Weekly Sales: {supermarket.weekly_sales:.2f} EGP\n"
        report += f"Monthly Sales: {supermarket.monthly_sales:.2f} EGP\n"
        
        report += "Section Performance "
        for section_name in supermarket.section_orders:
            orders = supermarket.section_orders[section_name]
            report += f"{section_name}: {orders} orders\n"
        
        most_sec, most_orders = supermarket.most_requested_section()
        report += f"\nMost Popular Section: {most_sec} ({most_orders} orders)\n"
        return report
    
    def generate_staff_report(self, supermarket):
        report = "Staff Report "
        for staff_name in supermarket.staff:
            staff = supermarket.staff[staff_name]
            total_days, present_days = staff.get_attendance_report()
            report += f"{staff.name} ({staff.position}): {present_days}/{total_days} days present\n"
        return report

    def save_staff_to_file(self, supermarket):
        "save data staff in file "
        try:
            with open("staff_data.txt", "w") as file:
                file.write(" Staff Information ")
                file.write("="*15 + "\n")
                file.write("Name - Position - Salary\n")
                file.write("="*15 + "\n")
                for staff in supermarket.staff.values():
                    file.write(staff.display_info() + "\n")
            print("  save staff data is success: staff_data.txt") 

            print("file staff data")
            print("="*15)
            with open("staff_data.txt", "r") as file:
                content = file.read()
                print(content)
                
            return True
        except Exception as e:
            print(f" it is wrong in file {e}")
            return False

class Supermarket:
    def __init__(self, name):
        self.name = name
        self.sections = {}
        self.staff = {}
        self.sales = 0
        self.daily_sales = 0
        self.weekly_sales = 0
        self.monthly_sales = 0
        self.section_orders = {}

    def add_section(self, section):
        self.sections[section.name] = section
        self.section_orders[section.name] = 0

    def list_sections(self):
        result = []
        for key in self.sections:
            result.append(key)
        return result

    def checkout(self, cart, payment_method, seasonal_discount=False):
        total, original_total, discounts = cart.total(seasonal_discount)
        self.sales += total
        self.daily_sales += total
        self.weekly_sales += total
        self.monthly_sales += total

        for key in cart.items:
            product, qty = cart.items[key]
            product.qty -= qty
            for sec_key in self.sections:
                sec = self.sections[sec_key]
                if product.name in sec.products:
                    self.section_orders[sec.name] += qty

        return total, original_total, discounts

    def most_requested_section(self):
        max_section = None
        max_orders = 0
        for key in self.section_orders:
            if self.section_orders[key] > max_orders:
                max_orders = self.section_orders[key]
                max_section = key
        return max_section, max_orders

    def save_all_inventory(self):
        "save stock in file"
        print(" save stock in section ")
        success_count = 0
        for section_name, section in self.sections.items():
            if section.save_to_file():
                success_count += 1
        print(f"it save {success_count}in {len(self.sections)} sections")
        
        if success_count > 0:
            first_section = list(self.sections.keys())[0]
            filename = f"inventory_{first_section}.txt"
            try:
                print(f" file {filename}:")
                print("="*15)
                with open(filename, "r") as file:
                    content = file.read()
                    print(content)
            except:
                print(f"file {filename}")

class Delivery:
    def __init__(self):
        self.orders = []

    def add_order(self, customer_name, address, phone, cart, total_amount, original_total, discounts, payment_method, seasonal_discount):
        receipt = print_receipt(cart, None, payment_method, total_amount, original_total, discounts, customer_name, seasonal_discount)
        
        order = {
            "name": customer_name,
            "address": address,
            "phone": phone,
            "cart_summary": receipt,
            "total": total_amount
        }
        self.orders.append(order)
        print("Delivery order added") 

def print_receipt(cart, supermarket, payment_method, total_paid, original_total, discounts, customer_name="", seasonal_discount=False):
    receipt_content = "\n" + "="*50 + "\n"
    receipt_content += " Supermarket\n"
    receipt_content += "Electronic Receipt\n"
    receipt_content += "="*50 + "\n"
    
    if customer_name:
        receipt_content += f"Customer: {customer_name}\n"
    
    receipt_content += "Product        Qty     Price   Total\n"
    receipt_content += "-"*50 + "\n"
    
    items = []
    for key in cart.items:
        items.append(cart.items[key])
    
    total_items = 0
    for i in range(len(items)):
        product, qty = items[i]
        total_items += qty
    receipt_content += "-"*50 + "\n"
    
    receipt_content += f"Total before discounts:  {original_total:.2f} EGP\n"
    
    if original_total > 3000:
        discount_5 = original_total * 0.05
        receipt_content += f"5% discount:-{discount_5:.2f} EGP\n"
    
    if seasonal_discount:
        temp_total = original_total
        if original_total > 3000:
            temp_total = original_total - discount_5
        discount_10 = temp_total * 0.1
        receipt_content += f"10% seasonal discount: -{discount_10:.2f} EGP\n"
    
    receipt_content += f"Total discounts:        -{discounts:.2f} EGP\n"
    receipt_content += "-"*50 + "\n"
    
    receipt_content += f"Total Amount:           {total_paid:.2f} EGP\n"
    receipt_content += f"Payment Method:         {payment_method}\n"
    receipt_content += "="*50 + "\n"
    receipt_content += f"Total Items: {total_items}\n"
    
    if original_total > 0:
        discount_percentage = (discounts / original_total) * 100
        receipt_content += f"Total discount: {discount_percentage:.1f}%\n"
    
    receipt_content += "Thank you for shopping!\n"
    receipt_content += "="*50 + "\n"
    
    print(receipt_content)
    
    try:
        file_name = f"receipt_{customer_name if customer_name else 'customer'}.txt"
        with open(file_name, "w") as file:
            file.write(receipt_content)
        print(f"file is save: {file_name}")

        print("is recoept contain:")
        print("="*30)
        with open(file_name, "r") as file:
            content = file.read()
            print(content)
            
    except Exception as e:
        print(f"wrong in reciept: {e}")
    
    return receipt_content
def admin_login():
    print("Admin Login")
    username = input("Username: ")
    password = input("Password: ")
    
    if username == "admin" and password == "123":
        return True
    return False

def staff_login(supermarket):
    print("Staff Login")
    staff_name = input("Staff Name: ")
    password = input("Password: ")
    
    if staff_name in supermarket.staff:
        staff = supermarket.staff[staff_name]
        if staff.password == password:
            return staff
    return None

def admin_dashboard(supermarket):
    while True:
        print("Admin Dashboard ")
        print("1. View Sales Reports")
        print("2. View Staff Reports")
        print("3. Manage Staff")
        print("4. Mark Staff Attendance")
        print("5. Save Staff Data to File")
        print("6. Save Inventory to Files")
        print("7. Exit Admin Panel")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            manager = None
            for staff in supermarket.staff.values():
                if staff.position == "Manager":
                    manager = staff
                    break
            if manager:
                report = manager.generate_sales_report(supermarket)
                print(report)
            
        elif choice == "2":
            manager = None
            for staff in supermarket.staff.values():
                if staff.position == "Manager":
                    manager = staff
                    break
            if manager:
                report = manager.generate_staff_report(supermarket)
                print(report)
            
        elif choice == "3":
            print("1.Add Staff")
            print("2. Remove Staff")
            sub_choice = input("Choose: ")
            
            if sub_choice == "1":
                name = input("Staff Name: ")
                position = input("Position: ")
                salary = float(input("Salary: "))
                password = input("Password: ")
                
                if position.lower() == "manager":
                    new_staff = Manager(name, salary, password)
                else:
                    new_staff = Staff(name, position, salary, password)
                
                manager = None
                for staff in supermarket.staff.values():
                    if staff.position == "Manager":
                        manager = staff
                        break
                if manager and manager.add_staff_member(supermarket, new_staff):
                    print("Staff member added successfully!")
                else:
                    print("Staff name already exists!")
                    
            elif sub_choice == "2":
                staff_name = input("Enter Staff Name to remove: ")
                manager = None
                for staff in supermarket.staff.values():
                    if staff.position == "Manager":
                        manager = staff
                        break
                if manager and manager.remove_staff_member(supermarket, staff_name):
                    print("Staff member removed successfully!")
                else:
                    print("Staff name not found!")
                    
        elif choice == "4":
            date = input("Enter date (YYYY-MM-DD): ")
            for staff_name in supermarket.staff:
                staff = supermarket.staff[staff_name]
                if staff.position != "Manager":
                    status = input(f"Mark attendance for {staff.name} (present/absent): ")
                    staff.mark_attendance(date, status)
            print("Attendance marked for all staff!")
            
        elif choice == "5":
            manager = None
            for staff in supermarket.staff.values():
                if staff.position == "Manager":
                    manager = staff
                    break
            if manager:
                manager.save_staff_to_file(supermarket)
            
        elif choice == "6":
            supermarket.save_all_inventory()
            
        elif choice == "7":
            break
        else:
            print("Invalid option!")

def staff_dashboard(staff, supermarket):
    while True:
        print(f" Staff Dashboard - {staff.name}")
        print("1. View My Attendance")
        print("2. Process Sale")
        print("3. View Product Stock")
        print("4. Exit Staff Panel")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            total_days, present_days = staff.get_attendance_report()
            print(f"Attendance: {present_days}/{total_days} days present")
            
        elif choice == "2":
            customer_cart = Cart()
            print("Processing sale")
            
        elif choice == "3":
            print("Current Stock:")
            for section_name in supermarket.sections:
                print(f"\n{section_name}:")
                for product in supermarket.sections[section_name].list_products():
                    print(f"  {product.display_info()}")
                    
        elif choice == "4":
            break
        else:
            print("Invalid option!")
def select_user_type():
    while True:
        print("\n" + "="*40)
        print("    WELCOME TO FAMILY SUPERMARKET")
        print("="*40)
        print("1. Customer")
        print("2. Staff")
        print("3. Admin")
        print("4. Exit")
        print("="*10)
        
        choice = input("Please select your user type (1-4): ")
        
        if choice == "1":
            return "customer"
        elif choice == "2":
            return "staff"
        elif choice == "3":
            return "admin"
        elif choice == "4":
            print("Thank you for visiting Family Supermarket!")
            return "exit"
        else:
            print("Invalid choice! Please select 1, 2, 3, or 4.")

market = Supermarket("welcome in Supermarket")
delivery_system = Delivery()
sections_names = ["Dairy","Meat","Bakery","Fruits&Veg","Cheese","Detergents","FrozenMeat","FrozenVeg","HomeGoods","Sweets"]

for name in sections_names:
    market.add_section(Section(name))
market.sections["Detergents"].add_product(Product("Liquid Soap",50,20,30,'buy1get1'))
market.sections["Detergents"].add_product(Product("Laundry Powder",120,15,20,'buy1get1'))
market.sections["Fruits&Veg"].add_product(Product("Apple",10,50,5))
market.sections["Fruits&Veg"].add_product(Product("Banana",8,40,2))
market.sections["Dairy"].add_product(Product("Milk",15,30,3))
market.sections["Meat"].add_product(Product("Beef",200,10,10))
market.sections["Sweets"].add_product(Product("Chocolate Cake",80,10,15))

manager = Manager("Ahmed Mohamed", 5000, "123")
market.staff["Ahmed Mohamed"] = manager

staff1 = Staff("Ali Hassan", "Cashier", 2000, "234")
staff2 = Staff("Fatma Mahmoud", "Stock Clerk", 1800, "567")
market.staff["Ali Hassan"] = staff1
market.staff["Fatma Mahmoud"] = staff2

print("Welcome in Supermarket!")

while True:
    user_type = select_user_type()
    
    if user_type == "exit":
        break
        
    elif user_type == "staff":
        staff_member = staff_login(market)
        if staff_member:
            staff_dashboard(staff_member, market)
        else:
            print("Invalid staff credentials!")
            
    elif user_type == "admin":
        if admin_login():
            admin_dashboard(market)
        else:
            print("Invalid admin credentials!")
            
    elif user_type == "customer":
        cart = Cart()
        seasonal = input("Is it Ramadan? Apply seasonal discount? (yes/no): ").lower() == "yes"

        while True:
            print("\nAvailable Sections:")
            for i, sec_name in enumerate(market.list_sections(), 1):
                print(f"{i}. {sec_name}")
            
            sec_choice = input("Choose a section number or type 'exit': ")
            if sec_choice.lower() == "exit":
                break
            
            if sec_choice.isdigit():
                sec_index = int(sec_choice) - 1
                sections_list = market.list_sections()
                
                if 0 <= sec_index < len(sections_list):
                    sec_name = sections_list[sec_index]
                    section = market.sections[sec_name]
                    products = section.list_products()
                    
                    print(f"\nAvailable Products in {sec_name}:")
                    for j, product in enumerate(products, 1):
                        print(f"{j}. {product.display_info()}")
                    
                    prod_choice = input("Choose a product number or type 'back': ")
                    if prod_choice.lower() == "back":
                        continue
                    
                    if prod_choice.isdigit():
                        prod_index = int(prod_choice) - 1
                        if 0 <= prod_index < len(products):
                            qty = int(input("Enter quantity: "))
                            if qty <= products[prod_index].qty:
                                cart.add(products[prod_index], qty)
                                print(f"Added {qty} x {products[prod_index].name} to cart")
                            else:
                                print("Not enough stock!")
                        else:
                            print("Invalid product number!")
                    else:
                        print("Invalid choice!")
                else:
                    print("Invalid section number!")
            else:
                print("Please enter a valid number!")

        if len(cart.items) > 0:
            print("\nYour Cart:")
            print(cart.summary())
            method = input("Choose payment method (Cash/Wallet/Card): ")
            total_paid, original_total, discounts = market.checkout(cart, method, seasonal)
            
            print(f"Payment Summary ")
            print(f"Subtotal: {cart.calculate_subtotal():.2f} EGP")
            print(f"Total before discounts: {original_total:.2f} EGP")
            print(f"Total discounts: -{discounts:.2f} EGP")
            print(f"Total Amount: {total_paid:.2f} EGP")
            print("Thank you!")
            
            print_receipt(cart, market, method, total_paid, original_total, discounts, "", seasonal)

        deliver = input("Do you want delivery? (yes/no): ").lower()
        if deliver == "yes":
            customer_name = input("Customer Name: ")
            address = input("Address: ")
            phone = input("Phone Number: ")
            delivery_system.add_order(customer_name, address, phone, cart, total_paid, original_total, discounts, method, seasonal)

        print("\nStock after shopping:")
        for sec_name in market.sections:
            print(f"\nSection: {sec_name}")
            section = market.sections[sec_name]
            for product in section.list_products():
                print(f"  {product.display_info()}")

        most_sec, most_orders = market.most_requested_section()
        print(f"\nMost requested section today: {most_sec} with {most_orders} orders")
        print(f"Daily Revenue: {market.daily_sales:.2f} EGP")
        print(f"Weekly Revenue: {market.weekly_sales:.2f} EGP")
        print(f"Monthly Revenue: {market.monthly_sales:.2f} EGP")

print("\nThank you for using Family Supermarket System!")
