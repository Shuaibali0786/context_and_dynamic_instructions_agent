from agents import Agent, Runner
from my_config.config import config  # Run configuration settings

# 1️⃣ Agent create karna
agent = Agent(
    name="Assistant Agent",
    instructions="You are a helpful assistant agent."  # Static instructions
)

# 2️⃣ User se input lena
prompt = input("Enter your question : ")

# 3️⃣ Runner se agent ko sync mode me run karna
res = Runner.run_sync(
    agent,          # Kaunsa agent run karna hai
    input=prompt,   # User ka question
    run_config=config  # Run configuration (API keys, model settings, etc.)
)

# 4️⃣ Result print karna
print(res.final_output)
