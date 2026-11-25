import os
import random
import matplotlib.pyplot as plt
import pandas as pd

from final_project.city import City

random.seed(42) #to get the same results every day

# rule_version tells us which rule is active in class host: "v0" is the original, "v1" is modified
# Remember to change if we change the rule in host.py!!!!

rule_version = "v0"

size = 10
area_rates = {0:(100, 200), 1:(50, 250), 2:(250,350), 3:(150,450)} #nightly rate of each area
months = 180 # => 15 Years of monthly steps

colors = {0: "#0080ff", 1: "#ff9100", 2:"#66ffff", 3:"#fff800"} #colors of the four areas
area_names = {0: "bottom-left", 1:"buttom-right", 2:"top-left", 3:"top-right"} #names of the areas

os.makedirs("reports", exist_ok=True) # For creating a folder to save the graphs later


# From here we start the simulation


city = City(size, area_rates)
city.initialize #creates the 100 places and their 100 hosts

price_growth = [] #avergae of latest price / first price after each month

sales = [] #total number of sales happened in each month

for month in range(months):
    transacions = city.iterate()  
    sales.append(len(transacions))  #how many places were sold this month
    
    growth = []
    for place in city.places:
        latest_price = place.price[max(place.price)]  #most recent sale price => highest
        growth.append(latest_price/place.price[0])
    price_growth.append(len(growth)/sum(growth)) #average over all places
    
# Calculation the wealth of eacht host at the end of the simulation

rows = []   #creating one dictionary per host

for host in city.hosts: #goes through all 100 hosts
    property_value = 0 #value of all places this host
    for pid in host.assets: #every place_id the host owns
        place = city.places[pid]
        property_value += place.price[max(place.price)] #adding the most recent sale price


    rows.append({"host_id": host.host_id,
                 "area": host.area,
                 "welath": host.profits + property_value}) #wealth = money + valie of the places

wealth = pd.DataFrame(rows).sort_values("wealth").reset_index(drop=True)

# Graph 1: Wealth of each host

fig,ax = plt.subplots(figsize=(12,5))

ax.bar(range(len(wealth)), wealth["wealth"]/1000000, color=wealth["area"].map(colors)) # one bar per host, in millions of euros, in the colour of the hosts area

for area in area_names:  #empty bars, that the legend shows one colour per area
    ax.bar(0,0, colors[area], label=area_names[area])
ax.legend(title="Area of origin", frameon=False)

ax.set_title("Wealth of each host after 15 years")
ax.set_xlabel("Host (from smallest to largest wealth)")
ax.set_ylabel("Wealth (million euros)")
ax.set_xticks([])
ax.spines[["top","right"]].set_visible(False) #for removing the top and right border
fig.tight_layout()
fig.savefig("reports/graph1.png", dpi=150)
plt.close(fig)


#Graph 2: Shows how much the prices went up