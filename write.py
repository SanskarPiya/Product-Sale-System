#Importing required module for the program
import datetime

def write_invoice(invoice_lines, customer_name, invoice_counter):
    """
        Summary: Creates sales invoice file with timestamped filename and writes invoice content
        Parameters:
            invoice_lines (list): List of strings representing invoice content
            customer_name (str): Sanitized customer name for filename
            invoice_counter (int): Sequential invoice number counter
        Returns:
            str: Generated invoice filename
    """
    date = str(datetime.datetime.now())
    date2 = date.replace(" ","_")
    detailed_date = date2.replace(":","_")
    '''
        Generating a unique filname for each customer
    '''
    filename = "invoice_" + customer_name + "_" + detailed_date + str(invoice_counter) + ".txt"

    # Write invoice_lines to file
    f = open(filename, "w")
    for line in invoice_lines:
        f.write(line + "\n")
    f.close()

    return filename

def update_product_file(filename, product_list):
    """
        Summary: Updates product inventory file with current stock levels and product details
        Parameters:
            filename (str): Path to product database file
            product_list (list): Modified list of product dictionaries
        Returns:
            None: Directly writes to file system
    """
    '''
        Updating Product.txt
    '''
    f = open(filename, "w")
    for p in product_list:
        f.write(",".join([
            p["id"], p["name"], p["brand"], str(p["stock"]),
            str(p["cost_price"]), p["country"]
            ]) + "\n")
    f.close()

def write_restock_invoice(invoice_lines, supplier_name):
    """
        Summary: Creates restock invoice file with timestamped filename and writes supplier transaction details
        Parameters:
            invoice_lines (list): List of strings representing restock invoice content
            supplier_name (str): Sanitized supplier name for filename
        Returns:
            str: Generated restock invoice filename      
    """
    #Generate restock invoice filename and write to file
    current_time = datetime.datetime.now()
    timestamp = ( str(current_time.year) + str(current_time.month) + str(current_time.day) + "_" + str(current_time.hour) + str(current_time.minute) + str(current_time.second))
    filename = "restock_" + supplier_name + "_" + timestamp + ".txt"

    # Write invoice to file
    f = open(filename, "w")
    for line in invoice_lines:
        f.write(line + "\n")
    f.close()

    return filename