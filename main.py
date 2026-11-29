import os
import random
import matplotlib.pyplot as plt
import pandas as pd

from final_project.city import City

random.seed(42) #to get the same results every time

# rule_version tells us which rule is active in class host: "v0" is the original, "v1" is modified
# Remember to change if we change the rule in host.py!!!!

rule_version = "v0"

size = 10
area_rates = {0:(100, 200), 1:(50, 250), 2:(250,350), 3:(150,450)} #nightly rate of each area
months = 180 # => 15 Years of monthly steps

colors = {0: "#0080ff", 1: "#ff9100", 2:"#66ffff", 3:"#fff800"} #colors of the four areas
area_names = {0: "bottom-left", 1:"bottom-right", 2:"top-left", 3:"top-right"} #names of the areas

os.makedirs("reports", exist_ok=True) # For creating a folder to save the graphs later


# From here we start the simulation


city = City(size, area_rates)
city.initialize() #creates the 100 places and their 100 hosts

price_growth = [] #average of latest price / first price after each month

sales = [] #total number of sales happened in each month

for month in range(months):
    transacions = city.iterate()  
    sales.append(len(transacions))  #how many places were sold this month
    
    growth = []
    for place in city.places:
        latest_price = place.price[max(place.price)]  #most recent sale price => highest
        growth.append(latest_price/place.price[0])
    price_growth.append(sum(growth)/len(growth)) #average over all places
    
# Calculation the wealth of each host at the end of the simulation

rows = []   #creating one dictionary per host

for host in city.hosts: #goes through all 100 hosts
    property_value = 0 #value of all places this host
    for pid in host.assets: #every place_id the host owns
        place = city.places[pid]
        property_value += place.price[max(place.price)] #adding the most recent sale price


    rows.append({"host_id": host.host_id,
                 "area": host.area,
                 "wealth": host.profits + property_value}) #wealth = money + value of the places

wealth = pd.DataFrame(rows).sort_values("wealth").reset_index(drop=True)

# Graph 1: Wealth of each host

fig,ax = plt.subplots(figsize=(12,5))

ax.bar(range(len(wealth)), wealth["wealth"]/1000000, color=wealth["area"].map(colors)) # one bar per host, in millions of euros, in the colour of the hosts area

for area in area_names:  #empty bars, that the legend shows one colour per area
    ax.bar(0,0, color = colors[area], label=area_names[area])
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

years = [mon / 12 for mon in range(1,months + 1)] # convert months to years (for x-axis)

fig,ax = plt.subplots(figsize=(10,5))
ax.plot(years,price_growth,color=colors[0],linewidth=2)

#To make sure that the final value will be written to the end of the line
ax.annotate(f"{price_growth[-1]:.1f}x", xy = (years[-1],price_growth[-1]), xytext = (5,0), textcoords="offset points", va="center")

ax.set_yscale("log")
ax.set_ylim(0.9,60)
ax.set_yticks([1,2,5,10,20,50])
ax.set_yticklabels(["1x","2x","5x","10x","20x","50x"])

# Here we decide, which bidding rule will be used

if rule_version == "v0":
    rule_text ="hosts bid all their profits"
else:
    rule_text ="hosts bid at most 10% above the asking price"
    

ax.set_title(f"Average sale price compared to first price ({rule_text})")
ax.set_xlabel("Years")
ax.set_ylabel("Latest sale price / first price")
ax.grid(axis="y", color = "#d9d9d9") #for lighting up the horizontal lines to read the values

ax.spines[["top","right"]].set_visible(False)
fig.tight_layout()
fig.savefig(f"reports/graph2_{rule_version}.png",dpi = 150) #=> saves the graphs as graph2_v0.png or graph2_v1.png

plt.close(fig)


#short summary output

owners = 0
for host in city.hosts:
    if len(host.assets) > 0: # because host still owns at least one place
        owners += 1


print("Done:", city.step, "months, rule", rule_version)
print("Hosts that are still owner of a place:", owners, "of", len(city.hosts))
print("Total sales: ", sum(sales))