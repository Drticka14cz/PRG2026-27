from bs4 import BeautifulSoup
import requests

url = "https://github.com/souhrada/PRG-hodiny-25/commits/main/"

def main():
    # print("MRDKA")
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")
    # commits = soup.select("h4")
    # print(commits.text)
    headings = soup.select("h4")
    
    idx = 0
    for i in headings:
        if idx < 1:
            print(i.text.strip())
        idx +=1
    
    

if __name__ == "__main__":
    main()