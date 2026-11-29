# Practice Question #86

# Import the required libraries.
# Open the existing "shop_data.xlsx" workbook.
# Select the worksheet named "G_Products".
# Apply a three-color scale conditional formatting to cells B2:B10.
# Set the minimum value color to light red.
# Set the midpoint value color to light yellow.
# Set the maximum value color to light green.
# Save the updated workbook.
# Print a success message.

from openpyxl import load_workbook
from openpyxl.formatting.rule import ColorScaleRule

wb = load_workbook("shop_data.xlsx") # Open the existing "shop_data.xlsx" workbook.
ws = wb["G_Products"] # Select the worksheet named "G_Products".

rule = ColorScaleRule(
    start_type="min",
    start_color="FFC7CE",
    mid_type="percentile",
    mid_value=50,
    mid_color="FFEB9C",
    end_type="max",
    end_color="C6EFCE"
) # Set the minimum value color to light red, midpoint color to light yellow, and maximum value color to light green.
ws.conditional_formatting.add("B2:B10", rule) # Apply a three-color scale conditional formatting to cells B2:B10.

wb.save("shop_data.xlsx") # Save the updated workbook.
print("Updated workbook saved successfully.") # Print a success message.


