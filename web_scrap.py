from bs4 import BeautifulSoup
import requests

class WebScrap:
    def __init__(self):
        self.url = " https://appbrewery.github.io/Zillow-Clone/"
        self.response = requests.get(self.url)
        self.site_html = self.response.text
        self.soup = BeautifulSoup(self.site_html, "html.parser")


    def get_price(self):
        house_price = self.soup.find_all(name="span", class_="PropertyCardWrapper__StyledPriceLine")
        price_list = [amount.get_text().split("+")[0].split("/")[0] for amount in house_price]
        return price_list

    def get_link(self):
        house_link = self.soup.find_all(name="a", class_="StyledPropertyCardDataArea-anchor")
        link_list = [link.get("href") for link in house_link]
        return link_list

    def get_address(self):
        house_address = self.soup.find_all(name="a", class_="StyledPropertyCardDataArea-anchor")
        house_address_list = [address.get_text().replace("|", "").strip() for address in house_address]
        return house_address_list






