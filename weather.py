from tkinter import *
from PIL import Image, ImageTk
import requests

root=Tk()
root.title('Weather App')
ico=Image.open('wea.jpg')
photo=ImageTk.PhotoImage(ico)
root.wm_iconphoto(False,photo)




def get_data(event):
    city=user.get()
    print(city)
    API_URL="https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=be8c6b384477702d566e718cfd6c2814"
    resp=requests.get(API_URL)
    #print(resp)
    if resp.status_code==200:
        data=resp.json()
        Temperature=round(data['main']['temp']-273.15)
        #print(Temperature)
        pressure=data['main']['pressure']
        humidity=data['main']['humidity']
        wind=data['wind']['speed']
        cond=data['weather'][0]['main']
        #print(Temperature,pressure,humidity,wind,cond)
        output='Temperature:'+str(Temperature)+'c'+'\n'+'Pressure:'+str(pressure)+'hpa'+'\n'+'Humidity:'+str(humidity)+'%'+'\n'+'Wind:'+str(wind)+'m/s'+'\n'+'Condition:'+cond
        print(output)
        label.config(text=output)



user=Entry(root,width=30,justify=CENTER,bg='pink',font=('poppins',20,'bold'))
user.grid(row=0,column=0)
user.bind('<Return>',get_data)

label=Label(root,width=26,bg='red',font=('poppins',20,'bold'))
label.grid(row=2,column=0)

root.mainloop()
