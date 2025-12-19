##the function defining leap year below is from programiz.com, I have modified it into a function so I can call it anytime I want during the program, and instead of print a message like in the website, I return a variable for February: https://www.programiz.com/python-programming/examples/leap-year ## 
#Python program to check if year is a leap year or not
#git init
def leap_year(year):
    return((year % 400 == 0) and (year % 100 == 0)) or ((year % 4 == 0) and (year % 100 !=0))
## end copying

def days_in_month(month, year):
    if month in [4, 6, 9, 11]:
        return 30
    elif month in [2]:
        if leap_year(year):
            return 29
        else:
            return 28
    elif month in [1,3,5,7,8,10,12]:
        return 31
def calculate_date(input_day, input_month, input_year, day_offset):
    #day_offset could be anything that we are looking for to calculate, if the average cycle length is 28 then day_offset = 28. day_offset can also be used to calculate the starting and ending fertile window date.
    while day_offset > 0:
        #we need a variable for month and year and get the days in the input month, year
        days_this_month = days_in_month(input_month, input_year)
        #we want to know if the day we are looking for is in the same month as the user's input or not
        if input_day + day_offset <= days_this_month:
            #now the next period (or fertile window) is happening within the same month
            input_day += day_offset
            #reset day_offset 
            day_offset = 0
        #if the day_offset is too large to fit within the remaining days of the current month, then we need to keep counting in the next month.
        else:
            day_offset = day_offset - (days_this_month - input_day)
            input_day = 1
            #since we reset day of the next month to be 1, we have already counted to first day so we need to subtract 1 in order to get correct date
            day_offset -=1
            if input_month == 12:
                input_month = 1
                input_year += 1
            else:
                input_month += 1
    return input_day, input_month, input_year
file_name = "period_data.txt"
def save_user_data(name, data):
    file = open(file_name, "a")
    file.write("name:" + name +"\n")                                            
    ##ChatGPT suggested these two following lines
    for key,value in data.items():
        file.write(key + ":" + str(value) + "\n")
    ## End of ChatGPT's
    file.close()
def analyze_data(name):
    file = open(file_name, 'r')
    lines = file.readlines() #this makes lines into a list
    index = 0
    data = {}
    user_found = False
    #Find the position of the latest name
    for i in range(len(lines)-1, -1, -1):
        if lines[i].startswith('name:') and lines[i].strip().split(":")[1].lower() == name.lower():
            user_found = True
            index = i #save the position of the wanted, latest name
            break
    #save data from the position of the name
    if user_found is True:
        for i in range(index, index + 5, 1): #since there are always 6 lines got input by the user: name-day-month-year-duration-cycle length
            key, value = lines[i].strip().split(':') ##Reuse the knowledge from ChatGPT
            if value.isdigit():
                data[key] = int(value)
            else:
                data[key] = value
        file.close()
        return data
    else:
        return None
#Menu
menu_option = 'X'
while menu_option != '0':
    menu_string = """ 
 1. Enter your data
 2. Get your expected next period time
 3. Get your expected fertility window
 0. Exit
 Type a number:
 """
    menu_option = input(menu_string)
    if menu_option == '1':
        name = input("Enter your name: ")
        last_period_day = int(input("When was your last period start day?(type a number. Ex: 15) "))
        last_period_month =  int(input("When was your last period start month?(type a number. Ex: if it's in January, type 1) "))
        last_period_year = int(input("What year was it?(type a number. Ex: 2024) "))
        average_num_of_day = int(input("What is the average number of days between your periods? (e.g. 28) "))
        #Append new data
        user_data = {"last_period_day":last_period_day, "last_period_month":last_period_month, "last_period_year":last_period_year, "average_num_of_day":average_num_of_day}
        save_user_data(name, user_data)
        print("Your data has been saved!")            
    elif menu_option == '2':
        ##### Next period start date =  last period start date + average cycle length (Chat GPT)##
        #in case there are more than one people using the program, 
        #we need to ask for their name and calculate using their specified data
        name = input("Enter your name: ")
        print("Looking for your most recent data...")
        data = analyze_data(name)
        if data is None:
            print("No data found for " + name + ". Please choose 1 to enter your data first.")
        else:
            #start calculating the next period date
            next_period_date = calculate_date(data["last_period_day"], data["last_period_month"], data["last_period_year"], data["average_num_of_day"])
            print("Your next period date is expected to start on " + str(next_period_date[0]) + "/" + str(next_period_date[1]) + "/" + str(next_period_date[2])) ##ChatGPT suggested this convention for better and more concise printing output.
    elif menu_option == '3':
        ### Ovulation Day = Cycle Length - 14 (ChatGPT)
        ### Fertile window = Ovulation +- 5 days(ChatGPT)
        name = input("Enter your name: ")
        print("Looking for your most recent data...")
        data = analyze_data(name)
        if data is None:
            print("No data found for " + name + ". Please choose 1 to enter your data first.") 
        else:
            #start calculating the fertile window
            ovulation_offset = data["average_num_of_day"] - 14
            fertility_start_offset = ovulation_offset - 5 
            fertility_end_offset = ovulation_offset + 5
            fertility_start_date = calculate_date(data["last_period_day"], data["last_period_month"], data["last_period_year"], fertility_start_offset)
            fertility_end_date = calculate_date(data["last_period_day"], data["last_period_month"], data["last_period_year"], fertility_end_offset)
            print("Your expected fertile window is from " + str(fertility_start_date[0]) + "/" + str(fertility_start_date[1]) + "/" + str(fertility_start_date[2]) + " to " + str(fertility_end_date[0]) + "/" + str(fertility_end_date[1]) + "/" + str(fertility_end_date[2])) ##Reusing ChatGPT's knowledge
    elif menu_option == '0':
        print("Goodbye!")
    else: 
        print("Invalid option. Please enter your choice again.")
