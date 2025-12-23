import os

# 1. Define the Shapes (Nodes)
nodes_content = """<nodes>
    <node id="J0" x="0.0"   y="0.0" type="traffic_light"/>
    <node id="J1" x="0.0"   y="100.0" type="priority"/>
    <node id="J2" x="100.0" y="0.0"   type="priority"/>
    <node id="J3" x="0.0"   y="-100.0" type="priority"/>
    <node id="J4" x="-100.0" y="0.0"   type="priority"/>
</nodes>"""

# 2. Define the Roads (Edges)
edges_content = """<edges>
    <edge id="E0" from="J1" to="J0" priority="2" numLanes="1" speed="13.89" />
    <edge id="E1" from="J2" to="J0" priority="2" numLanes="1" speed="13.89" />
    <edge id="E2" from="J3" to="J0" priority="2" numLanes="1" speed="13.89" />
    <edge id="E3" from="J4" to="J0" priority="2" numLanes="1" speed="13.89" />
    
    <edge id="E0_out" from="J0" to="J1" priority="1" numLanes="1" speed="13.89" />
    <edge id="E1_out" from="J0" to="J2" priority="1" numLanes="1" speed="13.89" />
    <edge id="E2_out" from="J0" to="J3" priority="1" numLanes="1" speed="13.89" />
    <edge id="E3_out" from="J0" to="J4" priority="1" numLanes="1" speed="13.89" />
</edges>"""

# 3. Write the files to the disk
with open("../nets/nodes.xml", "w") as f:
    f.write(nodes_content)

with open("../nets/edges.xml", "w") as f:
    f.write(edges_content)

# 4. Run the SUMO Tool to build the map automatically
print("Building map...")
os.system("netconvert --node-files ../nets/nodes.xml --edge-files ../nets/edges.xml -o ../nets/intersection.net.xml --tls.set J0")
print("Done! Map is fixed.")