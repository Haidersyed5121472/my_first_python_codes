# Practice Question #91
#
# Import the required libraries.
# Open the existing "shop_data.xlsx" workbook.
# Select the worksheet named "G_Products".
# Apply conditional formatting to cells B2:B10 using FormulaRule.
# Highlight cells with values between 300 and 700.
# Use a light blue fill color.
# Save the updated workbook.
# Print a success message.


from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import FormulaRule

wb = load_workbook("shop_data.xlsx") # Open the existing "shop_data.xlsx" workbook.
ws = wb["G_Products"] # Select the worksheet named "G_Products".

blue_fill = PatternFill(
    start_color="DDEBF7",
    end_color="DDEBF7",
    fill_type="solid"
) # Use a light blue fill color.

rule = FormulaRule(
    formula=["AND(B2>=300,B2<=700)"],
    fill=blue_fill
) # Highlight cells with values between 300 and 700.
ws.conditional_formatting.add("B2:B10", rule) # Apply conditional formatting to cells B2:B10 using FormulaRule.

wb.save("shop_data.xlsx") # Save the updated workbook.
print("Updated workbook saved successfully.") # Print a success message.



