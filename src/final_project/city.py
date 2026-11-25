import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from final_project.place import Place
from final_project.host import Host


class City:


  def __init__(self, size, area_rates):
    #defines the constructor __init__, receives size and area_rates as parameters

    self.size = size #stores the size of the city
    self.area_rates = area_rates #stores a dictionary of nightly rate ranges for each area
    self.step = 0 #simulation starts at iteration zero
    self.places = [] #empty list, will store Place instances
    self.hosts = [] #empty list, will store Host instances


  def  initialize(self):
    #method inside the class City, generates a list of Place instances for each grid cell
    grid_size = self.size**2



    self.places = [Place(instance, instance, self) for instance in range(grid_size)]
    #assigns each grid cell a unique place_id and an initial owner with the same host_id
    #self is the reference to the City
    for place in self.places:
      place.setup()
      
    #calls the method setup() for each place in self.places

    self.hosts = [Host(place.place_id, place, self) for place in self.places]


  def approve_bids(self, bids):

    if not bids:
      return []

    #checks whether bids list is empty or not, if bids is empty, returns an empty list

    bids = pd.DataFrame(bids).sort_values("spread", ascending = False, kind = "stable") # kind = "stable" means that for bids with equal spread, then the bids keep the order they had before sorting(so collected in clear market).

    #converts bids into DataFrame, sorts by their spread in descending order

    approved_transactions = []
    non_available_buyer = set()
    non_available_property = set()
    #creates an empty list of approved_transactions, empty sets for available buyers and properties
    #sets do not allow duplicates, which is useful to check whether a buyer or property is available or not



    for bid in bids.to_dict("records"):
      buyer_id = bid["buyer_id"]
      place_id = bid["place_id"]
      if buyer_id in non_available_buyer or place_id in non_available_property:
        continue
      #checks if the buyer and place are available or not, if either condition returns True, the bid is skipped

      approved_transactions.append(bid)
      non_available_buyer.add(buyer_id)
      non_available_property.add(place_id)

      #adds the bid to the list of approved_transactions, and both the place's and buyer's id to the sets to check for uniqueness

    return approved_transactions

  def execute_transactions(self, transactions):
    for transaction in transactions:
      buyer = self.hosts[transaction["buyer_id"]]
      seller = self.hosts[transaction["seller_id"]]
      place = self.places[transaction["place_id"]]
      price = transaction["bid_price"]

      #gets the informations necessary from the dictionary


      buyer.profits -= price
      seller.profits += price

      #updates the profits of both sides

      buyer.assets.add(place.place_id)
      seller.assets.discard(place.place_id)
      place.host_id = buyer.host_id

      #adds the place's id to the buyer's assets, does the oppsite for the seller, updates the id of the place's host




      place.price[self.step] = price

      #adds a key (the step of the simulation), at self.step = t, the price of the place is places[place_id].price[t]


  def clear_market(self):
    bids = []
    for host in self.hosts:
      bids.extend(host.make_bids())
    #adds the host's bids to the empty list
    transactions = self.approve_bids(bids)
    #approves each bid (returns only valid bids as a list of dicts)

    if transactions:
      self.execute_transactions(transactions)

    #checks if there are any transactions, if yes executes the transactions

    return transactions

  def iterate(self):

    self.step += 1
    #self.step gets updated to the current step of the simulation
    for place in self.places:
      place.update_occupancy()
    for host in self.hosts:
      host.update_profits()

    return self.clear_market()

