import sys
from exp_viewer import view_paymentmethod
from exp_viewer import view_least
from exp_viewer import view_most
from exp_viewer import view_date
from exp_viewer import view_type
from exp_viewer import view_option
from exp_insert import get_check
from exp_insert import data_insert


def main():
    try:
        print("1. ADD DATA   2. VIEW DATA ")
        option = int(input("ENTER OPTION:"))
        if option == 1:
            # if user gives option1 the data insert process starts
            data = get_check()
            data = data_insert(data)
        elif option == 2:
            print("1.TYPE    2.DATE   3.MOST EXPENSE   4.LEAST EXPENSE  5.METHOD")
            option_viewer = view_option()
            if option_viewer == 1:
                view_type()
            elif option_viewer == 2:
                view_date()
            elif option_viewer == 3:
                view_most()
            elif option_viewer == 4:
                view_least()
            elif option_viewer == 5:
                view_paymentmethod()
        else:
            print("Invalid option")

    except ValueError:
        print("INVALID")
        sys.exit()
    except FileNotFoundError:

        print("NO SUCH TYPE or FILE")
        sys.exit()


main()
