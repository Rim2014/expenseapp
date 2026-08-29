import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime

# Define the file name for storing expenses
FILE_NAME = "expenses.csv"

# Check if the file exists, and if not, create it with a header row
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])
    def add_expense():
        # Get user input for expense details
        category = input("Enter category (e.g., Food, Transport, Utilities): ").capitalize()
        