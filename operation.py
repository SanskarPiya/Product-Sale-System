#Importing required module for the program
import datetime
from read import read_products


def get_valid_choice():
    """
        Summary: Prompts user for a valid menu choice (1/2/3) until valid input is provided
        Parameters: None
        Returns: str - Validated user choice from available options
    """
    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice in ["1", "2", "3"]:
            return choice
        print("\n--Invalid Input--\n")
    
def get_customer_name():
    """
        Summary: Collects and formats customer name by replacing spaces with underscores
        Parameters: None
        Returns: str - A valid customer name without spaces
    """
    while True:
        raw_name = input("Customer name: ")
        customer_name = raw_name.replace(" ", "_")
        if customer_name != "":
            return customer_name
        print("--Name cannot be empty--")

def get_supplier_name():
    """
        Summary: Collects and formats supplier name by replacing spaces with underscores
        Parameters: None
        Returns: str - Sanitized supplier name without spaces   
    """
    while True:
        raw_supplier = input("Supplier name: ")
        supplier_name = raw_supplier.replace(" ", "_")
        if supplier_name != "":
            return supplier_name
        print("--Supplier name cannot be empty--")

def get_valid_quantity():
    """
        Summary: Validates user input for positive integer purchase quantity
        Parameters: None
        Returns: int - Validated quantity greater than 0
    """
    while True:
        quantity_input = input("Enter quantity: ")
        try:
            quantity = int(quantity_input)
            if quantity <= 0:
                print("--Must buy atleast 1!--\n")
                continue
            return quantity
        except ValueError:
            print("--Please enter a valid number--")
        
def get_restock_quantity():
    """
        Summary: Validates user input for positive integer restock quantity
        Parameters: None
        Returns: int - Validated restock quantity greater than 0 
    """
    while True:
        qty_input = input("Quantity to restock: ")
        try:
            qty = int(qty_input)
            if qty <= 0:
                print("--Quantity must be positive--")
                continue
            return qty
        except ValueError:
            print("--Enter a valid number--")

def show_terminal_bill(invoice_lines):
    """
        Summary: Displays formatted invoice lines in terminal-friendly format
        Parameters:
            invoice_lines (list): List of strings representing invoice content
        Returns: None
    """ 
    print("\n" + ("=" * 60))
    print("\t\t TERMINAL BILL")
    print("=" * 60)
    '''
        Replacing "slash t " by " "
        and "slash n" by ""
    '''
    for line in invoice_lines:
        clean_line = line.replace("\t", "   ").replace("\n", "")
        print(clean_line)
    print("=" * 60 + "\n")

def low_product_stock(product, quantity):
    """
        Summary: Checks product stock against requested quantity
        Parameters:
            product (dict): Product dictionary containing stock information
            quantity (int): Requested purchase quantity
        Returns: str/None - Warning message if stock insufficient, None otherwise
    """
    if product["stock"] < quantity:
        return "--Only " + str(product["stock"]) + " in stock. Cannot fulfill order.--"
    
