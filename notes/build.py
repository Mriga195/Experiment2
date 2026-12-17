#!/usr/bin/env python3
"""Build DevOps-Lab-Exp1-7.pdf: HTML -> Chrome headless print-to-PDF."""
import html, pathlib, subprocess

HERE = pathlib.Path(__file__).parent
OUT_HTML = HERE / "devops-notes.html"
OUT_PDF = HERE / "DevOps-Lab-Exp1-7.pdf"


def dot(src):
    svg = subprocess.run(["dot", "-Tsvg"], input=src, capture_output=True, text=True, check=True).stdout
    return svg[svg.index("<svg"):]


def code(text, title=None):
    t = f'<div class="ct">{html.escape(title)}</div>' if title else ""
    return f'<div class="blk">{t}<pre>{html.escape(text.strip())}</pre></div>'


PIPE = dot("""digraph G { rankdir=LR; node[shape=box style="rounded,filled" fillcolor="#f3f3f3" fontname="Helvetica" fontsize=11]; edge[fontname="Helvetica" fontsize=9];
code[label="Your code\\n(Git, exp 1)"]; gh[label="GitHub\\n(exp 2)"]; ci[label="GitHub Actions\\nlint + test (exp 3)"];
img[label="Docker image\\n(exp 4, 5)"]; run[label="Containers\\nweb + db (exp 6)"];
code->gh[label="git push"]; gh->ci[label="every push"]; ci->img[label="exp 7: build\\non push"]; img->run[label="docker run /\\ncompose up"]; }""")

COMPOSE_FLOW = dot("""digraph G { rankdir=LR; node[shape=box style="rounded,filled" fillcolor="#f3f3f3" fontname="Helvetica" fontsize=11]; edge[fontname="Helvetica" fontsize=9];
you[label="Your laptop\\ncurl localhost:5000" shape=plaintext fillcolor=white style=""];
subgraph cluster_n { label="compose network" fontname="Helvetica" fontsize=10 style=dashed;
web[label="flask-web\\n(Flask app, port 5000)"]; db[label="postgres-db\\n(Postgres 16, port 5432)"]; }
vol[label="volume\\npostgres_data" shape=cylinder];
you->web[label="5000:5000"]; web->db[label="DB_HOST: db"]; db->vol[label="/var/lib/postgresql/data"]; }""")

S = []  # sections (each a page)

S.append(f"""
<h1>DevOps &amp; Automation Lab (CS241513), Exp 1–7</h1>
<p class="sub">Explanation + full code for every experiment. Folder: <code>~/Documents/College/Sem-5/DevOps-Lab/</code></p>
<h2>The big picture</h2>
<p>Imagine 4 friends building one web app. Each experiment fixes one problem they hit:</p>
<table>
<tr><th>Problem</th><th>Fix</th><th>Exp</th></tr>
<tr><td>"Who changed what? I overwrote your code!"</td><td><b>Git</b>: every change is a commit; branches let people work apart and merge later</td><td>1</td></tr>
<tr><td>"How do we share the code?"</td><td><b>GitHub</b> (+ <code>gh</code> CLI): one online copy everyone pushes to and pulls from</td><td>2</td></tr>
<tr><td>"Someone pushed broken code and nobody noticed."</td><td><b>GitHub Actions</b>: GitHub's computer runs lint + tests on every push = <b>CI</b></td><td>3</td></tr>
<tr><td>"It works on my laptop but not on yours."</td><td><b>Docker</b>: pack the app + everything it needs into one image</td><td>4, 5</td></tr>
<tr><td>"The app also needs a database."</td><td><b>Docker Compose</b>: start web + Postgres together from one file</td><td>6</td></tr>
<tr><td>"Building the image by hand is boring."</td><td><b>Build on push</b>: Actions builds the Docker image on every push</td><td>7</td></tr>
</table>
<p><b>code → share → auto-check → package → auto-package.</b></p>
<div class="fig">{PIPE}</div>
<h2>Docker in one table</h2>
<table>
<tr><th></th><th>What it is</th><th>Like</th></tr>
<tr><td><b>Dockerfile</b></td><td>Instructions for packing the box</td><td>a recipe</td></tr>
<tr><td><b>Image</b></td><td>The packed box: read-only, doesn't run by itself</td><td>an installer / a cooked dish in the fridge</td></tr>
<tr><td><b>Container</b></td><td>A running copy of an image (one image → many containers)</td><td>the program while it's open</td></tr>
<tr><td><b>Tag</b></td><td>Version label on an image: <code>webapp:v1</code></td><td>a version number</td></tr>
<tr><td><b>Compose</b></td><td>One YAML file that starts several containers together</td><td>a script for many <code>docker run</code>s</td></tr>
</table>
<p class="note">Exp 4–7 follow the teacher's manual (<code>~/Downloads/DevOps 4,5,6,7.pdf</code>): <b>Python Flask, port 5000, nano</b>. In all four you write the same 7-line Python Dockerfile; the compose file (Exp 6) and the workflow (Exp 7) are given. Exp 1–3 follow <code>~/Downloads/DevOps Lab Manual Experiments 1, 2 and 3.pdf</code> (Git Flow branches, <code>gh</code>, flake8 + pytest).</p>
""")

