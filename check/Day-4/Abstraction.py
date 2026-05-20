from abc import ABC, abstractmethod
#abstract class

class browser(ABC):
     @abstractmethod
     def launch(self):
          pass

    #child class 1
class Chromebrowser(browser):
        def launch(self):
            print("Launching chrome browser")
    #child class 2
class Firefoxbrowser