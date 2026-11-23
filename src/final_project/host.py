# Liv - first sketch
class Host:
    def __init__(self, host_id, place, city, profits=0): # profits start at 0 by default <- could be interesting to start some hosts with much more
        self.host_id = host_id  # given by the city, so it matches place.host_id
        self.city = city
        self.profits = profits  # changes monthly (update_profits) and when buying/selling (city)

        self.area = place.area  # host's area = area of its initial place (1 of the 4 areas with different prices)
        self.assets = set([place.place_id])  # set with the ids of the places that "self" owns. It starts with self's first place

# To do:
    # Add my two methods - update_profits and make_bids
    