S.append("<h1>Exp 1: Branching and merge strategy</h1>"
"<p class='sub'>Teacher's manual: <code>~/Downloads/DevOps Lab Manual Experiments 1, 2 and 3.pdf</code>. Practice folder: <code>Experiment1</code>.</p>"
"<p><b>Question:</b> initialize a repo and make a first commit, create the <code>develop</code> and <code>feature/login</code> branches, commit in the feature branch and merge it into develop and then main, then show the branches and the commit graph.</p>"
"<p>Git records every change as a <b>commit</b>. A <b>branch</b> is a separate line of work. The strategy is a simplified <b>Git Flow</b>: work happens on <code>feature/*</code>, finished features go into <code>develop</code>, and only a release goes into <code>main</code>. "
"Flow: <b>feature → develop → main</b>.</p>"
"<table><tr><th>Branch</th><th>Purpose</th></tr>"
"<tr><td><code>main</code></td><td>Stable, production-ready code</td></tr>"
"<tr><td><code>develop</code></td><td>Collects the finished features</td></tr>"
"<tr><td><code>feature/*</code></td><td>One new feature</td></tr>"
"<tr><td><code>release/*</code>, <code>hotfix/*</code></td><td>Preparing a release / urgent production fix</td></tr></table>"
+ code("""
mkdir Experiment1
cd Experiment1
git config --global user.name "YOUR_GITHUB_USERNAME"
git config --global user.email "YOUR_GITHUB_EMAIL"
git config --global init.defaultBranch main      # optional: git init starts on main
git init
echo "# Experiment 1" > README.md
git add .
git commit -m "Initial commit"
git branch -M main
""", "Steps 2–4: setup + first commit")
+ code("""
git checkout -b develop
git checkout -b feature/login
echo "print('Login module')" > login.py
git add login.py
git commit -m "Add login module"
""", "Steps 5–6: develop, then feature/login from it")
+ code("""
git checkout develop
git merge --no-ff feature/login -m "Merge feature/login into develop"
git checkout main
git merge --no-ff develop -m "Release v1.0"
git tag -a v1.0 -m "Version 1.0"
""", "Steps 7–8: feature → develop → main, then tag")
+ code("""
# GitHub: new repo Experiment1, do NOT tick "Add a README"
git remote add origin https://github.com/USERNAME/Experiment1.git
git push -u origin main develop feature/login
git push origin v1.0                 # tags are not pushed with branches
git branch -a
git log --oneline --graph --all
""", "Steps 9–10: push + verify")
+ "<ul><li><b>--no-ff</b> (no fast-forward): always make a merge commit, so the graph shows where the feature joined.</li>"
"<li><b>git tag -a v1.0 -m ...</b>: a permanent label on the release commit. <code>-a</code> = annotated (stores your name, the date and the message). A branch moves with new commits; a tag never moves.</li>"
"<li><b>Merge conflict</b> (two branches changed the same line): edit the file, delete the <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; ======= &gt;&gt;&gt;&gt;&gt;&gt;&gt;</code> lines, then <code>git add</code> + <code>git commit</code>.</li>"
"<li>GitHub asks for a <b>personal access token</b>, not your password, over HTTPS.</li></ul>"
+ code("""
*   1777e37 (HEAD -> main, tag: v1.0, origin/main) Release v1.0
|\\
| * ed65fb8 (origin/develop, develop) Merge feature/login into develop
|/|
| * 8c83fc3 (origin/feature/login, feature/login) Add login module
|/
* 3500e71 Initial commit
""", "Expected: git log --oneline --graph --all"))

