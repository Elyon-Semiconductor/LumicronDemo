"""Single, nested and horizontal/vertical bundle jogs, qualified for eight channels."""

import lumicron as lm
import lumicron_demo.all as pdk


@lm.pcell
def taper_array(n_tapers: int):
    c = lm.CELL()
    for i in range(n_tapers):
        ref = c.add(pdk.Taper())
        c.Place(ref).at((0.0, 127.0 * i))
        ref.promote(ports={"i1": f"in_{i}", "o1": f"out_{i}"})
    return c


@lm.pcell
def single_jog_bundle(n_tapers: int):
    # Keep the original +/-100 um jog; x=2000 leaves room for eight-lane fanout.
    c = lm.CELL()
    left = c.add(taper_array(n_tapers=n_tapers))
    right = c.add(taper_array(n_tapers=n_tapers))
    c.Place(left).using("C").at((0.0, 0.0))
    c.Place(right).using("C").at((2000.0, 500.0)).flipX()
    sources = [left.ports[f"out_{i}"] for i in range(n_tapers)]
    destinations = [right.ports[f"out_{i}"] for i in range(n_tapers)]

    (
        c.Route(sources, style="manhattan", radius=10, bend="circular")
        .go("E", by=500.0)
        .jog(by=100.0, until=400.0)
        .jog(by=-100.0)
        .go("E", by=100.0)
        .to(destinations)
    )
    return c


@lm.pcell
def nested_jog_bundle(n_tapers: int):
    # The scalar nested offsets are scaled x4 for this eight-lane footprint.
    # +200 +400 -120 -480 returns to the starting lane.
    # Each until=400 is a new forward span measured from the current position.
    c = lm.CELL()
    left = c.add(taper_array(n_tapers=n_tapers))
    right = c.add(taper_array(n_tapers=n_tapers))
    c.Place(left).using("C").at((0.0, 0.0))
    c.Place(right).using("C").at((3000.0, 500.0)).flipX()
    sources = [left.ports[f"out_{i}"] for i in range(n_tapers)]
    destinations = [right.ports[f"out_{i}"] for i in range(n_tapers)]

    (
        c.Route(sources, style="manhattan", radius=10, bend="circular")
        .go("E", by=500.0)
        .jog(by=200.0, until=400.0)
        .jog(by=400.0, until=400.0)
        .jog(by=-120.0, until=400.0)
        .jog(by=-480.0, until=400.0)
        .go("E", by=200.0)
        .to(destinations)
    )
    return c


@lm.pcell
def vertical_jog_bundle(n_tapers: int):
    # Wider jogs and a larger footprint leave room for eight lanes at R=10 um.
    # Positive by is left of travel: north while heading east, west while north.
    c = lm.CELL()
    left = c.add(taper_array(n_tapers=n_tapers))
    right = c.add(taper_array(n_tapers=n_tapers))
    c.Place(left).using("C").at((0.0, 0.0))
    c.Place(right).using("C").at((3000.0, 1600.0)).flipX()
    sources = [left.ports[f"out_{i}"] for i in range(n_tapers)]
    destinations = [right.ports[f"out_{i}"] for i in range(n_tapers)]

    (
        c.Route(sources, style="manhattan", radius=10, bend="circular")
        .go("E", by=500.0)
        .jog(by=100.0, until=400.0)
        .jog(by=-100.0)
        .go("E", by=200.0)
        .go("N", by=300.0)
        .jog(by=400.0, until=400.0)
        .jog(by=-400.0)
        .to(destinations)
    )
    return c


if __name__ == "__main__":
    # Run one example at a time.
    # single_jog_bundle(n_tapers=8)
    # nested_jog_bundle(n_tapers=8)
    vertical_jog_bundle(n_tapers=8).view_sketch()
