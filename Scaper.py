#This is all the logic for the scraper
#Needs to be written for reuse. I want the user to be able to choose what websites to check
#will also make an Excel file with the cheapest on top
#make sure to stagger requests or put a sleep timer to keep it from looking like an attack.

#Ensure that the data is public so that the scraper remains ethical
#Four websites to check:
#   1) Summit
#   2) O'Reilly's
#   3) Autozone
#   4) Amazon

import pandas as pd

class PartScraper():
    def __init__(self):
        self.all_data = []

    def scrape_part(self, part_query):
        print(f"Seaching for: {part_query}...")

        new_results = []

        self.all_data.extend(new_results)

    def export_to_excel(self, file_name="AutoParts_Report.xlsx"):
        if not self.all_data:
            return print("No data collected.")

        df = pd.DataFrame(self.all_data)

        df_sorted = df.sort_values(by=['Price', 'Rating'], ascending=[True, False])

        df_compare = df.pivot_table(index='Part', columns='Brand', values='Price')


        with pd.ExcelWriter(file_name, engine='openpyxl') as writer:
            df_sorted.to_excel(writer, sheet_name='Sorted_list', index=False)
            df_compare.to_excel(writer, sheet_name='Price_Comparison')

        print(f"File saved: {file_name}")

