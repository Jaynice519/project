# Personal Expense Tracker

#### Video Demo: <https://youtu.be/pxA6BhQi0SM>

#### Description:

This project is called Personal Expense Tracker. It is a Python program that allows the user to record and manage expenses in a simple way. The purpose of the project is to help users keep track of spending by entering expense categories and amounts, viewing all saved expenses, calculating total spending, and finding the largest expense entered.

The program is written in Python and runs in the console. When the program starts, it displays a menu with options for the user. The user can choose to add a new expense, view all expenses, calculate the total amount spent, find the largest expense, or save and exit the program. This makes the project interactive and easy to use.

The main file in this project is TermProject.py. This file contains the main function and several additional functions. The load_expenses function reads saved expense data from a text file. The save_expenses function writes the expense data to a file so that it can be used again later. The add_expense function asks the user for an expense category and amount. The view_expenses function shows all recorded expenses in a numbered list. The calculate_total function adds all expense amounts together and displays the total. The find_largest_expense function finds the expense with the highest amount.

One important design decision was using separate functions for each task. I chose this because it keeps the program organized and easier to understand. It also makes the code easier to update in the future. Another design decision was saving the data to a text file instead of only keeping it in memory. I wanted the data to still be available after the program closes, which makes the project more useful and more advanced than a very basic program.

The program stores expense information as a list of lists. Each expense contains a category and an amount. I chose this structure because it is simple and effective for a beginner Python project. I also included basic error handling for invalid numeric input, which helps prevent the program from crashing if the user enters incorrect data.

This project demonstrates several Python concepts including functions, loops, conditionals, lists, file reading, file writing, exception handling, and user input. I chose this project because it is practical, realistic, and simple enough to complete while still meeting the project requirements.

Files included in this project:
- TermProject.py: main Python program
- README.md: project documentation
- requirements.txt: required libraries
- expenses.txt: data file created by the program when it runs

If I improve this project in the future, I could add expense categories by month, allow editing or deleting expenses, create spending summaries, or show charts. Overall, this project is a useful Python application that demonstrates problem-solving and program organization.
