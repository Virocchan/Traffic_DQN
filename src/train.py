import numpy as np
import sumo_rl
import time
from agent import DQNAgent

# 1. Setup the Environment
env = sumo_rl.env(
    net_file='../nets/intersection.net.xml',
    route_file='../nets/traffic.rou.xml',
    use_gui=True,
    num_seconds=100000  # Longer episode time
)

# 2. Setup the AI Brain
# We run reset once just to get the shapes (size of inputs/outputs)
env.reset()
agent_id = 'J0'
action_space = 2  # Red or Green
state_space = env.observation_space(agent_id).shape[0]

agent = DQNAgent(state_dim=state_space, action_dim=action_space)

print("🚦 Starting Simulation Loop...")

# 3. The Infinite Training Loop
episodes = 0
while True:  # Run forever until you press Ctrl+C
    episodes += 1
    print(f"🎬 Starting Episode {episodes}")
    
    env.reset()
    
    for agent_name in env.agent_iter():
        observation, reward, termination, truncation, info = env.last()

        if termination or truncation:
            action = None
        else:
            # The AI decides the action
            action = agent.act(np.array(observation))
            
            # Learn from the experience
            agent.memory.append((observation, action, reward, observation, False))
            agent.replay()

        env.step(action)
        time.sleep(0.1)
env.close()