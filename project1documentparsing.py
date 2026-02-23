import sys
import requests
from bs4 import BeautifulSoup

def main():
    if len(sys.argv) <= 1:
        print("url is not provided")
        return
    
    url = sys.argv[1]
    result = requests.get(url, 
                        timeout=10,
                        headers= { "User-Agent": "Mozilla/5.0" }
                        )
                        
    if result.status_code != 200:
        print("Not successfull parsing")
        return
    
    html = result.text
    parser = BeautifulSoup(html, 'html.parser')

    title = ""
    bodytext = ""
    allLinks = []

    if parser.title: 
        title = parser.title.string.strip()

    if parser.body:
        bodytext = "\n".join(parser.body.stripped_strings)

    for a in parser.find_all('a'):
        allLinks.append(a.get('href'))

    print(f"Title of the document: {title}")
    print()
    print("Body of the document:")
    print(bodytext)
    print()
    print("All hyperlinks: ")
    print(allLinks)


main()