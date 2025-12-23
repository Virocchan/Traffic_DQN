# This script creates a VALID route file that matches your new map perfectly.
route_content = """<routes>
    <vType id="car" accel="2.6" decel="4.5" sigma="0.5" length="5" minGap="2.5" maxSpeed="15" guiShape="passenger"/>

    <flow id="flow_NS" begin="0" end="3600" from="E0" to="E2_out" type="car" probability="0.3"/>

    <flow id="flow_SN" begin="0" end="3600" from="E2" to="E0_out" type="car" probability="0.3"/>

    <flow id="flow_WE" begin="0" end="3600" from="E3" to="E1_out" type="car" probability="0.1"/>

    <flow id="flow_EW" begin="0" end="3600" from="E1" to="E3_out" type="car" probability="0.1"/>
</routes>"""

# Write the file to the nets folder
with open("../nets/traffic.rou.xml", "w") as f:
    f.write(route_content)

print("SUCCESS: Route file updated to match the new map!")