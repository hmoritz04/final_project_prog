import random

class Place:
    
    def __init__(self,place_id,host_id,city):
        self.place_id = place_id #unique number of the listings
        self.host_id = host_id  #number of the current owner
        self.city = city # the city the listing is located in
        
    def setup(self):
        size = self.city.size
        
        #Position on the grid: row 0 is at the buttom, column 0 on the left
    
        
        col = self.place_id % size
        row = self.place_id // size
        
        #Neighbours: the up to 8 cells around the place => Places near the border or in a corner have fewer neighbours
        self.neighbours = []
        for r in range(row - 1, row + 2):               #row below, same row or row above
            for c in range (col - 1, col + 2):          #column left, same column or column right
                if r == row and c == col:
                    continue                            #continue for skipping the place itself
                if 0 <= r < size and 0 <= c < size:     #only cells inside the grid
                    self.neighbours.append(r * size + c)
                    
        
        #Area: 0: buttom-left, 1: buttom-right, 2: top-left, 3: top-right
        
        half = size / 2
        if row < half and col < half:
            self.area = 0
        elif row < half:
            self.area = 1
        elif col < half:
            self.area = 2
        else:
            self.area = 3
            
        #Rate per night: random number in the price range of the area    
        low, high = self.city.area_rates[self.area]
        self.rate = random.randint (low,high)
        
        #Price history {step: sale price}, starts at step 0    
        self.price = {0: 900 * self.rate}
        
    def update_occupancy(self):
        
        #Mean rate of all places in the same area
        rates = []
        for place in self.city.places:
            if place.area == self.area:
                rates.append(place.rate)
        mean_rate = sum(rates) / len(rates)
        
        # If more expensive than the average in the area => fewer booked nights
        if self.rate > mean_rate:
            self.occupancy = random.randint(5,15) #If above average => 5 to 15 nights per month
        else:
            self.occupancy = random.randint(10,20) #If less or equal => 10 to 20 nights per month
                