''' for simplycity i had kept the question but the real questions
    are stored in database , 
    this whole process is held on web  
'''

def qust():
    selected_options = [] 
    print("first question based on creere guidlines")
    print("option 1")
    print("option 2")
    print("option 3")
    print("option 4")
    option_1 = int(input("enter the option  - > "))
    print()
    selected_options.append(option_1)

    print("second question based on creere guidlines")
    print("option 1")
    print("option 2")
    print("option 3")
    print("option 4")
    option_1 = int(input("enter the option - > "))
    print()
    selected_options.append(option_1)

    print("third question based on creere guidlines")
    print("option 1")
    print("option 2")
    print("option 3")
    print("option 4")
    option_1 = int(input("enter the option - > "))
    print()
    selected_options.append(option_1)

    print("forth question based on creere guidlines")
    print("option 1")
    print("option 2")
    print("option 3")
    print("option 4")
    option_1 = int(input("enter the option - > "))
    print()
    print(" ---------------- next set of questions ---------------")
    print()
    selected_options.append(option_1)
    return selected_options

if __name__ == "__main__":
    print()
    sel_o = qust()
    print(sel_o)


