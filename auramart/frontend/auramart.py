from tkinter import *  # Importing tkinter library

from tkinter import ttk  # Importing Tree View structure

import mysql.connector  # importing mysql connector library

from tkinter import messagebox  # Import message box

# Connecting to MySql Database
try:
    mydb = mysql.connector.connect(
        # Localhost  127.0.0.1 (my local host addres is this)
        host="127.0.0.1",
        port="3308",             # port of mine (3308)
        user="root",
        password="root",  # MyNewSQL password
        database="auramart"
    )
    mycursor = mydb.cursor()
    # Checking the database connection
    print("Connected to Database Sucessfully")
except mysql.connector.Error as err:
    print(f"Database Connection was Unsucessful: {err}")


# Creating function to the submit button

def add_product():
    # 1. Getting data from entry boxes
    productname = productNameEntry.get()
    productprice = productEntryPrice.get()
    productquantity = productEntryQuantity.get()

    # 2. SQL Query to insert data in string form. %s use to keep empty spaces
    sql = "INSERT INTO product (product_name, product_price, quantity) VALUES (%s, %s, %s)"

    # 3. Assigning Variables to values
    val = (productname, productprice, productquantity)

    # 4. Query  Execution
    mycursor.execute(sql, val)

    # 5. Save data to Database
    mydb.commit()

    print("Product Enterd Sucessfully!!!")

    display_products()  # Function to dispaly data in the table

    # Clear the enterd data

    productNameEntry.delete(0, END)

    productEntryPrice.delete(0, END)

    productEntryQuantity.delete(0, END)


# A function to display data

def display_products():
    # To delete perevous data
    for row in table.get_children():
        table.delete(row)

     # Display data

    mycursor.execute("SELECT * FROM product")
    rows = mycursor.fetchall()  # taking all data to varible rows

    # Inserting data to the displaying table
    for row in rows:
        table.insert('', END, values=row)


def search_product():
    searchWord = SearchEntryBox.get()  # Taking search word

    for row in table.get_children():  # Clear data of the table to show seach data
        table.delete(row)

    sql = "SELECT * FROM product WHERE product_name LIKE %s"
    val = ("%" + searchWord + "%",)  # Searching
    mycursor.execute(sql, val)
    rows = mycursor.fetchall()

    for row in rows:  # Inseart seached data into the table to display
        table.insert('', END, values=row)


def delete_product():
    selected_item = table.selection()
    # Delete product if an item selected
    if not selected_item:
        messagebox.showwarning(
            "Warning", "Please select a product from the table to delete!")
        return

    # Asking to delete
    confirm = messagebox.askyesno(
        "Confirm Delete", "Are you sure you want to delete this product?")

    if confirm:  # User "Yes"
        product_details = table.item(selected_item)['values']
        product_id = product_details[0]

        sql = "DELETE FROM product WHERE product_id = %s"
        val = (product_id,)
        mycursor.execute(sql, val)
        mydb.commit()

        display_products()  # Display data after delete
        messagebox.showinfo("Success", "Product deleted successfully!")


def select_product(event):

    # Clear data if exixt
    productNameEntry.delete(0, END)
    productEntryPrice.delete(0, END)
    productEntryQuantity.delete(0, END)

    # Retrive selected data

    selected_item = table.selection()
    if selected_item:
        product_details = table.item(selected_item)['values']

    # Inserting data

        productNameEntry.insert(0, product_details[1])
        productEntryPrice.insert(0, product_details[2])
        productEntryQuantity.insert(0, product_details[3])


def update_product():
    selected_item = table.selection()

    # Waring if not selected a record
    if not selected_item:
        messagebox.showwarning(
            "Warning", "Please select a product from the table to update!")
        return

    # Taking new values
    product_id = table.item(selected_item)['values'][0]
    new_name = productNameEntry.get()
    new_price = productEntryPrice.get()
    new_quantity = productEntryQuantity.get()

    # 3. SQL UPDATE Query
    sql = "UPDATE product SET product_name = %s, product_price = %s, quantity = %s WHERE product_id = %s"
    val = (new_name, new_price, new_quantity, product_id)

    mycursor.execute(sql, val)
    mydb.commit()

    # 4. Display new records
    display_products()
    productNameEntry.delete(0, END)
    productEntryPrice.delete(0, END)
    productEntryQuantity.delete(0, END)

    messagebox.showinfo("Success", "Product updated successfully!")


window = Tk()

window.title("Aura Mart - Inventory Management System")  # Setting title

window.geometry("850x500")  # setting the size of the window

# Adding lable displaying the title of the program

titlelabel = Label(window,
                   text="Aura Mart Inventory System",
                   font=('Arial', 30, 'bold')
                   )

titlelabel.grid(row=0, column=0, columnspan=5, pady=10)


# Creating a grid to take user inputs product name

productName = Label(window, text="Enter Product Name :",
                    font=('Arial', 10,))
productName.grid(row=1, column=0)

productNameEntry = Entry(window)
productNameEntry.grid(row=1, column=1)


# Creating a grid to take produt price

productPrice = Label(window, text="Enter Product Price :",
                     font=('Arial', 10,))
productPrice.grid(row=2, column=0)

productEntryPrice = Entry(window)
productEntryPrice.grid(row=2, column=1)


# Creating a grid to take product quantity

productQuantity = Label(window, text="Enter Product Quantity :",
                        font=('Arial', 10,))
productQuantity.grid(row=3, column=0)

productEntryQuantity = Entry(window)
productEntryQuantity.grid(row=3, column=1)

# Adding a button to enter data

submitButton = Button(window,
                      text="Submit",
                      command=add_product)
submitButton.grid(row=4, column=0, columnspan=2, pady=10)


# Creating search bar

Searchlabel = Label(window,
                    text="Search by Name")
Searchlabel.grid(row=5, column=0)

SearchEntryBox = Entry(window)
SearchEntryBox.grid(row=5, column=1)

SearchButton = Button(window, text="Search", command=search_product)
SearchButton.grid(row=5, column=2, padx=5)

# Create delete buton

DeleteButton = Button(window, text="Delete Selected", command=delete_product)
DeleteButton.grid(row=5, column=3, padx=5)

# Create update button
UpdateButton = Button(window, text="Update", command=update_product)
UpdateButton.grid(row=5, column=4, padx=5)

# Creating a table to display the data

columns = ('id', 'name', 'price', 'quantity')
table = ttk.Treeview(window, columns=columns, show='headings')

# Applying headings to the colums of the table

table.heading('id', text='Product ID')
table.heading('name', text='Product Name')
table.heading('price', text='Price (Rs.)')
table.heading('quantity', text='Quantity')

table.grid(row=6, column=0, columnspan=5, padx=10, pady=10)

table.bind("<<TreeviewSelect>>", select_product)


display_products()  # Function to dispaly data in the table


window.mainloop()
