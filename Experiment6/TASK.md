# Exp 6: Flask + PostgreSQL with Docker Compose (manual p.11–16)
Given: app.py, requirements.txt, docker-compose.yml. Write only the Dockerfile.
```
docker compose up -d                  # Image Built, Network, Volume, postgres-db Healthy, flask-web Started
docker compose ps                     # both up, db (healthy)
curl http://localhost:5000            # Student Management System
```
Browser: localhost:5000 → add name + department → Add Student → View Students.
```
docker compose logs
docker compose down                   # cleanup (add -v to also delete the data volume)
```
