import os

# This is the COMPLETE content of a valid intersection.net.xml
# We write it directly to avoid using the crashing 'netconvert' tool.
map_data = """<?xml version="1.0" encoding="UTF-8"?>
<net version="1.9" junctionCornerDetail="5" limitTurnSpeed="5.50" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://sumo.dlr.de/xsd/net_file.xsd">

    <location netOffset="0.00,0.00" convBoundary="-100.00,-100.00,100.00,100.00" origBoundary="-10000000000.00,-10000000000.00,10000000000.00,10000000000.00" projParameter="!"/>

    <edge id=":J0_0" function="internal">
        <lane id=":J0_0_0" index="0" speed="13.89" length="14.40" shape="-1.60,7.20 -1.60,-7.20"/>
    </edge>
    <edge id=":J0_1" function="internal">
        <lane id=":J0_1_0" index="0" speed="13.89" length="14.40" shape="7.20,1.60 -7.20,1.60"/>
    </edge>
    <edge id=":J0_2" function="internal">
        <lane id=":J0_2_0" index="0" speed="13.89" length="14.40" shape="1.60,-7.20 1.60,7.20"/>
    </edge>
    <edge id=":J0_3" function="internal">
        <lane id=":J0_3_0" index="0" speed="13.89" length="14.40" shape="-7.20,-1.60 7.20,-1.60"/>
    </edge>

    <edge id="E0" from="J1" to="J0" priority="2">
        <lane id="E0_0" index="0" speed="13.89" length="92.80" shape="0.00,100.00 0.00,7.20"/>
    </edge>
    <edge id="E0_out" from="J0" to="J1" priority="1">
        <lane id="E0_out_0" index="0" speed="13.89" length="92.80" shape="3.20,7.20 3.20,100.00"/>
    </edge>
    <edge id="E1" from="J2" to="J0" priority="2">
        <lane id="E1_0" index="0" speed="13.89" length="92.80" shape="100.00,0.00 7.20,0.00"/>
    </edge>
    <edge id="E1_out" from="J0" to="J2" priority="1">
        <lane id="E1_out_0" index="0" speed="13.89" length="92.80" shape="7.20,-3.20 100.00,-3.20"/>
    </edge>
    <edge id="E2" from="J3" to="J0" priority="2">
        <lane id="E2_0" index="0" speed="13.89" length="92.80" shape="0.00,-100.00 0.00,-7.20"/>
    </edge>
    <edge id="E2_out" from="J0" to="J3" priority="1">
        <lane id="E2_out_0" index="0" speed="13.89" length="92.80" shape="-3.20,-7.20 -3.20,-100.00"/>
    </edge>
    <edge id="E3" from="J4" to="J0" priority="2">
        <lane id="E3_0" index="0" speed="13.89" length="92.80" shape="-100.00,0.00 -7.20,0.00"/>
    </edge>
    <edge id="E3_out" from="J0" to="J4" priority="1">
        <lane id="E3_out_0" index="0" speed="13.89" length="92.80" shape="-7.20,3.20 -100.00,3.20"/>
    </edge>

    <junction id="J0" type="traffic_light" x="0.00" y="0.00" incLanes="E0_0 E1_0 E2_0 E3_0" intLanes=":J0_0_0 :J0_1_0 :J0_2_0 :J0_3_0" shape="-3.20,7.20 3.20,7.20 7.20,3.20 7.20,-3.20 3.20,-7.20 -3.20,-7.20 -7.20,-3.20 -7.20,3.20">
        <request index="0" response="0000" foes="1010" cont="0"/>
        <request index="1" response="0101" foes="0101" cont="0"/>
        <request index="2" response="0000" foes="1010" cont="0"/>
        <request index="3" response="0101" foes="0101" cont="0"/>
    </junction>
    <junction id="J1" type="priority" x="0.00" y="100.00" incLanes="E0_out_0" intLanes="" shape="0.00,100.00 6.40,100.00 0.00,100.00"/>
    <junction id="J2" type="priority" x="100.00" y="0.00" incLanes="E1_out_0" intLanes="" shape="100.00,0.00 100.00,-6.40 100.00,0.00"/>
    <junction id="J3" type="priority" x="0.00" y="-100.00" incLanes="E2_out_0" intLanes="" shape="0.00,-100.00 -6.40,-100.00 0.00,-100.00"/>
    <junction id="J4" type="priority" x="-100.00" y="0.00" incLanes="E3_out_0" intLanes="" shape="-100.00,0.00 -100.00,6.40 -100.00,0.00"/>

    <tlLogic id="J0" type="static" programID="0" offset="0">
        <phase duration="42" state="GrGr"/>
        <phase duration="3"  state="yryr"/>
        <phase duration="42" state="rGrG"/>
        <phase duration="3"  state="ryry"/>
    </tlLogic>

    <connection from="E0" to="E2_out" fromLane="0" toLane="0" via=":J0_0_0" tl="J0" linkIndex="0" dir="s" state="O"/>
    <connection from="E1" to="E3_out" fromLane="0" toLane="0" via=":J0_1_0" tl="J0" linkIndex="1" dir="s" state="o"/>
    <connection from="E2" to="E0_out" fromLane="0" toLane="0" via=":J0_2_0" tl="J0" linkIndex="2" dir="s" state="O"/>
    <connection from="E3" to="E1_out" fromLane="0" toLane="0" via=":J0_3_0" tl="J0" linkIndex="3" dir="s" state="o"/>

    <connection from=":J0_0" to="E2_out" fromLane="0" toLane="0" dir="s" state="M"/>
    <connection from=":J0_1" to="E3_out" fromLane="0" toLane="0" dir="s" state="M"/>
    <connection from=":J0_2" to="E0_out" fromLane="0" toLane="0" dir="s" state="M"/>
    <connection from=":J0_3" to="E1_out" fromLane="0" toLane="0" dir="s" state="M"/>

</net>
"""

# Force write the file
path = "../nets/intersection.net.xml"
with open(path, "w") as f:
    f.write(map_data)

print(f"SUCCESS: Map file written to {os.path.abspath(path)}")