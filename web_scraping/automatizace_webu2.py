from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
from os import getenv

load_dotenv()



def main():
    with sync_playwright() as p:

        browser = p.chromium.launch(headless =False)

        page = browser.new_page()

        page.goto("https://www.trebesin.cz/")

        page.click("#fav-nav>div>div>div.moduletable_menu>ul>li.item-104.deeper.parent")
        
        
        
        input("konec?")
        browser.close()

if __name__ == "__main__":
    main()


