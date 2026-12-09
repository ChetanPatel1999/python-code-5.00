#example of multiple inheritance in python
class ballower:
    def setBallower(self,wickets,avg    ):
        self.wickets=wickets
        self.avg=avg
    def displayBallower(self):
        print("wickets : ",self.wickets)
        print("avg : ",self.avg)    

class batsman:
    def setBatsman(self,runs,totalMatches):
        self.runs=runs
        self.totalMatches=totalMatches
    def displayBatsman(self):
        print("runs : ",self.runs)
        print("totalMatches : ",self.totalMatches)

class allrounder(ballower,batsman):
    def setAllrounder(self,name,team):
        self.name=name
        self.team=team
    def displayAllrounder(self):
        print("name : ",self.name)
        print("team : ",self.team)
  

a1=allrounder()
a1.setBallower(100,25.5)
a1.setBatsman(1500,20)
a1.setAllrounder("john","teamA")
a1.displayAllrounder()
a1.displayBallower()
a1.displayBatsman()