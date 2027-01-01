
import tkinter as tk
import requests
import tkinter.messagebox as msgbox

def get_weather():
    city=get_city.get()
    api_key = "4fe5f88dbd23e71cca075365e00b4cc0"
    url_link = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(url_link)
    data = response.json()


    if data ['cod'] ==200:
        def display_weather():
            temperature_kelvin  = data['main']['temp']
            temperature_celcius = temperature_kelvin - 273.15
            lbl_result.config(text=f"{temperature_celcius} C")

        display_weather()
        def display_description ():
            weather_description = data['weather'][0]['description']

            lbl_description.config(text=f"{weather_description} ")
        display_description()

        msgbox.showinfo("Info","Search Successful")
    else:
        lbl_result.config(text="Error or Not Found")
        msgbox.showwarning("Error","Search Failed")




window= tk.Tk()
window.title("Weather Forecast")
window.geometry("400x300")



lbl_title=tk.Label(window,text="Weather Forecast",font=("Arial",25))
lbl_title.pack()

frame= tk.Frame(window)
frame.pack()

lbl_weather= tk.Label(frame,text="Please enter your city",font=("Arial",15))
lbl_weather.grid(row=2,column=1)

get_city=tk.Entry(frame,text="Please Enter City",width=10)
get_city.grid(row=2,column=2)

btn_search = tk.Button(frame, text="Search", font=("Arial", 12),command=get_weather)
btn_search.grid(row=2, column=3, padx=5)

lbl_result = tk.Label(frame, text="Result : ", font=("Arial", 13), justify="left")
lbl_result.grid(row=3,column=1)

lbl_description = tk.Label(frame, text="Description", font=("Arial", 13), justify="left")
lbl_description.grid(row=4,column=1)









window.mainloop()

