def calculate_tax(status, income):
    # Tax brackets for 2009 (upper bounds in dollars)
    brackets = [
        [8350, 33950, 82250, 171550, 372950],  # Single
        [16700, 67900, 137050, 208850, 372950], # Married Jointly
        [8350, 33950, 68525, 104425, 186475],  # Married Separately
        [11950, 45500, 117450, 190200, 372950] # Head of Household
    ]
    
    # Tax rates
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]
    
    tax = 0.0
    prev_bracket = 0
    
    # Get the bracket for the given status
    bracket = brackets[status]
    
    # Calculate tax for each bracket up to the income
    for i in range(len(bracket) + 1):
        if income <= prev_bracket:
            break
            
        if i == len(bracket):  # Last bracket (35%)
            taxable = income - prev_bracket
            tax += taxable * rates[i]
        else:
            if income > bracket[i]:
                taxable = bracket[i] - prev_bracket 
                tax += taxable * rates[i]
                prev_bracket = bracket[i]
            else:
                taxable = income - prev_bracket
                tax += taxable * rates[i]
                break
    
    return tax

def main():
    # Prompt user for filing status
    print("Enter filing status:")
    print("0 - Single filers")
    print("1 - Married filing jointly or qualified widow(er)")
    print("2 - Married filing separately")
    print("3 - Head of household")
    
    status = int(input("Enter status (0-3): "))
    
    # Validate status
    if status < 0 or status > 3:
        print("Invalid status. Please enter 0, 1, 2, or 3.")
        return
    
    # Prompt user for taxable income
    income = float(input("Enter taxable income: "))
    
    if income < 0:
        print("Income cannot be negative.")
        return
    
    # Calculate tax
    tax = calculate_tax(status, income)
    
    # Display result
    print(f"Your 2009 federal income tax is: ${tax:.2f}")

if __name__ == "__main__":
    main()