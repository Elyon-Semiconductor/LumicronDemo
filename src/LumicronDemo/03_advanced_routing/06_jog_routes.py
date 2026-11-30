import lumicron as lm
import lumicron_demo.all as pdk

@lm.pcell
def single_jog():
    c = lm.CELL()
    
    t1 = c.add(pdk.Taper())
    t2 = c.add(pdk.Taper())
    
    c.Place(t1).at((0.0, 0.0))
    c.Place(t2).at((1000.0, 500.0)).rotate_by(180.0)
    
    route = (
    c.Route(t1.ports["o1"], style="manhattan", radius=10)
    .go("E", by=100.0)
    .jog(by=50, until=250)
    .jog(by=-50)
    .go("E", by=200.0)
    .to(t2.ports["o1"])
    )
        
    return c
    
@lm.pcell
def nested_jog():
    c = lm.CELL()
    
    t1 = c.add(pdk.Taper())
    t2 = c.add(pdk.Taper())
    
    c.Place(t1).at((0.0, 0.0))
    c.Place(t2).at((1000.0, 500.0)).rotate_by(180.0)
    
    route = (
    c.Route(t1.ports["o1"], style="manhattan", radius=10)
    .go("E", by=100.0)
    .jog(by=50, until=250.0)
    .jog(by=100, until=100.0)
    .jog(by=-30, until=50.0)
    .jog(by=-120, until=100.0)
    .go("E", by=200.0)
    .to(t2.ports["o1"])
    )
        
    return c
    
@lm.pcell
def vertical_jog():
    c = lm.CELL()
    
    t1 = c.add(pdk.Taper())
    t2 = c.add(pdk.Taper())
    
    c.Place(t1).at((0.0, 0.0))
    c.Place(t2).at((1000.0, 500.0)).rotate_by(180.0)
    
    route = (
    c.Route(t1.ports["o1"], style="manhattan", radius=10)
    .go("E", by=100.0)
    .jog(by=50, until=250)
    .jog(by=-50)
    .go("E", by=200.0)
    .go("N", by=100.0)
    .jog(by=50.0, until=250.0)
    .jog(by=-50.0)
    .to(t2.ports["o1"])
    )
        
    return c
    
if __name__ == "__main__":
    vertical_jog()