from playwright.sync_api import sync_playwright

def main():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()
        page.goto("https://xkcd.com/")
        page.locator("div#comic>img").screenshot(path="screenshot2.png")
        page.click("#middleContainer > ul:nth-child(2) > li:nth-child(2) > a")
        page.locator("div#comic>img").screenshot(path="screenshot3.png")
        page.click("#middleContainer > ul:nth-child(2) > li:nth-child(2) > a")
        page.locator("div#comic>img").screenshot(path="screenshot4.png")
        page.screenshot(path="screenshot.png", full_page=True)
        
        input("konec?")
        browser.close()
    

if __name__ == "__main__":
    main()