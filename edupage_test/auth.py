from edupage_api import Edupage
from edupage_api.exceptions import BadCredentialsException, CaptchaException

from getpass import getpass

from pathlib import Path


import json

import keyring
import keyring.errors


SERVICE = "edupage"

config_file_path = Path("config.json")


class LoginError(Exception): 
    pass

def load_saved_account():
    if not config_file_path.exists():
        return None, None  # Return None for both username and subdomain if the config file doesn't exist
    try:

        data = json.load(config_file_path.open("r"))
        username = data.get("username", "").strip()
        subdomain = data.get("subdomain", "").strip()
        if username and subdomain:
            return username, subdomain

    except (json.JSONDecodeError, OSError):
      
        print("Error: Failed to decode JSON from the configuration file.")
        pass
        
    return None, None
  
  
def save_account(username, subdomain): 
    
    data = {"username": username, "subdomain": subdomain}
    config_file_path.write_text(json.dumps(data, indent=4), encoding='utf-8') # Save the username and subdomain to the config file
   
def clear_saved_account():
    if config_file_path.exists():
        config_file_path.unlink()  # Delete the configuration file   
   
    
    
def get_user_credentials(force_new = False):
    
    username, subdomain = (None, None) if force_new else load_saved_account()
    
    loaded_username, loaded_subdomain = load_saved_account()
    
    if not subdomain or not username:
      
    
            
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
        save_account(username, subdomain)
        
        
        
        
        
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




def  login(change_account=False):
    username, password, subdomain = get_user_credentials(force_new=change_account)
   
    edupage = Edupage() 
    print(f"Edupage object: {edupage}")  # Debugging statement to check the edupage object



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