import lumicron as lm
import lumicron_demo.all as pdk

# Driving dimensions (µm)
l0_l1_x_spacing = 50.0
l1_l2_x_spacing = 50.0
l2_inner_port_y_spacing = 30.0
l1_splitter_y_spacing = 75.0

c = lm.CELL("splitter_tree")

# Group: Group 1
mmi_1 = c.add(pdk.MMI1x2())
mmi_2 = c.add(pdk.MMI1x2())
mmi_3 = c.add(pdk.MMI1x2())
mmi_4 = c.add(pdk.MMI1x2())
mmi_5 = c.add(pdk.MMI1x2())
mmi_6 = c.add(pdk.MMI1x2())
mmi_7 = c.add(pdk.MMI1x2())

# Parametric placement & constraints
c.Place(mmi_1).using("C").at((21.6685, -0.7989))
c.Place(mmi_2).using("i1").relative_to(mmi_1.ports["o2"]).at((l0_l1_x_spacing, 0.0)).aligned_y(mmi_1.ports["i1"]).move_by(0.0, (l1_splitter_y_spacing / 2.0))
c.Place(mmi_3).using("i1").relative_to(mmi_1.ports["o2"]).at((l0_l1_x_spacing, 0.0)).aligned_y(mmi_1.ports["i1"]).move_by(0.0, -(l1_splitter_y_spacing / 2.0))
c.Place(mmi_7).using("i1").relative_to(mmi_3.ports["o2"]).at((l1_l2_x_spacing, 0.0)).aligned_y(mmi_3.ports["i1"]).move_by(0.0, -16.5)
c.Place(mmi_6).using("i1").relative_to(mmi_3.ports["o2"]).at((l1_l2_x_spacing, 0.0)).aligned_y(mmi_3.ports["i1"]).move_by(0.0, 16.5)
c.Place(mmi_4).using("i1").relative_to(mmi_2.ports["o2"]).at((l1_l2_x_spacing, 0.0)).aligned_y(mmi_2.ports["i1"]).move_by(0.0, 16.5)
c.Place(mmi_5).using("i1").relative_to(mmi_4.ports["i1"]).at((0.0, 0.0)).aligned_y(mmi_2.ports["i1"]).move_by(0.0, -16.5)

# Waveguide routing & path-length matching
r_1 = c.Route(mmi_1.ports["o2"], mmi_2.ports["i1"], radius=20.0, style="direct")
r_2 = c.Route(mmi_1.ports["o1"], mmi_3.ports["i1"], radius=20.0, style="direct")
r_3 = c.Route(mmi_3.ports["o1"], mmi_7.ports["i1"], radius=20.0, style="direct")
r_4 = c.Route(mmi_3.ports["o2"], mmi_6.ports["i1"], radius=20.0, style="direct")
r_5 = c.Route(mmi_2.ports["o1"], mmi_5.ports["i1"], radius=20.0, style="direct")
r_6 = c.Route(mmi_2.ports["o2"], mmi_4.ports["i1"], radius=20.0, style="direct")

c.to_gds("splitter_tree.gds")
