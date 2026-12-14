from edupage_api import Edupage
from edupage_api.exceptions import BadCredentialsException, CaptchaException

from getpass import getpass

import keyring
import keyring.errors


SERVICE = "edupage"


class LoginError(Exception): 
    pass

def get_user_credentials():
    
    subdomain = input("Enter Edupage subdomain: ").strip()
    # Accept "myschool", "myschool.edupage.org" or "https://myschool.edupage.org/"
    # and reduce it to just "myschool" (the library builds https://{subdomain}.edupage.org itself).
    subdomain = subdomain.lower().removeprefix("https://").removeprefix("http://")
    subdomain = subdomain.split("/")[0].removesuffix(".edupage.org")

    username = input("Username: ").strip()

    if  not subdomain or not username:
        raise LoginError("subdomain and username are required.")
    
    if  not 3 <= len(subdomain) <= 50:
        raise LoginError("Subdomain must be between 3 and 50 characters long.")
    
    if  not 3 <= len(username) < 50:
        raise LoginError("Username must be between 3 and 50 characters long.")  
    
    password = keyring.get_password(SERVICE, username)
    
    if password is None:
        password = getpass("Password: ")
    
        if not password:
            raise LoginError("Password is required.")  
        
        if len(password) > 256:
            raise LoginError("Password is too long. max characters is 256.") 
        
        if len(password) <= 4:
            raise LoginError("Password is too short. min characters is 4.")
        
        keyring.set_password(SERVICE, username, password)      
    
    return username, password, subdomain




def  login():
    
    username, password, subdomain = get_user_credentials() 
    
    
    edupage = Edupage()
    

    try: 
        seconf_factory = edupage.login(username, password, subdomain)

        if seconf_factory is not None:
            print("Two-factor authentication is required. Please confirm the login in the Edupage app.")
            seconf_factory.finish()

        return edupage

    except BadCredentialsException:
        # Forget the saved password so the user is asked again next time.
        try:
            keyring.delete_password(SERVICE, username)
        except keyring.errors.PasswordDeleteError:
            pass
        raise LoginError("Invalid username, password or subdomain.")
    
    except CaptchaException:
        raise SystemExit("Captcha required. Please solve the captcha in your browser and try again.")