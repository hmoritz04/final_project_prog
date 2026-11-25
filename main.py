import os
import random
import matplotlib.pyplot as plt
import pandas as pd

from final_project.city import City

random.seed(42) #to get the same results every day

size = 10
area_rates = {0:(100, 200), 1:(50, 250), 2:(250,350), 3:(150,450)}
months = 180 # => 15 Years

colors = {0: "#0080ff", 1: "#ff9100", 2:"#66ffff", 3:"#fff800"} #colors of the four areas
area_names = {0: "bottom-left", 1:"buttom-right", 2:"top-left", 3:"top-right"} #names of the areas

os.makedirs("reports", exist_ok=True) # For creating a folder to save the graphs later


# From here we start the simulation


city = City(size, area_rates)
city.initialize

price_growth = [] #avergae of latest price / first price after each month

sales = [] #total number of sales happened in each month

for month in range(months):
    transacions = city.iterate()
    sales.append(len(transacions))
    
    growth = []
    for place in city.places:
        latest_price = place.price[max(place.price)]
        growth.append(latest_price/place.price[0])
    price_growth.append(len(growth)/sum(growth))
    


