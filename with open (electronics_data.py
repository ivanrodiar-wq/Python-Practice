
product_names = []
total_revenue = 0
total_units_sold = 0
with open ("/Users/ivanrodriguez/Desktop/Python Files/electronics_data.csv", "r") as file:

    next(file)
    next(file)
    next(file)



    for line in file:

        cleaned_line = line.strip().split(",")
        product_names.append(cleaned_line[2])
        price = float(cleaned_line[4])
        quantity = int(cleaned_line[5])
        discount = float(cleaned_line[6])
        revenue = price * quantity 
        discount_amount = revenue * discount
        final_revenue = revenue - discount_amount 
        total_revenue += final_revenue  
        total_units_sold += quantity
        print (f"Product Name: {cleaned_line[2]}, Final Revenue: ${final_revenue:.2f}")
        print (max(price))

print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Total units sold: {total_units_sold}")