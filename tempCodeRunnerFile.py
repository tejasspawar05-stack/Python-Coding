# Bill Splitter Program
# Practical Program for Computer Programming

def validate_input(value, prompt):
    """Validate and get positive float input"""
    while True:
        try:
            num = float(input(prompt))
            if num <= 0:
                print("❌ Error: Enter a positive number!")
                continue
            return num
        except ValueError:
            print("❌ Error: Enter a valid number!")

def calculate_split(total_bill, num_friends):
    """Calculate split amount per person"""
    return total_bill / num_friends

def display_results(total_bill, num_friends, per_person):
    """Display formatted results"""
    print("\n" + "="*50)
    print("🏪 BILL SPLITTER RESULTS")
    print("="*50)
    print(f"💰 Total Bill Amount: ₹{total_bill:.2f}")
    print(f"👥 Number of Friends: {int(num_friends)}")
    print(f"💵 Amount Per Person: ₹{per_person:.2f}")
    print("="*50)
    print("✅ Everyone pays the same amount!")

def main():
    """Main function"""
    print("🎉 Welcome to Bill Splitter Program!")
    print("Split your restaurant/cafe bill equally among friends\n")
    
    # Get validated inputs
    total_bill = validate_input("Enter Total Bill Amount (₹): ", "")
    num_friends = validate_input("Enter Number of Friends: ", "")
    
    # Calculate split
    per_person_share = calculate_split(total_bill, num_friends)
    
    # Display results
    display_results(total_bill, num_friends, per_person_share)
    
    # Ask for another calculation
    again = input("\n🔄 Split another bill? (y/n): ").lower()
    if again == 'y':
        print("\n" + "-"*50 + "\n")
        main()

# Program entry point
if __name__ == "__main__":
    main()