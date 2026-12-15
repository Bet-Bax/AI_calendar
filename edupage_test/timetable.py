
from datetime import date, datetime

from edupage_api import Edupage 

from edupage_api.exceptions import BadCredentialsException, CaptchaException

edupage = Edupage()


    
def get_timetable_for_date(edupage, target_date = None, timetable_func = None, ):
          
    
    if isinstance(target_date, date):
      
      chosen_date = target_date
    
    elif isinstance(target_date, str):
      
      try:
          chosen_date = datetime.strptime(target_date.strip(), "%y -%m-%d").date()  
      except ValueError:
        print("Invalid date format. please use YYYY-MM-DD.")
        return None
    else:
        input_date = input("Enter a date (YYYY-MM-DD) or leave blank for today: ").strip()
        if input_date:
            try:
                chosen_date = date.fromisoformat(input_date)  # Automatically parses "2026-12-17"
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
                return None
        else:
            chosen_date = date.today()
            
            
            
    if timetable_func is None:
        timetable_func = edupage.get_my_timetable
        
    print(f"Fetching timetable off {chosen_date}...")
    
    try:
        return timetable_func(chosen_date)
    except Exception as e: 
        print(f"An error occurred while fetching the timetable: {e}") 
            
            
def print_timetable(timetable):
    if timetable is None:
        print("No lessons found for this date.")
        return

    for lesson in timetable:
        if lesson.subject is not None:
            print(f"{lesson.period}. {lesson.subject.name}")
        else:
            print(f"{lesson.period}. Free / No subject")