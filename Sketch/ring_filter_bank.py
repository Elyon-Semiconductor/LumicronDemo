import lumicron as lm
import lumicron_demo.all as pdk

# Driving dimensions (µm)
filter_spacing = 50.0

c = lm.CELL("ring_filter_bank")

# Components
ring_1 = c.add(pdk.RingBus())
ring_2 = c.add(pdk.RingBus())

# Parametric placement & constraints
c.Place(ring_2).using("C").at((1.004, -38.7066)).flipY()
c.Place(ring_1).using("o1").at((21.004, 0.0)).aligned_y(ring_2.ports["o1"]).move_by(0.0, filter_spacing)

c.to_gds("ring_filter_bank.gds")
