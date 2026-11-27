Pharmacy Inventory System
A lightweight, command-line interface (CLI) application written in Python for managing pharmacy stock. It allows users to add, view, sell, and delete medicines, monitor low-stock items, and calculate total inventory value—all persisted automatically to a local CSV file (medicines.csv).

Features
Add Medicine: Automatically generates unique sequential IDs (M1, M2, M3, ...) and validates input for names, quantities, and prices.
View Stock: Displays all available medicines in a clean, formatted table.
Sell Medicine: Processes sales by ID (case-insensitive), validates stock availability, deducts sold quantities, calculates the total bill, and alerts when an item hits zero stock.
Delete Medicine: Removes discontinued or unwanted medicines from the inventory by ID.
Low-Stock Report: Lists all medicines with a quantity strictly below 10 so you know when to reorder.
Inventory Value: Calculates the total monetary value of all stock currently on hand.
Automatic CSV Persistence: Automatically creates medicines.csv on first run and saves every change immediately.
Prerequisites
Python 3.6+
No third-party packages are required—this project uses only Python's built-in csv and os modules.
Project Structure
pharmacy-inventory/
├── pharmacy.py       # Main Python application script
├── medicines.csv     # Auto-generated CSV database file
└── README.md         # Project documentation
Getting Started
Save the script as pharmacy.py (or clone your project repository).
Open a terminal in the project directory.
Run the application:
python pharmacy.py
(On macOS/Linux, you may need to use python3 pharmacy.py.)
Usage
Once started, select an option from the main menu by entering a number from 1 to 7:

=== Pharmacy Inventory System ===
1. Add Medicine
2. View Stock
3. Sell Medicine
4. Delete Medicine
5. Low-Stock Report
6. Inventory Value
7. Exit
Enter choice:
Example Workflow
Adding a Medicine (1):

Name: Paracetamol 500mg
Quantity: 50
Price: 2.50
Medicine added. ID: M1 | Paracetamol 500mg | Qty: 50 | Price: 2.50
Viewing Stock (2):

--- Current Stock ---
ID       Name                 Quantity   Price     
----------------------------------------------------
M1       Paracetamol 500mg    50         2.50      
Selling a Medicine (3):

ID: m1
Quantity: 4
Sold 4 units. Bill: 10.00
Stock left: 46
CSV Data Format
Data is stored in medicines.csv with the following schema:

Column	Type	Description
ID	String	Auto-generated unique identifier (e.g., M1)
Name	String	Name of the medicine
Quantity	Integer	Current units in stock
Price	Float	Unit price formatted to two decimal places
Sample medicines.csv:

ID,Name,Quantity,Price
M1,Paracetamol 500mg,46,2.50
M2,Amoxicillin 250mg,8,5.

Entry validation accepts common Indian registration formats.

Project Mentor
Mentored by: Mr. Satyaprakash Sethy
GitHub: @SATYAPRAKASHSETHY
*Role:* Python Mentor / Technical Guide
