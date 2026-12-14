from edupage_api import Edupage
from edupage_api.exceptions import BadCredentialsException, CaptchaException

from getpass import getpass

import keyring

from edupage_restor.auth import Logginerror

SERVICE = "edupage"


class LoginError(Exception): 
    pass

def get_user_credentials():
    
    subdomain = input("Enter Edupage subdomain: ").strip()
    subdomain = subdomain.removeprefix("https://").rstrip("/")

    username = input("Username: ").strip()

    if  not subdomain or not username:
        raise LoginError("subdomain and username are required.")
    
    if  not subdomain.isalnum() or not len(subdomain) < 3:
        raise LoginError("Subdomain cant be number and at least 3 characters long.")
    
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
    
    return subdomain, username, password




def  login():
    
    subdomain, username, password = get_user_credentials() 
    
    
    edupage = Edupage()
    

    try: 
        seconf_factory = edupage.login(subdomain, username, password)

        if seconf_factory is not None:
            print("Two-factor authentication is required. Please confirm the login in the Edupage app.")
            seconf_factory.finish_login()
        
        return edupage

    except BadCredentialsException:
        edupage.__exit__(None, None, None)
        raise SystemExit("Invalid username or password.")
    
    except CaptchaException:
        edupage.__exit__(None, None, None)
        raise SystemExit("Captcha required. Please solve the captcha in your browser and try again.")