class LoginAutomation:

    
    def __init(self):#constructort
        self.__username="admin"#private member variable
        self.__password="admin@123"



    def login(self):
        print("Logging into application")
        print("username:",self.__username)
        print("Password:",self.__password)

    def change_password(self,new_password):
        if(len(new_password))>=8:
              self._password=new_password
              print("Password updated successfully")
        else:
               print("Weak Password")
test=LoginAutomation()
test.login()
test.change_password("securepass")




#############Example 2##########
class Browserconfig:
     def __init__(self):
          self.__browser="chrome"
          self.__timeout=30
     def get_config(self):
          print("Browser:",self.__browser)
          print("Timeout",self.__timeout)
     def set_timeout(self,time):
          if time>0:
               print("Timeout update Sucesfully")
          else:
               print("Invalid timeout value")

config=Browserconfig()
config.get_config()
config.set_timeout(60)
config.get_config()
print(config.__timeout)