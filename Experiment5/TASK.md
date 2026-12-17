# Exp 5: Build and tag images for versioning (manual p.6–10)
Given: app.py, requirements.txt. Write the Dockerfile.
```
docker build -t webapp:v1 .
docker images
docker tag webapp:v1 webapp:v2
docker tag webapp:v1 webapp:latest
docker images                         # v1, v2, latest: same IMAGE ID
```
