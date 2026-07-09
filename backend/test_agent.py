from agents.hcp_agent import hcp_agent

response = hcp_agent.invoke(
    {
        "user_input": "Hello"
    }
)

print(response)