S.append("<h1>Exp 2: GitHub CLI and VS Code</h1>"
"<p class='sub'>Practice folder: <code>Experiment2</code>.</p>"
"<p><b>Question:</b> authenticate GitHub CLI and show the status, create a repo with <code>gh</code>, create a branch, push a change and open a pull request, then merge it.</p>"
"<p><code>git</code> does version control; <code>gh</code> does GitHub things (repos, pull requests, issues) from the terminal. "
"A <b>pull request (PR)</b> = \"please merge my branch into main\": the team reviews it before it reaches main. "
"Workflow: <b>Clone → Branch → Edit → Commit → Push → Pull Request → Merge</b>.</p>"
+ code("""
sudo apt update
sudo apt install gh -y
gh --version
gh auth login                        # GitHub.com -> HTTPS -> Login with a web browser
gh auth status                       # enter the one-time code in the browser first
""", "Steps 2–3: install + log in")
+ "<p><b>Steps 4–6, VS Code:</b> install it from code.visualstudio.com; add the extensions <b>Remote - SSH</b>, <b>GitHub Pull Requests</b>, <b>Python</b>, <b>Docker</b>; then <code>Ctrl+Shift+P</code> → <i>Remote-SSH: Connect to Host</i> → <code>ssh username@server-ip</code>. Remote - SSH lets you edit and run files on the server from VS Code.</p>"
+ code("""
mkdir Experiment2
cd Experiment2
git init -b main                     # -b main: start on main, not master
echo "# Experiment 2" > README.md
git add .
git commit -m "Initial commit"
gh repo create Experiment2 --public --source=. --remote=origin --push
""", "Step 7: project + GitHub repo in one command")
+ code("""
git checkout -b feature/update-readme
echo "Configured GitHub CLI and VS Code" >> README.md
git commit -am "Update README"       # -a = add changed tracked files
git push -u origin feature/update-readme
gh pr create --base main --title "Update README" --body "Adds setup note"
gh pr list
gh pr merge --merge
""", "Steps 8–9: branch → push → PR → merge")
+ "<ul><li><code>--source=.</code> = this folder, <code>--remote=origin</code> = name the link origin, <code>--push</code> = upload now.</li>"
"<li><code>gh pr merge</code> with no number merges the PR of the branch you are on.</li>"
"<li>If the repo started on <code>master</code>, <code>--base main</code> fails: there is no main on GitHub.</li></ul>"
"<p class='exp'><b>Expected:</b> <code>gh auth status</code> says <i>Logged in to github.com</i>; <code>gh repo create</code> prints the repo URL; <code>gh pr list</code> shows PR #1; after the merge, GitHub's README has the new line.</p>")

