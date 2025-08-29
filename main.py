from web_scrap import WebScrap
from automate_entry import AutomateEntry

scrap = WebScrap()
data_entry = AutomateEntry()

HOUSE_PRICE = scrap.get_price()
HOUSE_LINK = scrap.get_link()
HOUSE_ADDRESS = scrap.get_address()

for n in range(len(HOUSE_LINK)):
    data_entry.input_data(address=HOUSE_ADDRESS[n], price=HOUSE_PRICE[n], link=HOUSE_LINK[n])


