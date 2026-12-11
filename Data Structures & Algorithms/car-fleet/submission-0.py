class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i],speed[i]])
        cars.sort(key =lambda x:x[0],reverse = True)
        fleets = 0
        prevPos = 0 
        prevSpd = 1
        for pos,spd in cars:
            if fleets == 0:
                fleets += 1
                prevPos = pos
                prevSpd = spd
            elif (target-pos)*prevSpd > (target-prevPos)*spd:
                fleets += 1
                prevPos = pos
                prevSpd = spd
        return fleets