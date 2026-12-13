from datetime import date 


from edupage_api import Edupage
from edupage_api.exceptions import BadCredentialsException, CaptchaException


subdomain = input("subdomain: ")
if subdomain is None:
    raise SystemExit("Subdomain is required.")
if subdomain.startswith("https://"):
    subdomain = subdomain.replace("https://", "")




username = input("username: ")
password = input("password: ")

if not username or not password or not subdomain:
    raise SystemExit("Username, password and subdomain are required.")




with Edupage() as edupage:
    try:
        seconf_factory = edupage.login("username", "password", "subdomain")

    except BadCredentialsException:
        raise SystemExit("Wrong username or password.")
    except CaptchaException:
        raise SystemExit("Captcha required. Please solve the captcha in your browser and try again.")

    if seconf_factory is not None:
        input("Confirm the login in the Edupage app, then press Enter to continue...")
        seconf_factory.finish_login()

    for grade in edupage.get_grades():
        print(f"{grade.subject_name}: {grade.grade_n}")

    
    timetable = edupage.get_my_timetable(date.today())
    if timetable is None:
        raise SystemExit("No timetable for today")


    for lesson in timetable:
        if lesson.subject is None:
          continue

    print(f"{lesson.start_time} - {lesson.end_time}: {lesson.subject.name} ({lesson.subject.teacher_name}) in room {lesson.room_name}")    