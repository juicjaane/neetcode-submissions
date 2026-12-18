class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), key=lambda car: car[0], reverse=True)
        fleets = []
        total = 0
        for pos, speed in cars:
            print(pos)
            time = (target - pos)/speed
            if fleets and fleets[-1]>=time:
                curr = fleets.pop()
                fleets.append(max(time, curr))
            else:
                fleets=[]
                total +=1
                fleets.append(time)
        return total
