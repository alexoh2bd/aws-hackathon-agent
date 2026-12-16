from daytona import Daytona

# Initialize the Daytona client, which reads DAYTONA_API_KEY from the environment
day = Daytona()

# Create the Sandbox instance
sandbox = day.create()

# Run the code securely inside the Sandbox
response = sandbox.process.code_run('print("Hello World from code!")')
if response.exit_code != 0:
  print(f"Error: {response.exit_code} {response.result}")
else:
    print(response.result)