S.append("<h1>Exp 3: GitHub Actions (lint + test)</h1>"
"<p class='sub'>Practice folder: <code>Experiment3</code>.</p>"
"<p><b>Question:</b> given <code>app.py</code>, <code>test_app.py</code> and <code>requirements.txt</code>, write a GitHub Actions workflow to lint and test the app, push it, check the run, then add an error, push again and watch the run fail.</p>"
"<p>A <b>workflow</b> is a YAML file in <code>.github/workflows/</code>. An <b>event</b> (push, pull request) starts it; it has <b>jobs</b>; each job runs on a <b>runner</b> (GitHub's fresh Ubuntu machine) and is a list of <b>steps</b>. "
"<b>Linting</b> = checking code for errors and style without running it (<b>flake8</b>); <b>unit testing</b> = checking each function gives the right answer (<b>pytest</b>). "
"<code>uses:</code> = a ready-made action, <code>run:</code> = a shell command.</p>"
+ "<div class='two'><div>" + code("""
name: Python Lint and Test

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Lint with flake8
        run: flake8 .

      - name: Test with pytest
        run: python -m pytest -v
""", ".github/workflows/ci.yml (you write this)") + "</div><div>"
+ code("""
def add(a, b):
    return a + b
""", "app.py (given)")
+ code("""
from app import add


def test_add():
    assert add(2, 3) == 5
""", "test_app.py (given)")
+ code("""
flake8
pytest
""", "requirements.txt (given)") + "</div></div>"
+ code("""
mkdir -p Experiment3/.github/workflows
cd Experiment3
nano app.py ; nano test_app.py ; nano requirements.txt
nano .github/workflows/ci.yml
git init -b main
git add .
git commit -m "Add lint and test workflow"
# GitHub: new empty repo Experiment3
git remote add origin https://github.com/USERNAME/Experiment3.git
git push -u origin main
# Actions tab: every step green ✓
""", "Steps 2–8")
+ "<ul><li><b>Make it fail (task 4):</b> change <code>== 5</code> to <code>== 6</code> → commit → push → red ✗ (later steps are skipped). Put it back → push → ✓.</li>"
"<li>flake8 also fails on style: keep <b>2 blank lines</b> before <code>def test_add</code>, 4-space indents, no tabs.</li>"
"<li>Pushing a workflow file needs a token with the <b>workflow</b> permission.</li>"
"<li><b>Node.js version:</b> <code>uses: actions/setup-node@v4</code> with <code>node-version: \"22\"</code>, then <code>run: npm ci</code>, <code>npm run lint</code>, <code>npm test</code>.</li></ul>")

DOCKERFILE = """
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
"""

S.append("<h1>Exp 4: Dockerfile (containerize a Flask web app)</h1>"
"<p class='sub'>Teacher's manual: <code>~/Downloads/DevOps 4,5,6,7.pdf</code>. Practice folder: <code>Experiment4</code>.</p>"
"<p><b>Question:</b> given a Flask app (<code>app.py</code>) and its library list (<code>requirements.txt</code>), write a Dockerfile, build the image, run the container, and show the image and container details.</p>"
"<p>The <b>Dockerfile</b> packs Python, Flask and your code into an <b>image</b>; <code>docker run</code> starts it as a <b>container</b>, which behaves the same on any machine with Docker. "
"<b>The same Dockerfile is the first part of every question in Exp 4, 5, 6 and 7, so learn it by heart.</b></p>"
+ code("""
FROM python:3.12-slim                                # small Linux with Python installed
WORKDIR /app                                         # make /app and cd into it
COPY requirements.txt .                              # copy only the library list first
RUN pip install --no-cache-dir -r requirements.txt   # install Flask - runs at BUILD time
COPY app.py .                                        # now copy your code
EXPOSE 5000                                          # the app listens on port 5000
CMD ["python", "app.py"]                             # what runs when the container STARTS
""", "Dockerfile, line by line (write it without the comments)")
+ code("""
nano Dockerfile                      # type it, Ctrl+O Enter (save), Ctrl+X (exit)
ls                                   # app.py  Dockerfile  requirements.txt
docker build -t webapp-image .       # . = use the files in this folder
docker images                        # image details
docker run -d -p 5000:5000 --name webapp-container webapp-image
docker ps                            # container details
curl http://localhost:5000
docker rm -f webapp-container        # cleanup
""", "Lab steps (manual steps 2–9)")
+ "<ul><li><b>RUN vs CMD:</b> RUN happens while building (install); CMD happens when the container starts (run the app).</li>"
"<li><b>Why requirements.txt before app.py?</b> Docker caches each step. Change only <code>app.py</code> → it reuses the cached <code>pip install</code> and rebuilds in about a second.</li>"
"<li><b>--no-cache-dir</b>: pip doesn't keep its download cache inside the image, so the image is smaller. Write it in full.</li>"
"<li><b>-d</b> = run in the background, <b>-p HOST:CONTAINER</b> = connect laptop port 5000 to container port 5000, <b>--name</b> = name the container.</li>"
"<li>No tag given → Docker adds <code>:latest</code> (<code>webapp-image:latest</code>).</li></ul>"
"<p class='exp'><b>Expected:</b> <code>docker ps</code> shows <code>webapp-container</code> Up with <code>0.0.0.0:5000-&gt;5000/tcp</code>; <code>curl</code> prints the app's reply.</p>")

