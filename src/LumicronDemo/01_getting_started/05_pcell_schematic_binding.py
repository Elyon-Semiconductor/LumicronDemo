import lumicron as lm
from lumicron_demo.all import MMI1x2

@lm.pcell
def mzi(
    x_sep: float,
    dL: float
):
    c = lm.CELL("MZI_EXAMPLE")
    
    splitter = c.add(MMI1x2())
    combiner = c.add(MMI1x2())
    
    c.Place(splitter).using(splitter.ports["o1"]).at((-x_sep/2,0))
    c.Place(combiner).using(combiner.ports["o1"]).relative_to(splitter.ports["o2"]).move_by(dx=x_sep).rotate_by(180.0)
    
    r1 = c.Route(splitter.ports["o2"]).to(combiner.ports["o1"])
    r2 = c.Route(splitter.ports["o1"]).to(combiner.ports["o2"]).match_length_to(r1, dL=dL, style="direct", flip=True)
    
    splitter.promote({"i1": "in"})
    combiner.promote({"i1": "out"})

    return c
    
@lm.circuit
def mzi_circuit(layout):
    circ = lm.CIRCUIT(layout=layout, simulation={"basis": "realized"})

    laser = circ.add(lm.Source(amplitude=1.0, phase_deg=0.0), name="laser")
    det = circ.add(lm.Detector(), name="through")

    circ.connect(laser.ports["out"]).to(circ.ports["in"])
    circ.connect(circ.ports["out"]).to(det.ports["input"])

    circ.simulate(wavelength_um=(1.50, 1.60, 201))
    return circ


if __name__ == "__main__":
    layout = mzi(x_sep=200.0, dL=100.0)
    circuit = mzi_circuit(layout)

    layout.view_layout()      # Physical layout in Layout workspace
    layout.view_sketch()
    circuit.view_circuit()    # Read-only bound schematic ("Open Schematic" toast)
    # circuit.view_results()  # Un-comment this to run a circuit simulation and view results
    