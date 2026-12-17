# Exp 1: Initialize a repo with a professional branching and merge strategy

Work in a new folder: `mkdir ~/git-practice && cd ~/git-practice`

## Do
1. Setup: `git config --global user.name`, `user.email`, `init.defaultBranch main`
2. `git init`, make `README.md`, then `git add` + `git commit`. Run `git status` after each step and read what it says.
3. **Feature branch (fast-forward):**
   `git switch -c feature/login` → add `login.txt` → commit → `git switch main` → `git merge feature/login` → `git branch -d feature/login`
4. **Three-way merge:** make `feature/about`, commit `about.txt` there. Switch to main and commit some other file. Merge → Git makes a merge commit.
5. **Conflict:** on main edit line 1 of README → commit. Make `feature/title`, but branch it from the commit *before* that one (`git switch -c feature/title HEAD~1`), edit the same line differently → commit.
   `git switch main` → `git merge feature/title` → CONFLICT → open README, remove `<<<<<<< ======= >>>>>>>` → `git add README.md` → `git commit`
6. See the history: `git log --oneline --graph --all`
7. Extras: `git stash` / `git stash pop`, then `git revert <id>` (safe undo that makes a new commit).

## Check
- The graph shows the merge commit with two parents.
- `git status` says "working tree clean".

## Viva
- Git vs GitHub? The 3 areas (working dir, staging, repo)?
- Fast-forward vs three-way vs squash vs rebase?
- Branch naming: main, feature/*, fix/*, hotfix/*, release/*
- revert vs reset? (use revert on shared history)
