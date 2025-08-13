
def read_products(filename):
    """
        Summary: Reads product data from file and converts it into structured format
        Parameters:
            filename (str): Path to file containing product data
        Returns:
            list: List of dictionaries representing products with keys: 
                id (str)
                name (str)
                brand (str)
                stock (int)
                cost_price (int)
                country (str)
    """
    f = open(filename,"r")
    lines = f.readlines()
    f.close()

    #Storing data in list in the form of dictionary
    product_list = []
    for line in lines:
        eachData = line.split(",")
        product = {
            "id" : eachData[0],
            "name" : eachData[1],
            "brand" : eachData[2],
            "stock" : int(eachData[3]),
            "cost_price" : int(eachData[4]),
            "country" : eachData[5].replace('\n','')
            }
        product_list.append(product)
    return product_list

def display_products(product_list):
    """
        Summary: Displays product inventory in formatted table with menu options
        Parameters:
            product_list (list): List of product dictionaries to display
        Returns:
            None: Outputs directly to console with print statements
    """
    print("\n\n\nId    Name                Brand         Stock   Price   Country")
    print("-------------------------------------------------------------------------")
    for each in product_list:
        line = each["id"]
        line += " " * (6 - len(each["id"]))
        line += each["name"]
        line += " " * (20 - len(each["name"]))
        line += each["brand"] + " " * (14 - len(each["brand"]))
        line += str(each["stock"]) + " " * (8 - len(str(each["stock"])))
        sell_price = each["cost_price"] * 2
        line += str(sell_price) + " " * (8 - len(str(sell_price)))
        line += each["country"]
        print(line)
    
    '''
        Displaying Options for the administrator
    '''
    print("\nOptions:")
    print("1. Sell Products")
    print("2. Restock Products")
    print("3. Exit")
