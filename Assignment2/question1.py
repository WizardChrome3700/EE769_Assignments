import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Get the current directory
current_directory = os.getcwd()

# Fixed filename with the exact name from 'ls' output
creditCardDirectory = os.path.join(current_directory, "default_of_credit_card_clients")
creditCardFile = os.path.join(creditCardDirectory, "default of credit card clients.xls")  # Fixing the filename

# Load the Excel file into a pandas DataFrame
dfCreditCards = pd.read_excel(creditCardFile)

# Drop the first two rows and reset the index
dfCreditCardsData = dfCreditCards.drop([0, 1]).reset_index(drop=True)

# Set the first row as the column names (fields)
dfCreditCardsFields = dfCreditCards.iloc[0]

# Assign the correct column names to the DataFrame
dfCreditCardsData.columns = dfCreditCardsFields

# Check unique values in each column
for column in dfCreditCardsData.columns:
    print(f"Unique values in column '{column}':")
    print(dfCreditCardsData[column].unique())  # Shows unique values for the column
    print(f"Number of unique values in column '{column}': {len(dfCreditCardsData[column].unique())}")
    print("=" * 40)
print()

# Check for missing values
missing_data = dfCreditCardsData.isnull().sum()
print(f"Missing values per column:\n{missing_data}")