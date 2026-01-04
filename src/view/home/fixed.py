# Home page view for hahaha
from naiogram.core import Text
from ....naiogram.naiogram.core.text import Text

_welcome = "Welcome"
_bye = "Xayr!"

_name = "Mening ismim {name}"
_price = "Iphone narxi - {price}$"





class HomeActivity:
    def __init__(self):
        self.layout = {
            "welcome_text": Text(_welcome, key="home.welcome"),
            "name_text": Text(_name, key="home.name"),
            "price_text": Text(_price, key="home.price"),
            "bye_text": Text(_bye, key="home.bye")
        }

        self.state = {
            "name": "Ilhom",
            "price": 999
        }
