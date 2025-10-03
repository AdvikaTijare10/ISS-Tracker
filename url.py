# import urllib.request
# from bs4 import BeautifulSoup
# url="https://www.nasa.gov"
# response=urllib.request.urlopen(url)
# data=response.read()
# text=data.decode("utf-8")
# print(text)
# soup=BeautifulSoup(text,'html.parser')
# page_title=soup.find('title')
# title=page_title.text
# print('page title',title)

# import time
# current_time=time.time()
# print(current_time)
# local_time = time.localtime()  # get structured time object
# formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", local_time)
# print(formatted_time)

# import webbrowser

# webbrowser.open("https://www.nasa.gov")
# webbrowser.open_new("https://www.nasa.gov")       # new window
# webbrowser.open_new_tab("https://www.nasa.gov")   # new tab

import requests
import geocoder
import webbrowser
from bs4 import BeautifulSoup

url='https://whoisinspace.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
file= open("ISS.txt","w")
file.write("The following people are onboard the ISS currently \n")
div_ids=['block-7ba0dc52254345de6889','block-10c7ea7b682271249c94','block-a576a3be33471da3e978','block-e4a21a9546a8b54de090','block-8ecf9f6e9ac3508e4795','block-4cd79352b1a2e7f9d122','block-edcd13e18ae6068463bc','block-d015da8042a407d10761','block-b1cc66dce96591f6ec94','block-8103fb2860b9514783cd']
headings=[]
for div_id in div_ids:
    div=soup.find('div',id=div_id)
    if div:
        h2=div.find('h2')
        file.write(h2.text.strip() + "\n")
       # headings.append(h2.text.strip())
#print(headings)   
g=geocoder.ip('me')
file.write('\n My current location is :'+ str(g.latlng))
file.close()
webbrowser.open('ISS.txt')
import turtle
import requests
import time

# Set up screen
screen = turtle.Screen()
screen.setup(1280, 720)
screen.setworldcoordinates(-180, -90, 180, 90)
screen.bgpic('world-map.gif')
screen.register_shape('iss-icon.gif')

# Set up ISS turtle
iss = turtle.Turtle()
iss.shape('iss-icon.gif')
iss.setheading(45)
iss.penup()

while True:
    try:
        url = 'https://api.wheretheiss.at/v1/satellites/25544'
        response = requests.get(url)
        result = response.json()

        lat = float(result['latitude'])
        long = float(result['longitude'])

        print('\nLatitude:', lat)
        print('Longitude:', long)

        iss.goto(long, lat)
        time.sleep(5)

    except turtle.Terminator:
        print("Turtle window closed — stopping tracker.")
        break
