# Exp 4: Dockerfile for a Flask web app (manual p.1–5)
Given: app.py, requirements.txt. Write the Dockerfile (nano Dockerfile, Ctrl+O Enter, Ctrl+X).
```
docker build -t webapp-image .
docker images
docker run -d -p 5000:5000 --name webapp-container webapp-image
docker ps
curl http://localhost:5000
docker rm -f webapp-container        # cleanup
```
