from fastapi import FastAPI
import subprocess, json

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/resources/{resource_group}")
def list_resources(resource_group: str):
    # calls Azure CLI to list all resources in the RG
    result = subprocess.run(
        ["az", "resource", "list",
         "--resource-group", resource_group,
         "--output", "json"],
        capture_output=True, text=True
    )
    return json.loads(result.stdout)
