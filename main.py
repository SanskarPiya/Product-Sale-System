#Importing required module for the program
from read import *
from operation import *
from write import *

def main_function():
    """
        Summary: Entry point for inventory management system handling product sales and restocking operations
        Parameters: None
        Returns: None

        This function serves as the:
            Core program loop for user interactions
            Coordinator between reading, processing, and writing modules
            Controller for both sales and restocking workflows
            Maintains system state including inventory and invoice numbering
    """
    product_list = read_products("product.txt")
    invoice_counter = 1
    
    while True:
        display_products(product_list)
        choice = get_valid_choice()

        ''' Exiting Logic of the program'''
        if choice == "3":
            print("Exiting...")
            break

        '''Selling logic of the program'''
        if choice == "1":
            customer_name = get_customer_name()
            cart = {}

            while True:
                itemid = input("\nEnter item ID (or 'done'): ")
                if itemid.lower() == "done":
                    print("Exiting Program...")
                    break

                product = None
                #Accessing items by checking it's ID
                for p in product_list:
                    if itemid == p["id"] :
                        product = p
                        break
                
                # Validate ID 
                if not product:
                    print("--Invalid ID--")
                    continue

                quantity = get_valid_quantity()

                #Checking if there is enought stock for given quantity items
                check1 = low_product_stock(product, quantity)
                if (check1):
                    print(check1)
                    continue

                if product["id"] in cart:
                    cart[product["id"]]["quantity"] += quantity
                else:
                    cart[product["id"]] = {
                        "quantity": quantity,
                        "product": product
                    }
                print("Item has been added to cart.")

            if cart: 
                #Validate and process cart
                is_valid, invoice_lines, total_amount, stock_backup = validate_process_cart(product_list, cart,customer_name)

                if is_valid:
                    #Generate invoice
                    filename = write_invoice(invoice_lines, customer_name, invoice_counter)
                    invoice_counter += 1
                    
                    update_product_file("product.txt",product_list)

                    print("\nInvoice generated:", filename)
                    print("Total Amount: Rs " + str(total_amount))
                    
                    show_terminal_bill(invoice_lines)    
                else:
                    # Restore stock from backup
                    restore_stock(product_list, stock_backup)
                    continue
        '''Restocking Logic of the program'''       
        if choice == "2":
            # Restock Products logic
            supplier_name = get_supplier_name()
            restock_cart = {}

            while True:

                itemid = input("\nEnter item ID (or 'done'): ")
                if itemid.lower() == "done":
                    print("Exiting Program...")
                    break

                product = None
                #Accessing items by checking it's ID
                for p in product_list:
                    if itemid == p["id"] :
                        product = p
                        break
                
                # Validate ID 
                if not product:
                    print("--Invalid ID--")
                    continue


                # Validate quantity
                qty = get_restock_quantity()

                #Handle cost price update 
                new_cost = get_new_cost(product)

                # Add to restock cart
                if product["id"] in restock_cart:
                    restock_cart[product["id"]]["quantity"] += qty
                else:
                    restock_cart[product["id"]] = {
                        "quantity": qty,
                        "new_cost": new_cost,
                        "product": product
                    }
                print("Item added to restock cart.")

            if restock_cart:
                invoice_lines, grand_total = process_restock(product_list, restock_cart, supplier_name)

                #Generating Invoice
                filename = write_restock_invoice(invoice_lines, supplier_name)
                update_product_file("product.txt", product_list)

                print("\nRestock invoice generated:", filename)
                print("Total Restock Cost (incl. VAT): Rs", grand_total)
                show_terminal_bill(invoice_lines)

main_function()