S.append("<h1>Exp 5: Build and tag images for versioning</h1>"
"<p class='sub'>Practice folder: <code>Experiment5</code>.</p>"
"<p><b>Question:</b> write the Dockerfile, build the image as <code>webapp:v1</code>, add the tags <code>webapp:v2</code> and <code>webapp:latest</code>, and show all images.</p>"
"<p>A <b>tag</b> is a label on an image, written <code>image-name:tag</code>. Tags tell versions apart (<code>webapp:v1</code>, <code>webapp:v2</code>). "
"<code>latest</code> is the conventional tag for the default or newest image. <code>docker tag</code> does <b>not</b> build anything: it sticks another label on the same image.</p>"
+ code(DOCKERFILE, "Dockerfile (same as Exp 4)")
+ code("""
docker build -t webapp:v1 .          # first version
docker images
docker tag webapp:v1 webapp:v2       # second tag
docker tag webapp:v1 webapp:latest   # latest tag
docker images                        # v1, v2, latest
docker rmi webapp:v1 webapp:v2 webapp:latest   # cleanup
""", "Lab steps (manual steps 5–9)")
+ "<p class='note'>Why versioning matters: you can identify, track and deploy a specific version, and <b>roll back</b> to an older one when a new release breaks (stop the container, then run the old tag).</p>"
"<p class='exp'><b>Expected:</b> <code>docker images</code> lists <code>webapp v1</code>, <code>webapp v2</code>, <code>webapp latest</code> with the <b>same IMAGE ID</b>: one image, three labels.</p>")

S.append(f"<h1>Exp 6: Docker Compose (Flask app + PostgreSQL)</h1>"
"<p class='sub'>Practice folder: <code>Experiment6</code>. Dockerfile: the same 7 lines as Exp 4.</p>"
"<p><b>Question:</b> given <code>app.py</code> (a Student Management System), <code>requirements.txt</code> and <code>docker-compose.yml</code>, write the Dockerfile, start both containers with Compose, and check their status. <b>The compose file is given; you only write the Dockerfile.</b></p>"
"<p>Compose starts several containers from one YAML file, on a shared network. On that network <b>the service name is the hostname</b>, so Flask reaches Postgres at <code>db</code>. "
"A <b>healthcheck</b> makes the web container wait until Postgres is ready, and a <b>volume</b> keeps the student records when containers are removed.</p>"
f"<div class='fig'>{COMPOSE_FLOW}</div>"
+ "<div class='two'><div>" + code("""
services:
  db:
    image: postgres:16
    container_name: postgres-db
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: studentdb
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d studentdb"]
      interval: 5s
      timeout: 5s
      retries: 5

  web:
    build: .
    container_name: flask-web
    ports:
      - "5000:5000"
    environment:
      DB_HOST: db
      DB_NAME: studentdb
      DB_USER: postgres
      DB_PASSWORD: postgres
    depends_on:
      db:
        condition: service_healthy

volumes:
  postgres_data:
""", "docker-compose.yml (given; read it, don't memorise it)") + "</div><div>"
+ code("""
ls
docker compose up -d     # build + start both
docker compose ps        # db (healthy)
curl http://localhost:5000
# browser: Add Student
#   → View Students
docker compose logs
docker compose down      # -v also
                         # deletes data
""", "Lab steps (manual steps 4–10)")
+ code("""
[+] up 5/5
 ✔ Image experiment6-web            Built
 ✔ Network experiment6_default      Created
 ✔ Volume experiment6_postgres_data Created
 ✔ Container postgres-db            Healthy
 ✔ Container flask-web              Started
""", "Expected output of docker compose up -d") + "</div></div>"
+ "<ul><li><b>depends_on + service_healthy:</b> in <code>compose ps</code>, postgres-db has been up a few seconds longer than flask-web: Compose waited for the healthcheck.</li>"
"<li><b>Add Student:</b> Flask runs an SQL INSERT into Postgres; <b>View Students</b> runs a SELECT.</li>"
"<li><b>up -d vs down:</b> up creates and starts the services in the background; down stops and removes the containers and network (the volume stays unless you add <code>-v</code>).</li></ul>")

