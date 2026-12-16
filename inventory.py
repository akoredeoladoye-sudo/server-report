import csv
import json
from pathlib import Path
def load_servers(file_path: str = "servers.json") -> list[dict] | None:
    path = Path(file_path)
    try:
        with path.open(mode="r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {file_path} was not found.")
        return None


def count_server_statuses(servers: list[dict]) -> tuple[int, int]:
    running = sum(1 for s in servers if s.get("status") == "running")
    stopped = sum(1 for s in servers if s.get("status") == "stopped")
    return running, stopped


def find_missing_owners(servers: list[dict]) -> list[str]:
    missing = []
    for s in servers:
        tags = s.get("tags") or {}
        if not tags.get("owner"):
            missing.append(s["name"])
    return missing


def flag_high_cpu(servers: list[dict], threshold: int = 80) -> list[dict]:
    return [s for s in servers if s.get("cpu", 0) >= threshold]


def save_flagged_report(flagged: list[dict], output_path: str = "report.csv") -> None:
    with Path(output_path).open(mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "env", "status", "cpu"])
        writer.writeheader()
        for s in flagged:
            writer.writerow({
                "name": s["name"],
                "env": s["env"],
                "status": s["status"],
                "cpu": s["cpu"],
            })


def main() -> None:
    servers = load_servers("servers.json")
    if servers is None:
        return

    running, stopped = count_server_statuses(servers)
    missing_owners = find_missing_owners(servers)
    flagged = flag_high_cpu(servers, 80)
    save_flagged_report(flagged, "report.csv")

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing_owners)}")
    print(f"High CPU (80%+): {', '.join(s['name'] for s in flagged)}")
    print("Report saved to report.csv")


if __name__ == "__main__":
    main()
