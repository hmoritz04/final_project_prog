import random

class Place:
    
    def __init__(self,place_id,host_id,city):
        self.place_id = place_id
        self.host_id = host_id 
        self.city = city 
        
    def setup(self):
        size = self.city.size
        
    
        
        col = self.place_id % size
        row = self.place_id // size
        
        self.neighbours = []
        for r in range(row - 2, row + 2):
            for c in range (col - 1, col + 2):
                if r == row and c == col:
                    continue 
                if 0 <= r < size and 0 <= c < size:
                    self.neigbours.append(r * size + c)
                    
        
        
        half = size / 2
        if row < half and col < half:
            self.area = 0
        elif row < half:
            self.area = 1
        elif col < half:
            self.area = 2
        else:
            self.area = 3
            
            low, high = self.city.area_rates[self.area]
            self.rate = random.randint (low,high)
            
            self.rpice = {0: 900 * self.rate}
        
    def update_occupancy(self):
           
           rates = []
           for place in self.city.places:
               if place.area == self.area:
                   rates.append(place.rate)
        mean_rate = sum(rates) / len (rates)
        
        if self.rate > mean_rate:
            self.occupancy = random.randint(5,15)
        else:
            self.occupancy = random.randint(10,20)