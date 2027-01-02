"""Foundation work planning; no external execution."""
SERVICES = ["requirements analysis","software integration","software delivery"]

def plan_work(client: str, objective: str) -> list[dict]:
    if not isinstance(client, str) or not client.strip() or not isinstance(objective, str) or not objective.strip():
        raise ValueError("Client and objective are required")
    return [{"client": client.strip(), "objective": objective.strip(), "service": service, "status": "proposed"} for service in SERVICES]
