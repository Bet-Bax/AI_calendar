

from datetime import date, datetime

from auth import login, LoginError




def main():

    while True:
        try:
            edupage = login()
            print("Successfully logged in!")
            break

        except LoginError as error:
            print(f"\nLogin failed: {error}")
            print("Please try again.\n")

        except KeyboardInterrupt:
            print("\nLogin cancelled.")
            raise SystemExit(0)

    # Your application starts here

    print("Application started!")


if __name__ == "__main__":
    main()