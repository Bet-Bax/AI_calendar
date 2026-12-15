


from timetable import get_timetable_for_date
from timetable import print_timetable

from datetime import date, datetime

from auth import login, LoginError

def user_login():
  
    
    try:
        edupage = login()
        print("Successfully logged in!")
        return  True, edupage # Return True to indicate successful login
    except LoginError as error:    
        print(f"\nLogin failed: {error}")
        return False, None
    except KeyboardInterrupt:
        print("\nLogin cancelled.")
        raise SystemExit(0)
     # Continue with the rest of the application logic    


user_logged_in = user_login()

print("user_logged_in:", user_logged_in)  # Debugging statement to check the value of user_logged_in



def main(user_logged_in, edupage):


    if not user_logged_in or edupage is None:
        print("Not logged in. Exiting app.")
        return

    while user_logged_in:
        try:
            print("\n--- EduPage Menu ---")
            print("1. Today's timetable")
            print("2. Timetable for a specific date")
            print("3. Exit")
            choice = input("Choose an option (1-3): ").strip()

            if choice == "1":
                timetable = get_timetable_for_date(edupage, target_date=date.today())
                print_timetable(timetable)

            elif choice == "2":
                # Passing target_date=None asks the user to type a date
                timetable = get_timetable_for_date(edupage, target_date=None)
                print_timetable(timetable)

            elif choice == "3":
                print("Exiting app...")
                break  # Stops the while loop cleanly

            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

        except KeyboardInterrupt:
            print("\nApp interrupted. Exiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            


if __name__ == "__main__":
    user_logged_in, edupage = user_login()
    print("user_logged_in:", user_logged_in)
    main(user_logged_in, edupage)