def validate_process_cart(product_list,cart, customer_name):   
    """
        Summary: Validates cart contents and generates sales transaction details
        Parameters:
            product_list (list): Current inventory of products
            cart (dict): Dictionary of items to purchase
            customer_name (str): Name of purchasing customer
        Returns: tuple - (bool validity status, list invoice lines, float total amount, dict stock backup) 
    """ 
    total_amount = 0
    invoice_lines = []
    valid_transaction = True
    stock_backup = {} 
    for p in product_list:
        stock_backup[p["id"]] = p["stock"]

    for pid,item in cart.items():
        product = item["product"]
        total_qty = item["quantity"]
        free = total_qty // 3
        total_needed = total_qty + free

        #For insufficient product stock 
        if product["stock"] < total_needed:
            stock = product["stock"]
            full_groups = stock // 4
            remainder = stock % 4
            adjusted_remainder = remainder - (remainder // 3)
            max_limit = (3 * full_groups) + adjusted_remainder
            max_free = max_limit // 3
            print("\n--Cannot buy " + str(total_qty) + " of " + product['name'] + ". Max allowed: " + str(max_limit) + " (+" + str(max_free) + " free).--")
            valid_transaction = False
            break

    if not valid_transaction:
        return False, None, None, stock_backup
    
    if valid_transaction:
        invoice_lines = []

        invoice_lines.append("\n\t\t\t---------- We Care ----------")
        invoice_lines.append("\t\t\t *** MEGA MART PVT. LTD ***")
        invoice_lines.append("\t\t\t  Kamal Pokhari, Kathmandu")
        invoice_lines.append("\t\t\t   Mobile:  9856325669")
        invoice_lines.append("\t\t\t    www.wecare.com.np")
        invoice_lines.append("\t\t\t** Abbreviated Tax Invoice **\n")
        invoice_lines.append("*" * 60)
        #Getting current date in year-month-day
        date = str(datetime.datetime.now().year) + "-" + str(datetime.datetime.now().month) + "-"+ str(datetime.datetime.now().day)
        invoice_lines.append("Bill Date: " + date)
        invoice_lines.append("Customer: " + customer_name.replace("_", " "))
        invoice_lines.append("-" * 60)
        invoice_lines.append("Items Purchased:\n")
        invoice_lines.append("Product Name       Brand         Qty   Cost/Unit   Total")
        invoice_lines.append("-" * 60)

        for pid, item in cart.items():
            product = item["product"]
            total_qty = item["quantity"]
            free = total_qty // 3
            product["stock"] -= (total_qty + free)
            sell_price = product["cost_price"] * 2
            total_price = total_qty * sell_price
            total_amount += total_price
                    
            # Building invoice line manually
            line = product["name"]
            line += " " * (20 - len(product["name"]))
            line += product["brand"] + " " * (14 - len(product["brand"]))
            line += str(total_qty) + " paid + " + str(free) + " free"
            line += " " * (20 - len(" paid + ".join([str(total_qty), str(free)]) + " free"))
            line += "Rs" + str(total_price)

            invoice_lines.append(line+"\n")

        invoice_lines.append("-" * 60)
        invoice_lines.append("   NetTotal:" + (" "*17) + "Rs " + str(total_amount))
        invoice_lines.append("-" * 60)
        invoice_lines.append("   GrossAmt:" + (" "*17) + "Rs " + str(total_amount))
        invoice_lines.append("-" * 60)
        invoice_lines.append("   Grand Total:" + (" "*15) + "Rs " + str(total_amount))
        invoice_lines.append("-" * 60)
        invoice_lines.append("   TIME: " + str(datetime.datetime.now().hour) +":" +  str(datetime.datetime.now().minute))
        invoice_lines.append("-" * 60)
        invoice_lines.append("\t\t\t  C O N D I T I O N S   A P P L Y   ")
        invoice_lines.append("\t\t\t1. Exchange/Return within 7 days with")
        invoice_lines.append("\t\t\t\tReceipt except Saturday\n")
        invoice_lines.append("\t\t\tThank You For Shopping At WE CARE \n")
        invoice_lines.append("=" * 60)

        return valid_transaction, invoice_lines, total_amount, stock_backup
    
def restore_stock(product_list ,stock_backup):
    """
        Summary: Restores product stock levels from backup data
        Parameters:
            product_list (list): Current inventory to modify
            stock_backup (dict): Backup stock values by product ID
        Returns: None 
    """
    for p in product_list:
        p["stock"] = stock_backup[p["id"]]
    print("\n--Transaction cancelled. Stock restored.--\n\n")


def get_new_cost(product):
    """
        Summary: Handles cost price update logic for restocked products
        Parameters:
            product (dict): Product dictionary to potentially update
        Returns: int - Updated cost price if modified, original price otherwise 
    """
    while True:
        update = input("Update cost price for " + product["name"] + "? (yes/no): ").lower()
        if update == "yes" or update == "no":
            break
        print("--Invalid input. Enter 'yes' or 'no'--")

    new_cost = product["cost_price"]    
    if update == "yes":
        while True:
            try:
                new_cost = int(input("New cost price: "))
                if new_cost <= 0:
                    print("--Price must be positive--")
                    continue
                break
            except ValueError:
                print("--Enter a valid number--")
    return new_cost

def process_restock(product_list, restock_cart, supplier_name):
    """
        Summary: Processes restock transactions and generates restock invoice
        Parameters:
            product_list (list): Current inventory to update
            restock_cart (dict): Restock items with quantities and costs
            supplier_name (str): Name of supplying vendor
        Returns: tuple - (list invoice lines, float grand total with VAT)  
    """

    total_before_vat = 0
    invoice_lines = []
    date = str(datetime.datetime.now().year) + "-" + str(datetime.datetime.now().month) + "-" + str(datetime.datetime.now().day)
            
    # Invoice Header
    invoice_lines.append("\n\t\t\t---------- We Care ----------")
    invoice_lines.append("\t\t\t *** Restock Invoice ***")
    invoice_lines.append("\t\t\t  Kamal Pokhari, Kathmandu")
    invoice_lines.append("\t\t\t   Mobile:  9856325669")
    invoice_lines.append("\t\t\t    www.wecare.com.np")
    invoice_lines.append("\t\t\t** Abbreviated Tax Invoice **\n")
    invoice_lines.append("*" * 60)

    invoice_lines.append("Supplier: " + supplier_name.replace("_", " "))
    invoice_lines.append("Date: " + date)
    invoice_lines.append("-" * 60)
    invoice_lines.append("Items Purchased:\n")
    invoice_lines.append("Product Name       Brand         Qty   Cost/Unit   Total")
    invoice_lines.append("-" * 60)

    # Calculate totals and update stock
    for pid, item in restock_cart.items():
        product = item["product"]
        qty = item["quantity"]
        new_cost = item["new_cost"]

        # Update stock and cost price
        product["stock"] += qty
        product["cost_price"] = new_cost  # Update cost price

        # Invoice line
        line = product["name"]
        line += " " * (20 - len(product["name"]))
        line += product["brand"] + " " * (14 - len(product["brand"]))
        line += str(qty) + " " * (5 - len(str(qty)))
        line += str(new_cost) + " " * (10 - len(str(new_cost)))
        total = qty * new_cost
        line += str(total)
        invoice_lines.append(line)

        total_before_vat += total

    # Calculate VAT and Grand Total
    vat = total_before_vat * 0.13
    grand_total = total_before_vat + vat

    # Add totals to invoice
    invoice_lines.append("-" * 60)
    invoice_lines.append("Total (excl. VAT): Rs " + str(total_before_vat))
    invoice_lines.append("VAT (13%): Rs " + str(vat))
    invoice_lines.append("Grand Total: Rs " + str(grand_total))
    invoice_lines.append("=" * 60)

    return invoice_lines, grand_total