S.append("<h1>Exp 7: Build on push (GitHub Actions)</h1>"
"<p class='sub'>Practice folder: <code>Experiment7</code>. Dockerfile: the same 7 lines as Exp 4.</p>"
"<p><b>Question:</b> given <code>app.py</code>, <code>requirements.txt</code> and a workflow file <code>build.yml</code>, write the Dockerfile, make a Git repo, push it to GitHub, check that the workflow built the image, then change the app and push again to see the workflow start by itself.</p>"
"<p>In Exp 4 you typed <code>docker build</code>. Here <b>GitHub does it</b> on every push to <code>main</code>: it starts a fresh Ubuntu machine (a <b>runner</b>), downloads your code and builds the image. That is <b>CI</b>: every change is built automatically, so errors show up early.</p>"
+ code("""
name: Build on Push

on:
  push:
    branches: [main]            # the trigger: only pushes to main

jobs:
  build:
    runs-on: ubuntu-latest      # GitHub's fresh Ubuntu machine
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Build Docker image
        run: docker build -t flask-app:${{ github.sha }} .
""", ".github/workflows/build.yml (given; it must be inside .github/workflows/)")
+ code("""
git config --global user.name "YOUR_GITHUB_USERNAME"
git config --global user.email "YOUR_GITHUB_EMAIL"
git init
git add .
git commit -m "Initial commit"
# github.com → New repository → name Experiment7 → do NOT tick "Add a README"
git remote add origin https://github.com/USERNAME/Experiment7.git
git branch -M main
git push -u origin main
# GitHub → Actions tab → "Build on Push" run → green ✓
""", "Lab steps (manual steps 4–14)")
+ code("""
nano app.py                          # change v1 to v2
git add .
git commit -m "Update app to v2"
git push                             # -u remembered the link
# Actions tab: a second run starts by itself
""", "Change and push again (task 5)")
+ "<ul><li><b>init</b> = start tracking the folder, <b>add .</b> = pick all files, <b>commit</b> = save a snapshot, <b>remote add origin</b> = save the GitHub address as <code>origin</code>, <b>push -u</b> = upload and remember the link.</li>"
"<li><b>main, not master:</b> <code>git branch -M master</code> by mistake → the push goes to master and <b>no workflow runs</b>, because the trigger is <code>branches: [main]</code>.</li>"
"<li>Ticking <i>Add a README</i> on GitHub makes the first push fail (the GitHub repo has a commit your laptop doesn't).</li>"
"<li><code>${{ github.sha }}</code> is the commit ID, so every build gets a unique tag.</li></ul>"
"<p class='exp'><b>Expected:</b> Actions tab shows one green <i>Build on Push</i> run per push to main.</p>")

