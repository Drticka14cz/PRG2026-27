from bs4 import BeautifulSoup
import requests

url = "https://www.trebesin.cz/aktuality"

def main():
    
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")

    headings = soup.select(".page-header>h2>a")
    
   
    for i in headings:
        print(i.text.strip())


    headings2 = soup.select("ol>li")

    # print(headings2)
    for i in headings2:
        i.select("a")
        print(i.text.strip())
    
    

if __name__ == "__main__":
    main()