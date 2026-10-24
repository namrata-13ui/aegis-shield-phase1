# Isolated lab setup guide (Day 4)

## Prerequisites
Install Docker Desktop and start its engine. Read `05_Lab_and_Samples/LAB_RULES.md` first.

## Start
From the repository root, run:

```powershell
docker compose -f 05_Lab_and_Samples/docker-compose.lab.yml up -d
docker compose -f 05_Lab_and_Samples/docker-compose.lab.yml ps
```

Open `http://127.0.0.1:3000` for OWASP Juice Shop and `http://127.0.0.1:8081` for DVWA. Use the local HTTP addresses shown by the container configuration; do not expose these targets publicly. Follow DVWA's local setup page.

## Verify loopback binding
Run `docker compose -f 05_Lab_and_Samples/docker-compose.lab.yml ps` and inspect the published ports. They must show `127.0.0.1:3000` and `127.0.0.1:8081`, not `0.0.0.0`. On Windows, run `Get-NetTCPConnection -State Listen | Where-Object {$_.LocalPort -in 3000,8081}` and verify the local addresses are `127.0.0.1`. Do not test from a different device unless a supervisor-approved verification method is provided.

## Stop
```powershell
docker compose -f 05_Lab_and_Samples/docker-compose.lab.yml down
```

## Evidence to capture after you run it
- Docker Desktop or terminal showing both containers healthy/running.
- Browser showing Juice Shop at `127.0.0.1:3000`.
- Browser showing DVWA at `127.0.0.1:8081`.
- Port-binding output confirming loopback-only exposure.

**Status:** This guide and loopback-bound configuration are prepared. Runtime screenshots and actual container verification must be captured on your computer.
