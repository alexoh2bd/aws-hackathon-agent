from daytona import Daytona, DaytonaConfig

# Define the configuration
config = DaytonaConfig(api_key="DAYTONA_API_KEYY")

# Initialize the Daytona client
day = Daytona(config)

# Create the Sandbox instance
sandbox = day.create()

# Run the code securely inside the Sandbox
response = sandbox.process.code_run('print("Hello World from code!")')
if response.exit_code != 0:
  print(f"Error: {response.exit_code} {response.result}")
else:
    print(response.result)