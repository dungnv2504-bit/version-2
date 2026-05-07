def calculate(num1, add, num2):
    if add == "+" or add == "add":
        result = num1 + num2
    else:
        print("Invalid operator. Please enter '+' or 'add'.")
        result = "Invalid operator"
    return result

history = []
def save_history(num1, add, num2, result):
    with open("history.txt", "a") as f:
        f.write(f"{num1} {add} {num2} = {result}\n")        
        history.append(f"{num1} {add} {num2} = {result}")

def show_history():
    try:
        with open("history.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No history found.")

def clear_history():
    with open("history.txt", "w") as f:
        f.write("")

def main():
    while True:
        num1 = float(input("Enter the first number: "))
        add = input("To choose addition, enter '+': ")
        num2 = float(input("Enter the second number: "))
        result = calculate(num1, add, num2)
        print(f"The result is: {result}")
        save_history(num1, add, num2, result)
        while True:
            cont = input("Do you want to perform another calculation? (yes/no): ").lower()
            if cont == "yes":
                break
            elif cont == "no":
                print("Calculation history:")
                show_history() 
                command = input("Do you want to clear the history? (yes/no): ").lower()
                if command == "yes":
                    clear_history()
                    print("History cleared.")
                break
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
        if cont == "no":
            print("Exiting the calculator. Goodbye!") 
            break  
if __name__ == "__main__":    
    main()    


