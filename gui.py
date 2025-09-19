import tkinter as tk
from subprocess import Popen

root = tk.Tk()
root.title("Data_Visualisation_App_17")
root.geometry("600x500")
root.configure(background="Coral")
label = tk.Label(root,text="Data Vis GUI",background="Aqua",foreground="Black",font=("Roboto",24))
label.pack()

def run_OceanScript():
    path = "oceanVis.py"
    Popen(["python", path])

Oceanbutton = tk.Button(root,text="Ocean Prox and house value [Hassan]",command=run_OceanScript,background="Black",foreground="White",font=("Roboto",14))
Oceanbutton.pack(pady=30)
#displays the two related visualizations in the oceanVis.py file

def run_Geoscript():
    path = "geoVis.py"
    Popen(["python", path])

Geobutton = tk.Button(root,text="Location and house value [Hassan]",command=run_Geoscript,background="Black",foreground="White",font=("Roboto",14))
Geobutton.pack(pady=30)
#displays the two related visualizations in the geoVis.py file


def run_Incomescript():
    path = "income_distribution.py"
    Popen(["python", path])

Incbutton = tk.Button(root,text="Income Distribution [Mustafa]",command=run_Incomescript,background="Black",foreground="White",font=("Roboto",14))
Incbutton.pack(pady=30)

def run_Housescript():
    path = "house_rooms_distribution.py"
    Popen(["python", path])
Housebutton = tk.Button(root,text="House & Rooms Distribution [Mustafa]",command=run_Housescript,background="Black",foreground="White",font=("Roboto",14))
Housebutton.pack(pady=30)

def run_co_linechart():
    path = "co_linechart.py"
    Popen(["python", path])

co_line_button = tk.Button(root,text="Income-House Value Chart [Co]",command=run_co_linechart,background="Black",foreground="White",font=("Roboto",14))
co_line_button.pack(pady=30)

def run_co_geoVis():
    path = "co_geoVis.py"
    Popen(["python", path])

coGeoVis_button = tk.Button(root,text="Geo House Value [Co]",command=run_co_geoVis,background="Black",foreground="White",font=("Roboto",14))
coGeoVis_button.pack(pady=30)


def run_median_age():
    path = "median_age.py"
    Popen(["python", path])

median_age_button = tk.Button(root,text="housing median age [Louai]",command=run_OceanScript,background="Black",foreground="White",font=("Roboto",14))
median_age_button.pack(pady=30)

def run_median_income():
    path = "median income against households.py"
    Popen(["python", path])

median_income_button = tk.Button(root,text=" median income against households [Louai]",command=run_OceanScript,background="Black",foreground="White",font=("Roboto",14))
median_income_button.pack(pady=30)

def run_bedrooms():
    path = "bedroom per person hexbin.py"
    Popen(["python", path])

bedrooms_button = tk.Button(root,text="bedroom per person [Louai]",command=run_OceanScript,background="Black",foreground="White",font=("Roboto",14))
bedrooms_button.pack(pady=30)



root.mainloop()
