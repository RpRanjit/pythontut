import requests
from bs4 import BeautifulSoup

url = "https://www.hamropatro.com/sitemap.xml"

# get request to the webpage
response = requests.get(url)
print(response.text)

# parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Extract the required data
nepali_date = soup.find(class_= "nep").text.strip()
english_date = soup.find(class_= "eng").text.strip()
time_nepali = soup.find(class_= "time").text.strip()
panchang = soup.find(style="line-height: 1.9").text.strip()

#print the extracted data
file_handler = open("data.txt","w",encoding="utf-8")
file_handler.write(f"Nepali Date: {nepali_date}\n")
file_handler.write(f"English Date: {english_date}\n")
file_handler.write(f"Time: {time_nepali}\n")
file_handler.write(f"Panchang: {panchang}\n")
file_handler.close()

print(f"Nepali Date: {nepali_date}")
print(f"English Date: {english_date}")
print(f"Time: {time_nepali}")
print(f"Panchang: {panchang}")
