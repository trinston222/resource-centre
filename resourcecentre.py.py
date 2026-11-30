def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count  = count + 1
        return count
    
def menu():
    x = -1 
    # valid choices are 0 to 4 (0 = quiz)
    while not 0 <= x <= 4:
        print("\n===============================")
        print("RESOURCE CENTRE SYSTEM.")
        print("1. Add item")
