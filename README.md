# Basic Expense Logger

## Video Demo: [Youtube Link](https://youtu.be/wTFgW1zuzKQ)

## Description

The name of my program is 'Basic Expense Logger'. Simple way to list you expenses.

### **Overview**

The Basic Expense Logger is a command line software i created for my final project of CS50P. This software provides a smple way to log personal expenses. User can log their expenses and also view them letter later as formated table so they can easily find what they are looking for. They can also view the total spendings. This is created based of python and also uses [**`CSV Library`**](https://docs.python.org/3/library/csv.html) for storing user input and reading from a CSV file and output it useing also uses [**`Rich Library`**](https://rich.readthedocs.io/en/stable/introduction.html) to format the output, make it look clean. The Information is saved like this ***`Date, Amount, Description`*** the is colected from [**`Datetime Library`**](https://docs.python.org/3/library/datetime.html) in this there is a Class called [**`Date`**](https://docs.python.org/3/library/datetime.html#datetime.date) witch also has a function ***`today()`*** witch give me the date of the day the expenxe was being logged.

In this Project i have demonstrate proficiency in Python programming, particularly in handling file I/O operations, user input, and the use of external libraries for enhancing user experience. This program is made to be user-friendly witch makes it easy to use and user can manage there expenses form the command-line.

### **Project Files**

#### `project.py`

This is the primary file of the project, containing the main logic of the expense logger application. this contains 3 function for logging new expenses, viewing all past expenses, and calculating the total amount spent. The main components of this file are:

1. ***`main():`*** The entry point of the application, presenting the user with a menu to select different operations.
2. ***`log_new_expn():`***  A function to log a new expense. It prompts the user for an `'amount and description`', and then saves the data to a CSV file. but if user dosn't input a int at `'amount'` it will repompt. After inputing both `'amount and description'` the program will reprompt but if you type `'done'` in the `'amount'` the part of the progeram will end and you will go bake to ***`main()`***
3. ***`view_expenses():`*** Displays all logged expenses in a table format using the [**`Rich Librarys`**](https://rich.readthedocs.io/en/stable/introduction.html) [***`Table Class`***](https://rich.readthedocs.io/en/stable/tables.html), allowing users to review their past expenses easily.
4. ***`view_total_spent():`*** Calculates and displays the total amount spent by summing up all logged expenses in the CSV file and displays the output using [**`Rich Librarys`**](https://rich.readthedocs.io/en/stable/introduction.html) [***`Console.print`***](https://rich.readthedocs.io/en/stable/console.html#printing)
function.

#### `expense.csv`

This acts as the database for user input. Logging new expense, it will be saved in this file. Each enty in this is consist of a *date, amount, description* of expense. The [**`CSV`**](https://docs.python.org/3/library/csv.html) module is used to handle the writng and reading on this file.

#### `test_project.py`

With file we test our code so that it works properly. This file contains unite tests for the project, ensuring that the core functionality of the application works as expected. The file has been written useing the [***`Pytest`***](https://pypi.org/project/pytest/) framework and focus on validating the correctness of functions like `log_new_expn()`, `view_expenses()`, and `view_total_spent()`. The test file is designed to be simple and only relies on pytest's basic features, such as `assert` and `raises`.

### **Design Choices**

#### `Choice of CSV for Data Storage`

I have chosen ***CSV*** file format and [**`CSV Module`**](https://docs.python.org/3/library/csv.html) because of its simplicity and ease of use. ***CSV*** file can be read by human and don't require complex setup or dependencies. Witch makes it ideal for small project like this one. The decision to use CSV also aligns with the project's goal of maintaining simplicity and accessibility for users with basic command-line knowledge.

#### `Use of the ``rich`` Library`

The use of [**`Rich Library`**](https://rich.readthedocs.io/en/stable/introduction.html) was to enhance the user experience by providing visually appealing output in the terminal. The tbale formating with [***`Table`***](https://rich.readthedocs.io/en/stable/tables.html) from `Rich` cleans the output so that the user can easily navigate through. I also chose to use [***`Console.print`***](https://rich.readthedocs.io/en/stable/console.html#printing) to add color to the text output so it's easier to view and it also enhances the view. This choice reflects a balance between functionality and user experience, ensuring that the application is not only practical but also enjoyable to use.

#### `Testing Approach`

For testing, I used the [***`Pytest`***](https://pypi.org/project/pytest/) framework because of its simplicity and powerful features. The tests focus on ensuring that the main functionalities work correctly, particularly in handling user inputs and file operations. The choice to use basic pytest features, such as `assert` and `rasies` statements, keeps the test suite straightforward and easy to maintain.

### ***Conclusion***

The Basic Expense Logger is a simple command-line program designed for managing personal expenses. It showcases fundamental programming skills in Python, including handling file I/O, user interaction, and utilizing external libraries to enhance functionality. This project also highlights the importance of writing clean, maintainable code and comprehensive tests to ensure software reliability.