S.append("<h1>nano (the lab editor) + common slips</h1>"
"<table><tr><th>Keys</th><th>What it does</th></tr>"
+ "".join(f"<tr><td><code>{html.escape(k)}</code></td><td>{v}</td></tr>" for k, v in [
    ("nano Dockerfile", "open (or create) the file; just start typing"),
    ("Ctrl+O, Enter", "save"),
    ("Ctrl+X", "exit (asks Y/N if unsaved)"),
    ("Ctrl+K", "cut the whole line"),
    ("Ctrl+U", "paste the cut line"),
    ("Ctrl+W", "search"),
    ("Alt+U", "undo"),
    ("Ctrl+_", "go to line number"),
])
+ "</table>"
"<h2>Slips made in practice</h2>"
"<ul><li><b>Wrong folder:</b> check the folder name in the prompt (or <code>pwd</code>) before <code>nano</code> and <code>docker build</code>. Building Exp 5 inside Experiment6 gave a different image.</li>"
"<li><b><code>git branch -M main</code></b>, not master, or the workflow never runs.</li>"
"<li><b><code>--no-cache-dir</code></b> in full.</li>"
"<li><b>Name or port already in use</b> on <code>docker run</code>: run <code>docker ps -a</code>, then <code>docker rm -f &lt;old container&gt;</code>.</li>"
"<li>Remove an image: <code>docker rmi webapp:v1</code> (add <code>-f</code> if a container uses it).</li></ul>"
"<h2>YAML indent levels (Exp 3)</h2>"
+ code("""
jobs:                  # 0
  lint-and-test:       # 2
    runs-on: ubuntu-latest   # 4
    steps:             # 4
      - name: Checkout # 6
        uses: actions/checkout@v4   # 8
""")
+ "<p class='note'>YAML forbids tabs: indent with spaces only. Before the lab: <code>docker pull python:3.12-slim</code> and <code>docker pull postgres:16</code> so slow Wi-Fi doesn't hold you up. If <code>curl</code> prints nothing, wait 3 s and retry.</p>")

CSS = """
@page { size: A4; margin: 14mm 15mm; }
body { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 10.2pt; line-height: 1.42; color: #111; }
section { page-break-after: always; }
section:last-child { page-break-after: auto; }
h1 { font-size: 17pt; margin: 0 0 6px; border-bottom: 2px solid #c0392b; padding-bottom: 4px; }
h2 { font-size: 12.5pt; margin: 14px 0 6px; color: #c0392b; }
.sub { color: #555; margin-top: 0; }
pre { font-family: "JetBrains Mono", "DejaVu Sans Mono", monospace; font-size: 8.3pt; line-height: 1.3;
      background: #f6f6f6; border: 1px solid #ddd; border-left: 3px solid #c0392b; padding: 6px 9px; margin: 2px 0 7px;
      white-space: pre-wrap; page-break-inside: avoid; }
code { font-family: "JetBrains Mono", "DejaVu Sans Mono", monospace; font-size: 8.8pt; background: #f1f1f1; padding: 0 3px; border-radius: 2px; }
pre code { background: none; }
.ct { font-weight: bold; font-size: 9.2pt; margin-top: 8px; color: #333; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 9.6pt; }
th, td { border: 1px solid #ccc; padding: 4px 7px; text-align: left; vertical-align: top; }
th { background: #eee; }

.blk { page-break-inside: avoid; }
.fig { text-align: center; margin: 8px 0; }
.fig svg { max-width: 100%; height: auto; }
.note { background: #fff7e6; border-left: 3px solid #e6a23c; padding: 5px 9px; }
.exp { background: #eef7ee; border-left: 3px solid #3c9a5f; padding: 5px 9px; }
.two { display: flex; gap: 10px; } .two > div { flex: 1; } .two > div:first-child { flex: 1.4; } .two pre { font-size: 7.6pt; white-space: pre; overflow: hidden; }
ul { margin: 4px 0 8px; padding-left: 18px; }
"""

OUT_HTML.write_text(f"<!doctype html><html><head><meta charset='utf-8'><title>DevOps Lab Exp 1-7</title><style>{CSS}</style></head><body>"
                    + "".join(f"<section>{s}</section>" for s in S) + "</body></html>")
subprocess.run(["google-chrome-stable", "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()], check=True, capture_output=True)
print(OUT_PDF)
