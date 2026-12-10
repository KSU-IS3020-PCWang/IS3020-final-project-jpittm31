# IS 3020 Final Project

## Student and Project Information

- Student name: Johnathon Pittman
- GitHub username: jpittm31
- Project title: ReFund
- Application purpose: ReFund is an expense and budget tracker designed to help users see 
what they really spend on small but frequent purchases on a month-over-month basis. It tracks
purchases such as food delivery, impulse shopping, subscriptions, and in-app purchases. In 
addition to being able to view these transactions, users are also able to apply savings made
by cutting back in these areas to a desire goal of their choice. This can include but is not 
limited to a self-care day, night out, or nice vacation. 

## How to Run the Application

ReFund requires Python Version 3.8 or newer to operate as intended and only uses modules that
come with Python.

To Open the Application in Pycharm:
1. Choose File > Open and select the project folder. 
2. From the Project panel, expand the Data folder and open ReFund_System.py. 
3. Click the Green Run button at the top of the screen to initiate the program. 
4. Inside the Run window at the bottom of the screen, enter a menu option numbered 1-9 and
press Enter.
5. Once finished, enter 0 on the main menu to save and exit the program.

Important:
Dates must be entered in the MM-DD-YYYY format.

## Major Features

The ReFund main menu offers a host of options for users to add, view, and compare their 
monthly expenses and savings goals. 
1. Add an expense - Allows users to record the date, amount, and category for an expense. 
There is even an optional Note section that allows users to be even more specific with what
the charge was for. This information is saved automatically after entering.
2. View expenses - Produces a numbered list of expenses entered by users. Users have the 
option to filter by a specific month or view all expenses ever entered.
3. See spending by category - This feature allows users to see a breakdown of their overall
spending for a desired month. The totals shown are filtered into their respective category
and then totaled at the bottom.
4. Compare two months - Shows the difference in spending per category between the current
and previous months. This aids users in tracking how they are progressing towards their goals.
5. Preview a cut-back - Allows users to view what they could be saving each month with a 
reduction in spending or "Cut-back". Users have the option to select from one of the pre-selected
Cut-back options (10,25 or 50%).
6. Set a ReFund goal - Allows users to set a target goal with a name and target amount.
7. Show goal progress - Provides a progress bar based on the total amount saved between two
months in relation to the ReFund goal set in Option 6.
8. Delete an expense - Users also have the ability to delete expenses for their lists. This
accounts for things such as refunds from vendors, canceled subscriptions, or a friend paying
their tab.
9. Monthly Summary - Shows a recap of the current month's spending broken down by category, a
comparison to the previous month's totals, and ReFund goal progress.
0. Save and quit - Saves all data entered one final time and then ends the program.

## Python Concepts Used

Explain how the application uses functions, collections, conditionals, loops, file persistence, and exception handling.

## Data Files

The two files necessary to run ReFund are created automatically in the folder that the
program runs from. Expenses.csv is used to store all expense data entered by users, each with
its own individual row. The headers used are the same that users will see when entering 
their expenses (date, amount, category, and note). Goal.csv stores the user's current ReFund
goal. Due to it only having one data row, entering a new goal will replace the existing one.
If no goal is set by the user, the file will only contain the header. 

## Testing Summary

All features of the application were tested to ensure proper functionality and ease of use.
Inputs were also given in invalid formats to test if the app would request the required inputs
as written or crash. Initial testing showed some script errors that did lead to the app crashing.
However, after some minor syntax  and calculation corrections provided by AI, the app performed as directed. 

## AI Use

The most significant AI-assisted improvements to ReFund came in the form of correcting
programming errors and improving calculation accuracy. This ultimately enhanced the overall
functionality and reliability of the application.
