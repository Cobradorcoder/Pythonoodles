#Gemini Prompt
#Hi I would like to make a python application that adheres to check list manisfesto. Please provide an architecture of headless api driven middle tier and the data is peristed in a json file
#. also provide the development work items. and test cases

#create virtual enviroment CheckBox Manifiesto API (cbmAPI) - python -m venv cbmAPI 
#cbmAPI\Scripts\activate.bat

from yt_dlp import YoutubeDL

#url = "https://www.youtube.com/watch?v=acw16d6CCnY"
url = "https://www.youtube.com/watch?v=5lA9RqmvVg8"

ydl_opts = {
    #"outtmpl":r"D:\Edi\TestSpace\Python\$(title)s.%(ext)s"
    "outtmpl":r"D:\Edi\TestSpace\Python\cbmAPI\$(title)s.%(ext)s"
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url]) 