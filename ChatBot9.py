import gymnasium as gym

env = gym.make("CartPole-v1", render_mode="human")

observation, info = env.reset()

for step in range(100):

    action = env.action_space.sample()

    observation, reward, terminated, truncated, info = env.step(action)

    print("Step:", step)
    print("Reward:", reward)

    if terminated or truncated:
        observation, info = env.reset()

env.close()

# python -m pip uninstall gymnasium -y
# python -m pip install gymnasium==0.29.1
# python -m pip install pygame