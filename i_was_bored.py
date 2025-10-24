"""Dont run this algorithm unless you have unlimited memory"""


def just_because():
    with open("why.py", "w", ) as file:
        file.write(f"number = int(input('whats the number'))\n")
        for i in range(1,1000000):
            if i % 2 == 0:   
                file.write(f"if number == {i}:\n\tprint('the number is even')\n")
            else:
                file.write(f"if number == {i}:\n\tprint('the number is odd')\n")
                

value = input("are you sure you want to continue to run the program")
if value == "y":        
    just_because()