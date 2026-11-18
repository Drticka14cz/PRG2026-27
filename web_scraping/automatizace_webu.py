from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
from os import getenv

load_dotenv()

login = getenv("LOGIN")
password = getenv("PASSWORD")

def main():
    with sync_playwright() as p:

        browser = p.chromium.launch(headless =False)

        page = browser.new_page()

        page.goto("https://moodle-trebesin.cz")

        page.click("span.login.pl-2")
        page.fill("input#username", login)
        page.fill("input#password", password)
        page.click("#loginbtn")

        #page.wait_for_timeout(1000) # čeká jednu sekundu
        #page.wait_for_selector(#prvek) # čeká na element
        #element = page.locator("#nahodne_id") # uloží element
        #text_elementu = element.text_content() # získá obsah elementu
        
        
        
        input("konec?")
        browser.close()

if __name__ == "__main__":
    main()