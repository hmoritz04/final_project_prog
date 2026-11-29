# Liv - first sketch
class Host:
    """
    Purpose: Host is an owner of one or more listings in the city.

    Parameters
    ----------
    host_id : int
        Unique id of the host (the same as the id of its first place).
    place : Place
        The host's initial place.
    city : City
        The city the host belongs to.
    profits : float, default 0
        Money the host has available to bid to buy other places.
    """
    def __init__(self, host_id, place, city, profits=0): # profits start at 0 by default <- could be interesting to start some hosts with much more
        self.host_id = host_id  # given by the city, so it matches place.host_id
        self.city = city
        self.profits = profits  # changes monthly (update_profits) and when buying/selling (city)

        self.area = place.area  # host's area = area of its initial place (1 of the 4 areas with different prices)
        self.assets = set([place.place_id])  # set with the ids of the places that "self" owns. It starts with self's first place

    def update_profits(self):
        """
        This method adds this month's income from all owned places to self.profits
        Income of one place = rate * occupancy
        Returns nothing, since it only updates self.profits
        """
        for pid in self.assets: # we loop over all places that self owns
            place = self.city.places[pid]  # works because place_id = position in city.places
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """
                Make bids for neighbouring places the host can afford with its profits
        
                Returns
                -------
                bids : list of dict
                    One dict per bid with the keys place_id, seller_id, buyer_id, spread and bid_price. This will be used by the city's
                    approve_bids(bids)-method
                    Empty list if no bids.
        """
        # 1) opportunities = neighbours of all my places that i don't own (yet)
        opportunities = set()  # a set, so that a place next to two of my places only counts one time (sets have no duplicates)
        for pid in self.assets:
            opportunities.update(self.city.places[pid].neighbours)  # update = add a whole list to the set
        opportunities = opportunities - self.assets  # remove the ones i already own

        # 2) I bid on every opportunity, that I can afford
        bids = []
        for pid in opportunities:
            place = self.city.places[pid]
            ask_price = place.price[max(place.price)]  # most recent sale price. place.price dictionary has steps as keys and corresponding value is
            # the sales price at that step. We want value for last(=max) key, ie. sales price for last step

            if self.profits >= ask_price:
                #bid_price = self.profits #Thats v0 (unmodified)
                bid_price = min (self.profits, ask_price * 1.1) # Thats v1 (changing the rule)
                bids.append({
                    'place_id': pid,
                    'seller_id': place.host_id,  # current owner, not the original one
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,  # how much more than the asking price i offer (for the same place, then the city's approve_bids(bids)-method will simply let the host with highest spread and thus bid (also = richest) win)
                    'bid_price': bid_price  # i bid all my money (which is a rule we could look into changing, since very unrealistic)
                })

        return bids
    


    