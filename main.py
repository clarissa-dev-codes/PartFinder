#This is where the magic happens
import Scaper
from Scaper import PartScraper


class Main():
    def __init__(self):
        scraper = PartScraper()



        scraper.export_to_excel("My_AutoParts_Comparion.xlsx")