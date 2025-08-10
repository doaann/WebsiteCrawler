import requests
from bs4 import BeautifulSoup


target_url = input("Enter the url to crawl: ") # like "https://www.google.com"
foundList = []

def make_request(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser")
    return soup
def crawl(url):
    links = make_request(url)
    for link in links.find_all('a'):
        found_link=link.get('href')
        if found_link:
            while "#" in found_link:
                found_link=found_link.split("#")[0]
            if ".com" in found_link and found_link not in foundList:
                foundList.append(found_link)
                print (found_link)
                #recursive
                crawl(found_link)
crawl(target_url)
#html parsing
