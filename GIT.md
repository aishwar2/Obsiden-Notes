---
title: "The Ultimate Git & GitHub Command Guide"
tags:
  - git
  - github
  - version-control
  - devops
  - cheatsheet
created: 2026-07-08
updated: 2026-07-08
---

# The Ultimate Git & GitHub Command Guide

> [!info] Master Navigation
> - **Central Hub**: [[00_DEVOPS_MASTER_MOC]]
> - **GitHub Collaboration**: [[GIT hub]]
> - **Related Guides**: [[Jenkins]] | [[Linux]] | [[Bash]] | [[Docker]] | [[Terraform]]

A comprehensive, production-grade guide to Git commands, workflow visualization, common troubleshooting strategies, and enterprise GitHub practices.

---

## 🗺️ Core Git Architecture & Workflow

Understanding how Git manages files across different zones is crucial for mastering its commands. The diagram below illustrates the flow of changes between your local environment and the remote repository:

```mermaid
graph LR
    subgraph Local [Local Machine]
        WD["Working Directory<br>(Un-tracked / Modified)"]
        SA["Staging Area<br>(Index)"]
        LR["Local Repository<br>(HEAD Commit)"]
    end
    subgraph Remote [Remote Server]
        RR["Remote Repository<br>(GitHub / GitLab)"]
    end

    WD -- "git add" --> SA
    SA -- "git commit" --> LR
    LR -- "git push" --> RR
    
    RR -- "git fetch" --> LR
    RR -- "git pull (fetch + merge)" --> WD
    
    LR -- "git checkout / git switch" --> WD
    SA -- "git restore / git reset" --> WD
    LR -- "git restore --staged" --> SA
```

---

## 🚀 Phase 1: Installation & Initial Identity Setup

Before running any Git operations, you must install Git and configure your identity signatures.

### 1. Installation
Install Git using your distribution's package manager:

```bash
# On Fedora/RHEL/CentOS:
sudo dnf install git

# On Ubuntu/Debian:
sudo apt update && sudo apt install git
```

### 2. Configuration Settings
Set up your globally shared metadata to configure your commit signature:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --global init.defaultBranch main
git config --global core.editor vim
git config --global color.ui auto
```

### 3. Secure GitHub SSH Authentication
Generate a secure key pair to authenticate commands securely without typing passwords:

1. **Generate SSH Key:**
   ```bash
   ssh-keygen -t ed25519 -C "your.email@example.com"
   ```
2. **Start agent & add key:**
   ```bash
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/id_ed25519
   ```
3. **Copy public key:**
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```
4. **Configure GitHub:** Go to GitHub settings $\to$ **SSH and GPG keys** $\to$ **New SSH Key**, and paste the copied key.
5. **Test SSH connection:**
   ```bash
   ssh -T git@github.com
   ```

---

## 📂 Phase 2: Core Command Reference (1-100)

### 1. Setup & Initialization
Configuring your environment and initializing repositories.

1. **`git config --global user.name "[name]"`** — Sets the author name attached to your commit transactions.
2. **`git config --global user.email "[email]"`** — Sets the author email attached to your commit transactions.
3. **`git config --list`** — Lists all configured Git settings in the current environment.
4. **`git init`** — Initializes a new local Git repository in the current directory.
5. **`git clone [url]`** — Downloads a project and its entire version history from a remote server.
6. **`git config --global core.editor "[editor]"`** — Sets your preferred default text editor for Git (e.g., `nano`, `vim`, `code`).
7. **`git config --global init.defaultBranch [name]`** — Sets the default branch name (usually `main`) for newly initialized repos.
8. **`git config --global color.ui auto`** — Enables helpful colorization of command line output.
9. **`git config --global alias.[alias-name] [command]`** — Creates a custom shortcut for a longer Git command.
10. **`git help [command]`** — Opens the manual page providing detailed documentation for a specific command.

---

### 2. Basic Snapshotting (Stage & Commit)
Tracking changes and recording snapshots of your codebase.

11. **`git status`** — Lists all new, modified, or deleted files that need to be staged or committed.
12. **`git add [file]`** — Stages a specific file in preparation for the next commit.
13. **`git add .`** — Stages all modified and new files in the current directory and its subdirectories.
14. **`git add -p`** — Initiates interactive staging, allowing you to stage chunks of code within files separately.
15. **`git commit -m "[message]"`** — Records staged file snapshots permanently in version history with a descriptive message.
16. **`git commit -a -m "[message]"`** — Automatically stages all modified, tracked files and commits them in one step.
17. **`git commit --amend`** — Replaces the last commit with a new one, combining staged changes or altering the message.
18. **`git commit --amend --no-edit`** — Adds newly staged changes to the last commit without changing its commit message.
19. **`git rm [file]`** — Deletes the file from the working directory and stages the deletion.
20. **`git rm --cached [file]`** — Removes the file from version control (stops tracking it) but keeps it locally on your drive.
21. **`git mv [file-orig] [file-renamed]`** — Renames a file and stages it for commit.
22. **`git restore [file]`** — Discards uncommitted changes in the working directory, reverting to the last committed state.
23. **`git restore --staged [file]`** — Unstages a file, moving it back to the working directory while keeping your modifications.
24. **`git reset [file]`** — Unstages the file (similar to `restore --staged`), preserving its contents.
25. **`git clean -fd`** — Forcefully removes untracked files and directories from your working tree.

---

### 3. Inspection & Comparison
Examining history, analyzing changes, and tracking down origins.

56. **`git log`** — Displays the chronological commit history for the current branch.
57. **`git log --oneline`** — Condenses the commit history to one line per commit (hash and message).
58. **`git log --graph`** — Displays a text-based, tree-like graph of the commit history and branch merges.
59. **`git log -n [count]`** — Limits the log output to the last `[count]` number of commits.
60. **`git log --author="[name]"`** — Filters the commit history to only show commits made by a specific author.
61. **`git log [file]`** — Shows the complete commit history for a specific file.
62. **`git log -S"[string]"`** — Searches for commits that added or removed a specific string of text (the pickaxe).
63. **`git diff`** — Shows exact line-by-line changes in your working directory that are not yet staged.
64. **`git diff --staged`** — Shows line-by-line differences between your staged changes and the last commit.
65. **`git diff [branch1]..[branch2]`** — Shows the differences between the tips of two different branches.
66. **`git diff [commit1]..[commit2]`** — Compares the changes between two specific commit hashes.
67. **`git show [commit]`** — Outputs the metadata (author, date, message) and exact changes of a specific commit.
68. **`git blame [file]`** — Annotates each line of a file, showing the commit hash and author who last modified it.
69. **`git grep "[pattern]"`** — Searches tracked files in the working tree for a specified string or regular expression.
70. **`git reflog`** — Displays a log of all branch updates and HEAD movements, useful for recovering "lost" commits.

---

### 4. Branching & Merging
Working with parallel development lines and combining histories.

```mermaid
graph TD
    subgraph "Git Merge (Preserves History)"
        m1((A)) --> m2((B))
        m2 --> m3((C))
        m2 --> f1((D))
        f1 --> f2((E))
        m3 --> m_merge{Merge Commit}
        f2 --> m_merge
    end
    subgraph "Git Rebase (Linear History)"
        r1((A)) --> r2((B))
        r2 --> r3((C))
        r3 --> rf1((D'))
        rf1 --> rf2((E'))
    end
```

26. **`git branch`** — Lists all local branches in the current repository. The active branch has an asterisk (*).
27. **`git branch -a`** — Lists all branches, both local and remote-tracking.
28. **`git branch [branch-name]`** — Creates a new branch but keeps you on the current one.
29. **`git branch -d [branch-name]`** — Safely deletes a branch (fails if it contains unmerged changes).
30. **`git branch -D [branch-name]`** — Forcefully deletes the specified branch, ignoring any unmerged changes.
31. **`git branch -m [new-branch-name]`** — Renames the current branch.
32. **`git checkout [branch-name]`** — Switches your working directory to the specified branch.
33. **`git checkout -b [branch-name]`** — Creates a new branch and immediately switches to it.
34. **`git checkout -`** — A quick shortcut to switch back to the previous branch you were on.
35. **`git switch [branch-name]`** — Switches to the specified branch (a modern, clearer alternative to checkout).
36. **`git switch -c [branch-name]`** — Creates and switches to a new branch (modern alternative to `checkout -b`).
37. **`git merge [branch-name]`** — Combines the specified branch’s history into your current active branch.
38. **`git merge --no-ff [branch-name]`** — Forces the creation of a merge commit even if a fast-forward merge is possible.
39. **`git merge --abort`** — Stops a merge operation in progress (usually due to conflicts) and restores the pre-merge state.
40. **`git rebase [branch-name]`** — Rewrites history by moving the base of your current branch to the tip of the target branch.

---

### 5. Sharing & Updating (Remote Repositories)
Collaborating with remote servers and syncing work.

41. **`git remote`** — Lists the short names of all configured remote repositories.
42. **`git remote -v`** — Shows the read and write URLs associated with each remote repository.
43. **`git remote add [name] [url]`** — Connects your local repository to a new remote server.
44. **`git remote remove [name]`** — Disconnects a remote repository configuration.
45. **`git remote rename [old] [new]`** — Renames an existing remote connection.
46. **`git remote show [name]`** — Displays detailed configuration and branch information about a specific remote.
47. **`git fetch [remote]`** — Downloads history/changes from the remote server without integrating them into working files.
48. **`git fetch --prune`** — Fetches updates and deletes local tracking branches that have been removed on the remote.
49. **`git pull`** — Fetches changes from the remote server and instantly merges them into your current working branch.
50. **`git pull --rebase`** — Fetches remote changes and rebases your local commits on top (prevents merge commits).
51. **`git push [remote] [branch]`** — Uploads your local branch commits to the specified remote repository.
52. **`git push -u [remote] [branch]`** — Pushes your branch and sets it as the default upstream tracking branch.
53. **`git push --force`** — Forces the push, overwriting the remote branch (use with extreme caution!).
54. **`git push --force-with-lease`** — A safer force push; fails if the remote has commits you haven't locally fetched.
55. **`git push --tags`** — Pushes all local tags to the remote repository.

---

### 6. Stashing (Temporary Storage)
Saving dirty work directories without committing.

71. **`git stash`** — Temporarily shelves (stashes) all modified tracked files, giving you a clean working directory.
72. **`git stash save "[message]"`** — Stashes changes with a custom message for easier identification.
73. **`git stash list`** — Lists all currently saved stashes.
74. **`git stash pop`** — Restores the most recently stashed files and removes them from the stash list.
75. **`git stash apply`** — Restores the most recently stashed files but keeps them in the stash list.
76. **`git stash drop`** — Permanently discards the most recently stashed changeset.
77. **`git stash clear`** — Completely empties the stash list, removing all saved changes.
78. **`git stash show`** — Summarizes the changes recorded in the most recent stash.

---

### 7. Tagging
Creating reference markers for specific points in history (typically releases).

79. **`git tag`** — Lists all existing tags in the repository.
80. **`git tag [tag-name]`** — Creates a lightweight tag at the current commit.
81. **`git tag -a [tag-name] -m "[message]"`** — Creates an annotated tag containing creator metadata and message.
82. **`git tag -d [tag-name]`** — Deletes a specific tag from your local repository.
83. **`git push origin --delete [tag-name]`** — Deletes a specific tag from the remote repository.
84. **`git show [tag-name]`** — Displays the tag metadata and the commit it points to.

---

### 8. Advanced Actions (Rebase, Cherry-pick, Undo)
Rewriting history, porting individual commits, and recovering from errors.

85. **`git rebase -i [commit]`** — Starts interactive rebase, allowing you to squash, edit, drop, or reorder commits.
86. **`git rebase --continue`** — Resumes the rebase process after manually resolving merge conflicts.
87. **`git rebase --abort`** — Cancels the current rebase operation and returns the branch to its previous state.
88. **`git cherry-pick [commit]`** — Takes the changes from a specific commit on another branch and applies them to current branch.
89. **`git cherry-pick --continue`** — Resumes a cherry-pick operation after resolving conflicts.
90. **`git revert [commit]`** — Creates a *new* commit that perfectly undoes the changes of a previous commit.
91. **`git reset --soft [commit]`** — Moves HEAD back, but keeps all changes staged in the index.
92. **`git reset --mixed [commit]`** — (Default) Moves HEAD back, unstages changes, but keeps files modified in the working tree.
93. **`git reset --hard [commit]`** — Moves HEAD back and discards all local changes, staged or unstaged (irreversible!).

---

### 9. Debugging & Administration
Surgical bug hunting and repository maintenance.

94. **`git bisect start`** — Initializes a binary search session to find the specific commit that introduced a bug.
95. **`git bisect bad`** — Marks the current commit as containing the bug.
96. **`git bisect good [commit]`** — Tells bisect that a specific older commit is known to be bug-free.
97. **`git bisect reset`** — Ends the bisect session and returns you to the branch you were on before you started.
98. **`git archive --format=zip HEAD > archive.zip`** — Bundles the current state of the repository into a clean zip file.
99. **`git gc`** — (Garbage Collection) Cleans up unnecessary internal files and optimizes the local repository.
100. **`git fsck`** — (File System Check) Verifies the validity and connectivity of all objects in the Git file system.

---

## 🛠️ Phase 3: Common Troubleshooting Scenarios (1-12)

### **1. "I messed up my last commit (forgot a file or made a typo in the message)."**
> [!TIP]
> You do not need to create a new commit. Amend the existing one instead.
* **To change the message:**
  ```bash
  git commit --amend -m "Your new, correct message"
  ```
* **To add a forgotten file:**
  ```bash
  git add [forgotten-file]
  git commit --amend --no-edit
  ```
> [!WARNING]
> Only amend commits that have **not** been pushed to a shared remote branch!

---

### **2. "I committed to `main`, but I meant to commit to a new branch."**
> [!IMPORTANT]
> Move your commits to a new branch and rewind `main` back to its original state.
1. **Create a new branch with your current state:**
   ```bash
   git branch new-feature-branch
   ```
2. **Rewind main by one commit:**
   ```bash
   git reset --hard HEAD~1
   ```
3. **Switch to your new branch:**
   ```bash
   git checkout new-feature-branch
   ```

---

### **3. "I completely broke my code and want to throw away all uncommitted changes."**
* **To discard changes in a specific file:**
  ```bash
  git restore [file]
  ```
* **To discard all changes in all tracked files:**
  ```bash
  git restore .
  ```
* **To also remove all untracked (new) files and folders:**
  ```bash
  git clean -fd
  ```

---

### **4. "I pushed a bad commit to GitHub/GitLab, and others might have pulled it."**
> [!WARNING]
> Do not use `git reset` on shared public branches. It rewrites history and disrupts collaborators. Instead, use revert.
1. **Find the hash of the bad commit:**
   ```bash
   git log --oneline
   ```
2. **Revert the bad commit (creates an inverse commit):**
   ```bash
   git revert [bad-commit-hash]
   ```
3. **Push the revert commit to the remote:**
   ```bash
   git push
   ```

---

### **5. "I have a merge conflict and I'm panicking."**
> [!NOTE]
> Don't panic. Git simply pauses the merge and highlights the conflicts.
1. **List conflicting files:**
   ```bash
   git status
   ```
2. **Open files and locate the conflict markers:**
   ```text
   <<<<<<< HEAD
   Current branch code
   =======
   Incoming branch code
   >>>>>>> branch-name
   ```
3. **Edit the file** to resolve the conflict (delete the markers and combine the code).
4. **Stage and commit the resolved files:**
   ```bash
   git add [file]
   git commit
   ```
* *Bailout option:* To abort and reset to pre-merge state:
  ```bash
  git merge --abort
  ```

---

### **6. "Git says I am in a 'detached HEAD' state."**
* **If you were just browsing history:** Switch back to your branch:
  ```bash
  git switch main
  ```
* **If you made changes and want to save them:** Create a new branch right where you are:
  ```bash
  git switch -c saved-detached-work
  ```

---

### **7. "I accidentally deleted a branch or did a hard reset and lost my commits!"**
> [!TIP]
> Git logs every HEAD movement. You can recover almost any commit using the reflog.
1. **View the log of HEAD movements:**
   ```bash
   git reflog
   ```
2. **Locate the index or commit hash before the mistake (e.g., `HEAD@{2}`):**
3. **Reset to that point:**
   ```bash
   git reset --hard HEAD@{2}
   ```

---

### **8. "Git won't let me pull changes because it says my local changes would be overwritten."**
1. **Temporarily stash your work:**
   ```bash
   git stash
   ```
2. **Pull the remote changes:**
   ```bash
   git pull
   ```
3. **Apply your stashed work back:**
   ```bash
   git stash pop
   ```

---

### **9. "I added a file to `.gitignore`, but Git is still tracking it."**
> [!NOTE]
> `.gitignore` only ignores untracked files. Files already tracked must be explicitly removed from the index.
1. **Un-track the file without deleting it from your disk:**
   ```bash
   git rm --cached [file-name]
   ```
2. **Stage and commit the update:**
   ```bash
   git add .gitignore
   git commit -m "Stop tracking [file-name]"
   ```

---

### **10. "I made 15 messy 'wip' commits, and I need to combine them into one clean commit before opening a Pull Request."**
1. **Start the interactive rebase:**
   ```bash
   git rebase -i HEAD~15
   ```
2. **In the text editor, keep the top commit as `pick`, and change `pick` to `squash` (or `s`) for all commits underneath it.**
3. **Save and close.**
4. **In the second text editor window, edit the commit message to represent your clean unified commit, then save and close.**

---

### **11. "I need a bug fix from another branch, but I don't want to merge the whole branch."**
1. **Find the commit hash containing the bug fix:**
   ```bash
   git log [other-branch-name] --oneline
   ```
2. **Switch to your working branch:**
   ```bash
   git switch [your-branch]
   ```
3. **Apply the specific commit:**
   ```bash
   git cherry-pick [commit-hash]
   ```

---

### **12. "I accidentally committed a password or API key!"**
* **If you have NOT pushed yet:**
  ```bash
  git reset --soft HEAD~1
  ```
  Remove the credentials from the file, restage, and commit.
* **If you HAVE pushed it:**
  1. **Immediately revoke / rotate the API key or password.**
  2. Use specialized tools like `git-filter-repo` or BFG Repo-Cleaner to strip it from the commit history.
  > [!CAUTION]
  > Once credentials are pushed to public repos, assume bots have already scraped them. Rotating the key is the only secure remedy.

---

## 🎯 Phase 4: Finding Bugs Surgically with `git bisect`

`git bisect` is a debugging tool that uses a **binary search** algorithm to identify the exact commit that introduced a bug.

```mermaid
graph TD
    Start([Start git bisect]) --> Init[Run: git bisect start]
    Init --> Bad[Mark current commit as BAD:<br>git bisect bad]
    Bad --> Good[Mark older commit as GOOD:<br>git bisect good hash]
    Good --> Loop{Git checks out middle commit}
    Loop --> Test[Test the codebase]
    Test --> Decision{Does the bug exist?}
    Decision -- "Yes" --> SendBad[Run: git bisect bad]
    Decision -- "No" --> SendGood[Run: git bisect good]
    SendBad --> CheckDone{Only 1 commit left?}
    SendGood --> CheckDone
    CheckDone -- "No" --> Loop
    CheckDone -- "Yes" --> Culprit[Culprit commit identified!]
    Culprit --> Reset[Run: git bisect reset]
    Reset --> End([End Session])
```

### The Manual Process
1. **Start the bisect session:**
   ```bash
   git bisect start
   ```
2. **Mark current commit as bad:**
   ```bash
   git bisect bad
   ```
3. **Mark a known working commit as good:**
   ```bash
   git bisect good [commit-hash]
   ```
4. **Test the checkouts:** Git will automatically check out the middle commit. Test your app and mark it:
   - If broken: `git bisect bad`
   - If working: `git bisect good`
5. **Recover culprit & reset:** Once identified, review the commit, and end the session:
   ```bash
   git bisect reset
   ```

### Pro-Tip: Automated Bisecting
If you have an automated test script (e.g. `npm test` or a python test runner) that exits with `0` on success and non-zero on failure, you can run:
```bash
git bisect start HEAD [good-commit-hash]
git bisect run npm run test
```
Git will run the test suite on each checked-out commit, locate the offending commit, and report it automatically in seconds.

---

## 🏗️ Phase 5: Enterprise GitHub Administration & CI/CD Architecture

### 1. GitHub Actions & CI/CD Best Practices

* **Secure Cloud Authentication (OIDC):**
  * *Traditional Method:* Storing long-lived cloud credentials (like AWS Access Keys) as GitHub Secrets.
  * *OIDC Method:* Using OpenID Connect (OIDC). GitHub acts as a trusted Identity Provider (IdP) and issues a short-lived JSON Web Token (JWT) to your workflow, which AWS/GCP exchanges for temporary credentials.
  * *Workflow configuration:*
    ```yaml
    permissions:
      id-token: write # Required to request the JWT
      contents: read
    ```
* **Self-Hosted vs. GitHub-Hosted Runners:**
  * *GitHub-Hosted:* Run in secure, ephemeral, isolated cloud environments managed by GitHub.
  * *Self-Hosted:* Deployed on machines inside your corporate network to access private databases or VPC resources.
  * *Security Warning:* **Do not use self-hosted runners on public repositories.** Malicious pull requests can execute arbitrary scripts inside your build machine, potentially exposing your company network.
* **Pipeline DRY (Don't Repeat Yourself):**
  * *Reusable Workflows:* Centralized workflows called from other repos (like a function). Good for complete pipelines.
  * *Composite Actions:* Reusable steps packaged together under an `action.yml` file. Best for reusable building blocks.

---

### 2. Administration, Compliance & Security

* **Enforcing Guardrails at Scale:**
  * *Repository Rulesets:* The modern alternative to branch protection rules. Rulesets apply to multiple repositories across an organization and allow you to enforce branch rules (signed commits, blocking force pushes, PR requirements) dynamically.
  * *Status Checks:* Block merges until automated linting, security scanning, and unit test suites pass successfully.
* **Targeted Code Reviews (`CODEOWNERS`):**
  * Define owners for specific paths in your repository. GitHub automatically requests reviews from these owners when matching files are modified.
  * *Example rules in `.github/CODEOWNERS`:*
    ```text
    *                      @default-reviewers
    /infrastructure/       @platform-engineering-team
    *.go                   @golang-leads
    ```
* **Vulnerability & Secret Management:**
  * *Secret Scanning Push Protection:* Scans code during a push and blocks it if a secret (API key, password) is detected before the commit is uploaded.
  * *Dependabot:* Scans dependencies and automatically creates Pull Requests to update vulnerable packages.

---

### 3. Collaboration & GitOps Workflows

* **Incident Response (Revert vs. Fix Forward):**
  * *Git Revert:* The standard GitOps approach. Running `git revert <merge-commit>` commits an inverse change. It maintains a clean audit history and triggers the normal deployment pipeline to roll back changes automatically.
  * *Fix Forward:* Developing and pushing a fix to resolve the bug. This is suitable for minor bugs but risky during major production outages.
* **Branching Strategies:**
  * *GitHub Flow:* Focuses on short-lived feature branches, Pull Requests, and continuous deployment directly to production from the main branch. Best for web apps.
  * *GitFlow:* A rigid branching model involving separate `develop`, `release`, and `hotfix` branches. Best suited for software with scheduled releases (e.g., desktop/mobile apps).

---

### 4. API & Extensibility

* **GitHub Automation:**
  * *REST API:* Standard HTTP requests for performing actions (e.g. creating repos).
  * *GraphQL API:* High performance, structured queries where you specify the exact fields to return, reducing network payloads.
  * *GitHub Apps:* The preferred way to build integrations. They operate with granular permissions and act on their own bot identity rather than using personal access tokens.

---

## 🙋 Phase 6: Top 100 Git & GitHub Interview Questions


This study guide contains 100 real-world, scenario-based interview questions grouped by level and topic. Tap the question to expand and review its explanation.

---

### 📂 Category 1: Git Basics & Configuration (1-20)

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>1. What is a Distributed Version Control System (DVCS)?</b></span></summary>

> [!note] **Answer 1**
> A DVCS (like Git) mirrors the entire repository, including its full version history, on every developer's local machine. Unlike centralized systems (like SVN) where developers rely on a central server to perform basic history operations, Git developers can commit, branch, view logs, and revert changes fully offline.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>2. What is the default directory where Git stores all metadata and object databases?</b></span></summary>

> [!note] **Answer 2**
> Git stores everything in a hidden directory named `.git` located at the root of the project working directory. Deleting this folder removes all version history from your local project.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>3. How do you configure your name and email in Git?</b></span></summary>

> [!note] **Answer 3**
> You use the config command:
> ```bash
> git config --global user.name "Your Name"
> git config --global user.email "your.email@example.com"
> ```
> Removing the `--global` flag configures it for the current repository only.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>4. What is the difference between global and local configuration in Git?</b></span></summary>

> [!note] **Answer 4**
> * **Local Configuration**: Applied to the current repository only (stored in `.git/config`). Overrides global settings.
> * **Global Configuration**: Applied to all repositories for the current operating system user (stored in `~/.gitconfig` or `~/.config/git/config`).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>5. How can you view your current Git configuration?</b></span></summary>

> [!note] **Answer 5**
> You can run:
> ```bash
> git config --list
> ```
> To find out where each configuration value is defined (system, global, or local), run:
> ```bash
> git config --list --show-origin
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>6. What is the `.gitignore` file, and why is it used?</b></span></summary>

> [!note] **Answer 6**
> It is a text file containing glob patterns that direct Git to ignore specific untracked files or directories (like `node_modules/`, compiler logs, `.env` config files, build outputs) so they aren't accidentally staged and committed.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>7. Can you track an empty directory in Git? Why or how?</b></span></summary>

> [!note] **Answer 7**
> No, Git does not track empty folders directly because it indexes file contents (blobs) rather than directories. To bypass this, developers place a hidden dummy file named `.gitkeep` (or a `.gitignore` allowing only itself) inside the folder to force Git to track it.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>8. What is the difference between `git init` and `git clone`?</b></span></summary>

> [!note] **Answer 8**
> * **`git init`**: Creates a brand new, empty Git repository locally in the current directory.
> * **`git clone`**: Copies an existing, populated remote Git repository, downloads all histories, creates tracking branches, and checks out the default branch locally.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>9. How do you rename a tracked file in Git without manually deleting and re-adding?</b></span></summary>

> [!note] **Answer 9**
> Use the built-in move command:
> ```bash
> git mv old-name.txt new-name.txt
> ```
> This updates the filename in your working directory and automatically stages the rename operation for commit.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>10. What is a bare repository (`git clone --bare`), and when would you use it?</b></span></summary>

> [!note] **Answer 10**
> A bare repository is a repository created without a working directory (it contains only the contents of the `.git` folder). It is used on centralized remote servers (like GitHub/GitLab hosts) to receive pushed commits without allowing local file editing.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>11. How do you define a custom alias in Git?</b></span></summary>

> [!note] **Answer 11**
> You can write:
> ```bash
> git config --global alias.co checkout
> ```
> This binds `git co` as a shortcut for `git checkout`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>12. What does `git config --global color.ui auto` do?</b></span></summary>

> [!note] **Answer 12**
> It tells Git to automatically add ANSI color codes to command line outputs (such as diffs, branch lists, and status flags) when outputting directly to a terminal, improving legibility.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>13. What editor is used by default in Git, and how do you change it?</b></span></summary>

> [!note] **Answer 13**
> Git defaults to the system default editor (e.g., `vi` or `nano` on Linux). You can change it globally via:
> ```bash
> git config --global core.editor "code --wait" # For VS Code
> # or
> git config --global core.editor "vim"
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>14. What is the purpose of `git help <command>`?</b></span></summary>

> [!note] **Answer 14**
> It launches the detailed local reference manual (man page) in your default web browser or terminal pager for the specified command.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>15. What are the three configuration levels in Git?</b></span></summary>

> [!note] **Answer 15**
> 1. **System (`--system`)**: Applies to every user on the local machine (stored in `/etc/gitconfig`).
> 2. **Global (`--global`)**: Applies to the current operating system user (stored in `~/.gitconfig`).
> 3. **Local (`--local`)**: Applies to the current repository only (stored in `.git/config`).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>16. How do you ignore changes in a file that is already tracked by Git?</b></span></summary>

> [!note] **Answer 16**
> If the file is already committed, adding it to `.gitignore` won't stop Git from tracking it. You must run:
> ```bash
> git rm --cached <file>
> ```
> To temporarily stop tracking changes locally on an existing file without removing it from version control, run:
> ```bash
> git update-index --assume-unchanged <file>
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>17. What is the purpose of the `.gitkeep` file?</b></span></summary>

> [!note] **Answer 17**
> `.gitkeep` is a community convention (not a core Git feature) used to force Git to commit and push otherwise empty directories, since Git only tracks files.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>18. How do you configure line endings automatically in Git across OS platforms?</b></span></summary>

> [!note] **Answer 18**
> By setting `core.autocrlf`:
> * **Windows**: `git config --global core.autocrlf true` (Converts LF to CRLF on checkout, CRLF to LF on commit).
> * **Mac/Linux**: `git config --global core.autocrlf input` (Keeps LF on checkout, converts CRLF to LF on commit).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>19. How do you show configuration settings and their source file locations?</b></span></summary>

> [!note] **Answer 19**
> Use the `--show-origin` argument:
> ```bash
> git config --list --show-origin
> ```
> This prints the absolute filepath next to each configuration entry.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>20. What is a commit hash (SHA-1), and how is it generated?</b></span></summary>

> [!note] **Answer 20**
> A commit hash is a 40-character hexadecimal string representing a SHA-1 checksum. It uniquely identifies a commit based on the directory structure, file contents (blobs), parent commit hashes, commit message, and author/committer names and timestamps.

</details>

---

### 📂 Category 2: Staging Area & Core Commit Workflow (21-40)

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>21. Explain the three main states/areas in Git.</b></span></summary>

> [!info] **Answer 21**
> * **Working Directory**: The actual files on your computer disk that you are editing.
> * **Staging Area (Index)**: A preparation area (cache) where Git pre-formats files to be bundled into the next commit.
> * **Local Repository**: The `.git` storage directory containing all historical, immutable commit snapshots.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>22. What does `git status` tell you?</b></span></summary>

> [!info] **Answer 22**
> It displays state differences:
> * Untracked files (files not tracked by Git).
> * Modified files in the Working Directory (not yet staged).
> * Staged files (ready to be committed).
> * The current active branch name and upstream sync status.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>23. What is the difference between `git add .` and `git add -u`?</b></span></summary>

> [!info] **Answer 23**
> * **`git add .`**: Stages all changes in the current directory and subdirectories, including modified, deleted, and newly created files.
> * **`git add -u`** (update): Stages changes for **already tracked files** only (modified and deleted). It completely ignores new untracked files.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>24. How does `git add -p` (patch mode) work?</b></span></summary>

> [!info] **Answer 24**
> It runs an interactive CLI session that breaks down file modifications into small blocks ("hunks"). It prompts you to individually choose (`y` to stage, `n` to skip, `s` to split) which changes to stage, allowing you to split working tree modifications into multiple distinct commits.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>25. What is the "index" in Git?</b></span></summary>

> [!info] **Answer 25**
> The "index" is another name for the **Staging Area**. It is technically a single binary file located at `.git/index` that holds the proposed layout of the next commit snapshot.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>26. What does the `-m` flag do in `git commit -m "[message]"`?</b></span></summary>

> [!info] **Answer 26**
> The `-m` flag stands for "message," allowing you to pass the commit message directly via the command line without launching your default terminal text editor.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>27. What is the difference between `git commit` and `git commit -a`?</b></span></summary>

> [!info] **Answer 27**
> * **`git commit`**: Commits only the changes that have been explicitly staged using `git add`.
> * **`git commit -a`**: Automatically stages all modifications and deletions of **currently tracked files** and commits them in a single step (skipping the manual `git add` step). It does not stage new, untracked files.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>28. How can you change/modify the commit message of the most recent commit?</b></span></summary>

> [!info] **Answer 28**
> Run:
> ```bash
> git commit --amend -m "New updated commit message"
> ```
> This replaces the latest commit object with a brand new commit carrying the updated message.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>29. How do you add a forgotten file to the previous commit without changing the message?</b></span></summary>

> [!info] **Answer 29**
> Stage the forgotten file first, then run:
> ```bash
> git add <forgotten-file>
> git commit --amend --no-edit
> ```
> The `--no-edit` flag prevents Git from prompting you to change the commit message.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>30. What is the risk of using `git commit --amend`?</b></span></summary>

> [!info] **Answer 30**
> Amending a commit creates a new commit object with a different SHA-1 hash. If you have already pushed the original commit to a shared remote repository, amending it and pushing again will overwrite history, causing merge conflicts and history mismatches for other developers.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>31. What is the difference between `git rm` and `git rm --cached`?</b></span></summary>

> [!info] **Answer 31**
> * **`git rm <file>`**: Deletes the file from both the Staging Area and your physical hard drive (working directory).
> * **`git rm --cached <file>`**: Removes the file from Git tracking and the Staging Area, but keeps the physical file intact on your hard drive.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>32. What is the difference between `git restore` and `git restore --staged`?</b></span></summary>

> [!info] **Answer 32**
> * **`git restore <file>`**: Discards unstaged modifications in your working directory, resetting the file to match the index or last commit.
> * **`git restore --staged <file>`**: Unstages changes from the Staging Area, moving them back into your working directory while keeping your edits intact.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>33. What is the default behaviour of `git reset` on a file?</b></span></summary>

> [!info] **Answer 33**
> Running `git reset <file>` unstages the file from the Staging Area. It is equivalent to running `git restore --staged <file>` (leaves your local working directory edits intact).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>34. How do you completely discard all local uncommitted changes?</b></span></summary>

> [!info] **Answer 34**
> Run:
> ```bash
> git restore .
> # or
> git reset --hard HEAD
> ```
> This resets all tracked files in your working directory and the staging area to the state of the last commit. (Note: use `git clean -fd` to remove untracked files).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>35. What does `git clean -fd` do?</b></span></summary>

> [!info] **Answer 35**
> * `-f` (force): Confirms you want to delete the files.
> * `-d` (directories): Directs Git to delete untracked directories as well as untracked files.
> This command permanently wipes out untracked files and folders that are not ignored.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>36. What is the difference between tracked and untracked files?</b></span></summary>

> [!info] **Answer 36**
> * **Tracked files**: Files that Git already knows about because they were included in a past commit or staged in the index.
> * **Untracked files**: Any file in your working directory that has never been staged or committed. Git will ignore these unless you add them.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>37. How can you commit changes with a multi-line message from the CLI?</b></span></summary>

> [!info] **Answer 37**
> You can specify multiple `-m` flags:
> ```bash
> git commit -m "Main Subject Line" -m "Detailed bullet points or description here."
> ```
> Alternatively, open a quote and hit `Enter` to type multiple lines in the terminal before closing the quote.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>38. What is the purpose of the `HEAD` pointer in Git?</b></span></summary>

> [!info] **Answer 38**
> `HEAD` is a reference pointer that points to the currently checked-out commit, branch, or snapshot. It tells Git which commit should be the parent of the next change you make.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>39. How do you view staging area details using diff?</b></span></summary>

> [!info] **Answer 39**
> * To see differences in working directory files not yet staged: `git diff`
> * To see differences in staged files ready for commit: `git diff --staged` (or `git diff --cached`).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>40. How do you sign a commit using a GPG key?</b></span></summary>

> [!info] **Answer 40**
> Configure your signing key ID, then use the `-S` flag:
> ```bash
> git config --global user.signingkey <GPG-KEY-ID>
> git commit -S -m "Your signed commit message"
> ```
> You can configure Git to sign all commits automatically by running `git config --global commit.gpgsign true`.

</details>

---

### 📂 Category 3: Branching & Merging (41-60)

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>41. What is a branch in Git?</b></span></summary>

> [!tip] **Answer 41**
> A branch in Git is simply a lightweight, mutable reference (pointer) that points to a specific commit. As you make new commits, the branch pointer automatically moves forward to point to the latest commit.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>42. How do you list all local and remote branches?</b></span></summary>

> [!tip] **Answer 42**
> * Local branches: `git branch`
> * Remote tracking branches: `git branch -r`
> * All branches (local and remote): `git branch -a`

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>43. What is the difference between `git checkout [branch]` and `git switch [branch]`?</b></span></summary>

> [!tip] **Answer 43**
> * **`git checkout`**: A versatile tool that switches branches, checks out historical commits (detached HEAD), and discards file edits.
> * **`git switch`**: A cleaner command introduced in Git 2.23 focused solely on switching branches, preventing accidental file discards.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>44. How do you create and switch to a new branch in one command?</b></span></summary>

> [!tip] **Answer 44**
> Using checkout:
> ```bash
> git checkout -b <branch-name>
> ```
> Using switch:
> ```bash
> git switch -c <branch-name>
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>45. What is a fast-forward merge?</b></span></summary>

> [!tip] **Answer 45**
> A fast-forward merge occurs when the target branch has no new commits since the source branch parted. Git merges them by moving the target branch reference pointer forward to the tip of the source branch without creating a merge commit.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>46. What is a three-way merge?</b></span></summary>

> [!tip] **Answer 46**
> A three-way merge occurs when both branches have diverged (each has new commits since their common ancestor). Git looks at three snapshots: the common ancestor commit, the tip of branch A, and the tip of branch B. It resolves changes and creates a new **merge commit** containing two parent commits.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>47. What does the `--no-ff` flag do during a merge?</b></span></summary>

> [!tip] **Answer 47**
> It forces Git to create a merge commit even if a fast-forward merge was possible. This preserves the historical record of a branch's existence and groups its feature commits together.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>48. What is a merge conflict, and why does it happen?</b></span></summary>

> [!tip] **Answer 48**
> A merge conflict happens when Git attempts to combine changes from two branches where the same line of a file was modified differently, or a file was deleted in one branch but edited in the other. Git pauses because it cannot programmatically decide which code to keep.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>49. How do you resolve a merge conflict?</b></span></summary>

> [!tip] **Answer 49**
> 1. Locate conflict files via `git status`.
> 2. Open files, choose which changes to keep, and remove conflict indicators (`<<<<<<<`, `=======`, `>>>>>>>`).
> 3. Save the files, stage them with `git add <file>`, and complete the merge commit by running `git commit`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>50. How do you abort a merge in progress?</b></span></summary>

> [!tip] **Answer 50**
> Run:
> ```bash
> git merge --abort
> ```
> This resets your working tree and staging area back to the pre-merge state.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>51. What is the difference between `git merge` and `git rebase?</b></span></summary>

> [!tip] **Answer 51**
> * **Merge**: Non-destructive. Combines histories by creating a new merge commit. Preserves exact history context but can lead to a cluttered history graph.
> * **Rebase**: Destructive. Moves the base of the current branch to the tip of the target branch, re-writing commits. This creates a clean, linear commit history but modifies commit hashes.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>52. How do you switch back to the previous branch you were on?</b></span></summary>

> [!tip] **Answer 52**
> Use the dash shortcut:
> ```bash
> git switch -
> # or
> git checkout -
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>53. How do you delete a branch locally?</b></span></summary>

> [!tip] **Answer 53**
> Run:
> ```bash
> git branch -d <branch-name>
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>54. How do you delete a branch remotely?</b></span></summary>

> [!tip] **Answer 54**
> Run:
> ```bash
> git push origin --delete <branch-name>
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>55. What is the difference between `-d` and `-D` in deleting a branch?</b></span></summary>

> [!tip] **Answer 55**
> * **`-d`** (delete): Safely deletes a branch. Git prevents this operation if the branch has not been merged into your current active branch or upstream tracking branch.
> * **`-D`** (force delete): Forcefully deletes the branch, discarding all unmerged changes.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>56. How do you rename the current branch?</b></span></summary>

> [!tip] **Answer 56**
> Run:
> ```bash
> git branch -m <new-name>
> ```
> To rename a different branch: `git branch -m <old-name> <new-name>`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>57. What does `git merge-base` do?</b></span></summary>

> [!tip] **Answer 57**
> It finds the best common ancestor commit between two branches. This is the ancestor commit Git uses to perform a three-way merge.
> ```bash
> git merge-base branch-a branch-b
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>58. What is an upstream branch?</b></span></summary>

> [!tip] **Answer 58**
> An upstream branch is a branch configured on a remote repository (like `origin/feature`) that is linked to your local branch. This link enables shorthand commands like `git pull` or `git push` without specifying remote and branch names.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>59. How do you track a remote branch locally?</b></span></summary>

> [!tip] **Answer 59**
> Run:
> ```bash
> git checkout --track origin/remote-branch-name
> # or using switch
> git switch remote-branch-name
> ```
> If you already have a local branch and want to bind it to a remote branch, run:
> ```bash
> git branch -u origin/remote-branch-name
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>60. What is a squash merge, and when should you use it?</b></span></summary>

> [!tip] **Answer 60**
> A squash merge compiles all commits from a feature branch into a single commit and applies it to the target branch. Use it when merging PRs to keep the main branch history clean of micro-commits (e.g. "typo fix", "wip").
> ```bash
> git merge --squash <branch-name>
> ```

</details>

---

### 📂 Category 4: Remotes, Fetching & Syncing (61-75)

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>61. What is a remote repository?</b></span></summary>

> [!faq] **Answer 61**
> A remote repository is a copy of your project hosted on a network, server, or cloud service (like GitHub, GitLab, or Bitbucket) that developers use to share commits.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>62. How do you list all configured remotes with their URLs?</b></span></summary>

> [!faq] **Answer 62**
> Run the remote verbose command:
> ```bash
> git remote -v
> ```
> This shows the short names (e.g., `origin`) along with the fetch and push URLs.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>63. How do you add a new remote named `origin`?</b></span></summary>

> [!faq] **Answer 63**
> Run:
> ```bash
> git remote add origin <remote-url>
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>64. What is the difference between `git fetch` and `git pull`?</b></span></summary>

> [!faq] **Answer 64**
> * **`git fetch`**: Downloads commits, files, and tags from the remote repository to your local `.git` directory, updating remote tracking branches (like `origin/main`). It does not modify your local working files.
> * **`git pull`**: Performs a `git fetch` first, and then immediately runs a `git merge` to integrate the remote changes into your active local branch.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>65. What does `git pull --rebase` do?</b></span></summary>

> [!faq] **Answer 65**
> It fetches the remote branch commits and, instead of merging them (which creates a merge commit), it rebases your local commits on top of the newly fetched remote commits. This keeps a clean, linear commit history.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>66. How do you push a local branch to a remote repository for the first time?</b></span></summary>

> [!faq] **Answer 66**
> Run:
> ```bash
> git push -u origin <branch-name>
> ```
> The `-u` (upstream) flag configures the tracking reference so that you can just run `git push` or `git pull` in the future.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>67. What does `git push -u` or `--set-upstream` do?</b></span></summary>

> [!faq] **Answer 67**
> It creates a persistent link between your local branch and the remote branch. Once configured, Git knows which remote branch to sync with when you run `git push` or `git pull` without arguments.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>68. What is the risk of using `git push --force`?</b></span></summary>

> [!faq] **Answer 68**
> It overwrites the remote branch history with your local history. If other developers have pulled the remote branch, their local commits will be orphaned, leading to history conflicts and potential data loss for your team.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>69. What is `git push --force-with-lease`, and why is it safer than `--force`?</b></span></summary>

> [!faq] **Answer 69**
> It is a safer force push. It checks if the remote branch has new commits that you haven't fetched yet. If someone else pushed commits to the remote that you don't have locally, the force push will fail, preventing you from accidentally overwriting their work.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>70. How do you clean up local tracking branches that were deleted on the remote?</b></span></summary>

> [!faq] **Answer 70**
> Run:
> ```bash
> git fetch --prune
> # or prune remote configurations
> git remote prune origin
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>71. How do you rename or remove a remote?</b></span></summary>

> [!faq] **Answer 71**
> * Rename: `git remote rename <old-name> <new-name>`
> * Remove: `git remote remove <remote-name>`

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>72. What is the difference between SSH and HTTPS protocols for Git remotes?</b></span></summary>

> [!faq] **Answer 72**
> * **HTTPS**: Authenticates using usernames and passwords or personal access tokens (PATs). It is easy to set up but requires credential managers to avoid typing credentials frequently.
> * **SSH**: Authenticates using public-private key pairs. It requires generating keys and saving the public key to your GitHub account, enabling secure, passwordless authentication.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>73. How do you download tags from the remote repository?</b></span></summary>

> [!faq] **Answer 73**
> By default, `git fetch` downloads tags. If you want to explicitly fetch all tags, run:
> ```bash
> git fetch --tags
> ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>74. What is a remote-tracking branch?</b></span></summary>

> [!faq] **Answer 74**
> A remote-tracking branch (like `origin/main` or `origin/feature`) is an immutable local reference that points to the state of a branch on the remote server at the time of your last fetch/pull. You cannot move these pointers manually; Git updates them automatically.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>75. What happens when you run `git push origin --delete <branch>`?</b></span></summary>

> [!faq] **Answer 75**
> It connects to the remote server `origin` and deletes the branch reference from the remote server.

</details>

---

### 📂 Category 5: Advanced Git Operations (76-90)

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>76. What is a detached HEAD, and how do you fix it?</b></span></summary>

> [!important] **Answer 76**
> A detached HEAD occurs when you check out a specific commit hash or tag instead of a branch. In this state, `HEAD` points to a commit rather than a branch reference.
> * **To discard edits**: Switch back to your branch: `git switch main`.
> * **To save edits**: Create a branch right there: `git switch -c new-branch-name`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>77. What is `git cherry-pick`, and when would you use it?</b></span></summary>

> [!important] **Answer 77**
> `git cherry-pick <commit-hash>` takes the changes introduced by a specific commit on another branch and applies them as a new commit on your current branch. Use it when you need a single bug fix or commit from another branch without merging the entire branch.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>78. What is interactive rebasing (`git rebase -i`), and what can you do with it?</b></span></summary>

> [!important] **Answer 78**
> It launches an interactive editor session where you can rewrite commit history on your local branch. You can:
> * **Pick**: Keep the commit.
> * **Reword**: Change the commit message.
> * **Edit**: Stop and modify files within that commit.
> * **Squash / Fixup**: Combine multiple commits into one.
> * **Drop**: Remove a commit from history.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>79. What is the difference between `git reset --soft`, `--mixed`, and `--hard`?</b></span></summary>

> [!important] **Answer 79**
> | Reset Mode | Moves HEAD? | Modifies Staging Area? | Modifies Working Directory? |
> | :--- | :---: | :---: | :---: |
> | **`--soft`** | Yes | No | No (Edits are kept staged) |
> | **`--mixed`** (default) | Yes | Yes (Unstages edits) | No (Edits are kept locally) |
> | **`--hard`** | Yes | Yes | Yes (Discards all local changes) |

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>80. What is `git reflog`, and how does it save you from losing commits?</b></span></summary>

> [!important] **Answer 80**
> `git reflog` displays a chronological log of every HEAD change (commits, checkouts, resets, merges, rebases). Even if you delete a branch or perform a `git reset --hard` to destroy commits, they remain in Git's database for about 30–90 days. You can view the reflog, locate the commit hash before the mistake, and run `git reset --hard <hash>` to recover it.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>81. How does `git bisect` work?</b></span></summary>

> [!important] **Answer 81**
> It uses a binary search algorithm to find which commit introduced a bug. You mark the current state as `bad` and a historical commit as `good`. Git automatically checks out a commit in the middle. You test it and mark it `good` or `bad`. Git repeats this process, cutting the commit list in half each time, until it identifies the exact culprit.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>82. What is `git stash`, and when is it useful?</b></span></summary>

> [!important] **Answer 82**
> `git stash` temporarily shelves (saves) your current uncommitted changes (both staged and unstaged) to clean your working directory. This is useful when you need to switch branches to fix an urgent bug without committing incomplete work.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>83. What is the difference between `git stash pop` and `git stash apply`?</b></span></summary>

> [!important] **Answer 83**
> * **`git stash pop`**: Restores the stashed changes to your working directory and deletes the stash entry from the stash list.
> * **`git stash apply`**: Restores the stashed changes but keeps the stash entry in the stash list for reuse.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>84. How do you list and clear your stashes?</b></span></summary>

> [!important] **Answer 84**
> * List stashes: `git stash list`
> * Delete a specific stash: `git stash drop stash@{X}`
> * Delete all stashes: `git stash clear`

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>85. What is the difference between a lightweight tag and an annotated tag?</b></span></summary>

> [!important] **Answer 85**
> * **Lightweight tag**: A simple pointer directly to a commit hash (like a branch that doesn't move). Created via `git tag v1.0`.
> * **Annotated tag**: Stored as a full object in the Git database. It contains the tagger’s name, email, date, GPG signature, and a tag message. Created via `git tag -a v1.0 -m "Release message"`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>86. What is `git revert`, and how does it differ from `git reset`?</b></span></summary>

> [!important] **Answer 86**
> * **`git reset`**: Rewinds branch history by moving the branch pointer backward. It alters history and should not be used on public branches.
> * **`git revert`**: Creates a brand new commit that contains the exact inverse changes of a targeted commit. It is safe for public branches because it does not rewrite history.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>87. What is `git cherry-pick --continue`?</b></span></summary>

> [!important] **Answer 87**
> If a cherry-pick triggers a merge conflict, the process pauses. Once you resolve the conflicts and stage the changes with `git add`, you run `git cherry-pick --continue` to finish applying the commit.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>88. What is the purpose of `git gc` (Garbage Collection)?</b></span></summary>

> [!important] **Answer 88**
> It cleans up unreachable, orphaned commits (loose objects) and packs remaining refs and objects into compressed packfiles to optimize disk space and repository performance.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>89. What is `git fsck`, and what is it used for?</b></span></summary>

> [!important] **Answer 89**
> It stands for "File System Check." It verifies the integrity of the Git database, checking for corrupt objects, broken links, or orphaned commits (dangling blobs/commits) in the repository.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>90. What is `git archive`, and when would you use it?</b></span></summary>

> [!important] **Answer 90**
> It bundles the files of a specific commit or branch into a clean archive format (like `.zip` or `.tar.gz`) while excluding the `.git` metadata folder. This is useful for distributing source releases.

</details>

---

### 📂 Category 6: GitHub & DevOps/CI/CD (91-100)

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>91. What is a Pull Request (PR)?</b></span></summary>

> [!todo] **Answer 91**
> A Pull Request is a feature hosted on platforms like GitHub that lets developers notify team members that they have completed a feature branch. It provides a web interface to review code changes, run automated tests, discuss adjustments, and merge the code into the target branch.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>92. What is a `CODEOWNERS` file, and where should it be located?</b></span></summary>

> [!todo] **Answer 92**
> It is a file used to define specific users or teams responsible for reviewing code in specific paths. GitHub automatically requests reviews from these owners when PRs modify their files. It must be located in the root directory, `.github/`, or `docs/` directory of the repository.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>93. What is GitHub Rulesets, and how do they differ from Branch Protection?</b></span></summary>

> [!todo] **Answer 93**
> * **Branch Protection Rules**: Repository-level rules configured individually per repository.
> * **Repository Rulesets**: The modern alternative. They allow administrators to define and enforce rules (like requiring signed commits, preventing force pushes, or requiring status checks) across multiple repositories simultaneously at the organization level.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>94. How does OIDC (OpenID Connect) work in GitHub Actions?</b></span></summary>

> [!todo] **Answer 94**
> OIDC allows GitHub Actions workflows to authenticate with cloud providers (like AWS, GCP, or Azure) dynamically. Instead of storing long-lived, static API keys as GitHub Secrets, the runner requests a short-lived token (JWT) from GitHub, which is exchanged with the cloud provider for temporary IAM role credentials.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>95. What is the security risk of using self-hosted GitHub runners on public repositories?</b></span></summary>

> [!todo] **Answer 95**
> If a public repository uses a self-hosted runner, malicious fork users can submit a Pull Request containing a modified workflow file. The self-hosted runner will execute this untrusted code, potentially giving attackers access to your private company network, environment variables, or secrets.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>96. Explain the difference between Reusable Workflows and Composite Actions in GitHub Actions.</b></span></summary>

> [!todo] **Answer 96**
> * **Reusable Workflows**: Allow you to call an entire workflow file from another workflow (similar to a function call). It can include multiple jobs and is useful for standardizing entire pipeline architecture.
> * **Composite Actions**: Allow you to package multiple shell steps together into a single action step. It runs within a single job and is useful for sharing step building blocks.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>97. What is Dependabot, and how does it help maintain security?</b></span></summary>

> [!todo] **Answer 97**
> Dependabot is an automated tool built into GitHub that monitors project dependency manifests (e.g. `package.json`, `requirements.txt`). It alerts you to security vulnerabilities in your packages and automatically opens Pull Requests to update packages to secure versions.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>98. What is Secret Scanning Push Protection?</b></span></summary>

> [!todo] **Answer 98**
> It is a GitHub security feature that intercepts code pushes. If a commit contains a known secret format (like an AWS Access Key or a Slack webhook URL), GitHub blocks the push and alerts the developer, preventing the credentials from leaking online.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>99. What are the key differences between GitHub Flow and GitFlow?</b></span></summary>

> [!todo] **Answer 99**
> * **GitHub Flow**: Simple and agile. Developers branch off `main`, commit work, open a PR, review, merge to `main`, and deploy immediately. Best for Continuous Deployment environments.
> * **GitFlow**: A rigid, branch-heavy model utilizing `main`, `develop`, `feature/*`, `release/*`, and `hotfix/*` branches. Best for projects with structured version releases.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #0288d1;"><b>100. How do you configure a webhook in GitHub, and what is its purpose?</b></span></summary>

> [!todo] **Answer 100**
> A webhook is configured in Repository Settings $\to$ **Webhooks** by specifying a payload URL. It sends HTTP POST payloads containing event details to an external server when repository events (like a push, pull request, or issue creation) occur, enabling integration with third-party tools like Discord or Slack.

</details>

---


---

## 💥 Phase 7: Top 100 Common Git & GitHub Errors, Mistakes & Resolutions


A comprehensive handbook of the most common errors developers encounter, including code failures, configuration mismatches, authorization problems, and workflow blunders. Tap the error to expand.

---

### 📂 1. Configuration & Authentication Errors (1-15)

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 1: Permission denied (publickey) over SSH</b></span></summary>

> [!bug] **Why it happens**
> The remote server did not receive or accept an SSH public key matching your local SSH private key.
>
> [!success] **The Resolution**
> 1. Verify the ssh-agent is running and contains your key:
>      ```bash
>      eval "$(ssh-agent -s)"
>      ssh-add ~/.ssh/id_ed25519
>      ```
>   2. Verify you copied the correct public key and pasted it under GitHub settings (SSH and GPG keys):
>      ```bash
>      cat ~/.ssh/id_ed25519.pub
>      ```
>   3. Test connection:
>      ```bash
>      ssh -T git@github.com
>      ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 2: fatal: not a git repository (or any of the parent directories): .git</b></span></summary>

> [!bug] **Why it happens**
> You are trying to run a Git command inside a folder that has not been initialized with Git, or you aren't inside the correct project directory structure.
>
> [!success] **The Resolution**
> Navigate to the directory containing the `.git` folder, or initialize a new repository:
>   ```bash
>   git init
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 3: fatal: remote origin already exists</b></span></summary>

> [!bug] **Why it happens**
> The remote shortname `origin` has already been assigned in your local configuration.
>
> [!success] **The Resolution**
> Update the existing URL, or delete it and start over:
>   ```bash
>   # To change the URL:
>   git remote set-url origin <new-url>
>   # To delete and start over:
>   git remote remove origin
>   git remote add origin <new-url>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 4: fatal: could not read from remote repository</b></span></summary>

> [!bug] **Why it happens**
> The repository URL is incorrect or misspelled, or you lack read/write permissions for that remote repository.
>
> [!success] **The Resolution**
> 1. Check remote URLs:
>      ```bash
>      git remote -v
>      ```
>   2. If using SSH, ensure your key is registered. If using HTTPS, ensure your Personal Access Token (PAT) has repo access scopes.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 5: error: gpg failed to sign the data</b></span></summary>

> [!bug] **Why it happens**
> Git is configured to sign commits, but the GPG program cannot authenticate your private key (frequently because it lacks a TTY context to prompt for a passphrase).
>
> [!success] **The Resolution**
> Tell Git which TTY to use and reload gpg-agent:
>   ```bash
>   export GPG_TTY=$(tty)
>   gpg-connect-agent reloadagent /bye
>   # Ensure the key ID is correct:
>   git config --global user.signingkey <GPG-KEY-ID>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 6: fatal: unable to access 'https://github.com/...': SSL certificate problem</b></span></summary>

> [!bug] **Why it happens**
> Your local environment does not trust the Certificate Authority (CA) root certificates used by the network proxy or remote host.
>
> [!success] **The Resolution**
> (Workaround only - security threat if run on public networks):
>   ```bash
>   git config --global http.sslVerify false
>   ```
>   *Proper solution*: Install the corporate proxy root certificate in your local system trust store.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 7: Commits missing from GitHub contribution graph (Green Squares)</b></span></summary>

> [!bug] **Why it happens**
> The email address configured in your local Git client does not match any verified email address in your GitHub account settings.
>
> [!success] **The Resolution**
> 1. Check your local Git email:
>      ```bash
>      git config user.email
>      ```
>   2. Add and verify that exact email address under your GitHub account settings (Emails page).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 8: error: invalid active developer path on macOS</b></span></summary>

> [!bug] **Why it happens**
> A macOS operating system update has unlinked or removed the Xcode Command Line Tools.
>
> [!success] **The Resolution**
> Reinstall CommandLineTools using terminal:
>   ```bash
>   xcode-select --install
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 9: fatal: cannot run editor: No such file or directory</b></span></summary>

> [!bug] **Why it happens**
> Git's configured text editor binary is not installed or not present in your system PATH.
>
> [!success] **The Resolution**
> Correct the editor path configuration:
>   ```bash
>   git config --global core.editor nano
>   # Or if using VS Code:
>   git config --global core.editor "code --wait"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 10: warning: LF will be replaced by CRLF</b></span></summary>

> [!bug] **Why it happens**
> Files created on Unix systems (LF) are being added on a Windows environment (CRLF), or vice versa.
>
> [!success] **The Resolution**
> Configure standard autocrlf settings:
>   ```bash
>   # Windows:
>   git config --global core.autocrlf true
>   # Mac/Linux:
>   git config --global core.autocrlf input
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 11: fatal: configuration value '...' has multiple values</b></span></summary>

> [!bug] **Why it happens**
> A configuration key was duplicated in `.git/config` or `~/.gitconfig` instead of overridden.
>
> [!success] **The Resolution**
> Edit the file directly or remove duplicates using `--replace-all`:
>   ```bash
>   git config --global --replace-all user.email "correct.email@example.com"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 12: HTTPS authentication failing repeatedly after deprecation</b></span></summary>

> [!bug] **Why it happens**
> GitHub deprecated account passwords for HTTPS operations. You must use a Personal Access Token (PAT).
>
> [!success] **The Resolution**
> 1. Generate a PAT under GitHub Developer Settings.
>   2. When prompted for password, paste the PAT token instead.
>   3. Store it using a credential helper:
>      ```bash
>      git config --global credential.helper store
>      ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 13: ssh: Could not resolve hostname github.com</b></span></summary>

> [!bug] **Why it happens**
> Local DNS lookup failed to resolve the address, or you are offline.
>
> [!success] **The Resolution**
> * Check internet connection.
>   * Flush local DNS caches.
>   * Test connectivity: `ping github.com` or `curl -I https://github.com`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 14: error: unknown switch '...' on newer commands</b></span></summary>

> [!bug] **Why it happens**
> Your local Git installation version is out of date (older than v2.23).
>
> [!success] **The Resolution**
> Update your package manager:
>   ```bash
>   # Ubuntu:
>   sudo apt update && sudo apt install git
>   # macOS:
>   brew upgrade git
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 15: fatal: Out of memory, malloc failed during large clones</b></span></summary>

> [!bug] **Why it happens**
> The repository contains massive packfiles exceeding buffer limits.
>
> [!success] **The Resolution**
> Configure chunk limits or shallow clone:
>   ```bash
>   git config --global pack.windowMemory "100m"
>   git config --global pack.packSizeLimit "100m"
>   # Shallow clone only the latest commit:
>   git clone --depth 1 <repository-url>
>   ```

</details>

---

### 📂 2. Staging & Committing Mistakes (16-35)

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 16: Committed passwords or private credentials</b></span></summary>

> [!bug] **Why it happens**
> Failing to add `.env` or configurations to `.gitignore` before run.
>
> [!success] **The Resolution**
> 1. If NOT pushed: Reset and rewrite latest commit:
>      ```bash
>      git reset --soft HEAD~1
>      # Edit file to strip credential, add to .gitignore:
>      git commit -m "Clean commit without secrets"
>      ```
>   2. If pushed: **Rotate the secrets immediately.** Then use `git-filter-repo` to scrub history.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 17: Staging and committing huge binary files</b></span></summary>

> [!bug] **Why it happens**
> Accidental commit of databases, binaries, or media.
>
> [!success] **The Resolution**
> Un-track the file and commit changes:
>   ```bash
>   git rm --cached path/to/large-file
>   # To wipe completely from history:
>   git filter-branch --force --index-filter \
>     "git rm --cached --ignore-unmatch path/to/large-file" --prune-empty --tag-name-filter cat -- --all
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 18: Typo in the commit message of the most recent commit</b></span></summary>

> [!bug] **Why it happens**
> User typo.
>
> [!success] **The Resolution**
> Amend it:
>   ```bash
>   git commit --amend -m "Corrected and clean commit message"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 19: Making commits directly on the wrong branch</b></span></summary>

> [!bug] **Why it happens**
> Forgetfulness before committing.
>
> [!success] **The Resolution**
> If you haven't pushed:
>   ```bash
>   # 1. Create the target branch with your changes:
>   git branch feature-branch
>   # 2. Rewind main back to its previous state:
>   git reset --hard HEAD~1
>   # 3. Switch to the feature branch:
>   git switch feature-branch
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 20: Forgot to include a file in the last commit</b></span></summary>

> [!bug] **Why it happens**
> Human error.
>
> [!success] **The Resolution**
> Stage and amend:
>   ```bash
>   git add path/to/forgotten-file
>   git commit --amend --no-edit
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 21: Creating a completely blank commit message</b></span></summary>

> [!bug] **Why it happens**
> Leaving the message quotes empty.
>
> [!success] **The Resolution**
> Pass a non-empty message:
>   ```bash
>   git commit -m "Actual message details"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 22: Accidental commit of OS-specific metadata files (e.g. .DS_Store)</b></span></summary>

> [!bug] **Why it happens**
> Not ignoring system files globally.
>
> [!success] **The Resolution**
> Remove from cache and ignore globally:
>   ```bash
>   git rm --cached .DS_Store
>   # Add to your global gitignore:
>   echo ".DS_Store" >> ~/.gitignore_global
>   git config --global core.excludesfile ~/.gitignore_global
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 23: Git ignores a rule in .gitignore</b></span></summary>

> [!bug] **Why it happens**
> The file was already tracked before it was added to `.gitignore`. `.gitignore` only ignores *untracked* files.
>
> [!success] **The Resolution**
> Unstage the cached version:
>   ```bash
>   git rm --cached path/to/file
>   git commit -m "Stop tracking ignored file"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 24: Getting stuck in the Vim editor during a commit</b></span></summary>

> [!bug] **Why it happens**
> You did not specify the `-m` flag, so Git launched Vim to edit the commit message.
>
> [!success] **The Resolution**
> 1. Press `Esc` to ensure you are in Command mode.
>   2. Type `:wq` (write and quit) and press `Enter` to commit, or `:q!` to abort.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 25: Committing work under a wrong author name/email</b></span></summary>

> [!bug] **Why it happens**
> Global settings applied where local configurations were needed.
>
> [!success] **The Resolution**
> 1. Configure local overrides:
>      ```bash
>      git config --local user.email "company.email@work.com"
>      ```
>   2. Rewrite the latest commit:
>      ```bash
>      git commit --amend --reset-author --no-edit
>      ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 26: Accidental git add . staging files that were not ready</b></span></summary>

> [!bug] **Why it happens**
> Running broad add commands instead of specifying files.
>
> [!success] **The Resolution**
> Unstage them:
>   ```bash
>   git restore --staged path/to/file
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 27: Running git add for files containing conflict markers</b></span></summary>

> [!bug] **Why it happens**
> Staging conflict files before manually editing them to fix conflicts.
>
> [!success] **The Resolution**
> Open the files, search for conflict markers, fix the code, save, and stage again.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 28: Using the same commit message for consecutive changes</b></span></summary>

> [!bug] **Why it happens**
> Lack of descriptive commit hygiene.
>
> [!success] **The Resolution**
> Rewrite intermediate commit messages using interactive rebase:
>   ```bash
>   git rebase -i HEAD~3
>   # Change 'pick' to 'reword' next to the commits you want to change.
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 29: Committing build artifacts (e.g. dist/ or build/ directory)</b></span></summary>

> [!bug] **Why it happens**
> Missing build folders in `.gitignore`.
>
> [!success] **The Resolution**
> Remove folder from tracking and ignore:
>   ```bash
>   git rm -r --cached dist/
>   echo "dist/" >> .gitignore
>   git commit -m "Remove build artifacts and ignore them"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 30: Un-atomic commits (huge commits containing unrelated changes)</b></span></summary>

> [!bug] **Why it happens**
> Developing too fast without staging changes in groups.
>
> [!success] **The Resolution**
> Undo the commit but keep the files, then stage interactively:
>   ```bash
>   git reset HEAD~1
>   git add -p  # Choose hunks for feature A and commit, repeat.
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 31: fatal: empty ident name not allowed during commit</b></span></summary>

> [!bug] **Why it happens**
> Your user name or email parameters are empty string configs.
>
> [!success] **The Resolution**
> Re-configure Git details:
>   ```bash
>   git config --global user.name "Your Name"
>   git config --global user.email "email@example.com"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 32: warning: push.default is unset</b></span></summary>

> [!bug] **Why it happens**
> Git is asking for clarification on how branches should map to remote branches.
>
> [!success] **The Resolution**
> Set to simple matching:
>   ```bash
>   git config --global push.default simple
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 33: Commits to a submodule directory not tracked by the parent repository</b></span></summary>

> [!bug] **Why it happens**
> Submodule modifications must be committed inside the submodule folder first, and then the parent repository must commit the updated submodule commit pointer.
>
> [!success] **The Resolution**
> ```bash
>   cd path/to/submodule
>   git add . && git commit -m "Update submodule code"
>   cd ..
>   git add path/to/submodule
>   git commit -m "Update submodule reference pointer"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 34: Committing massive target files instead of symlinks</b></span></summary>

> [!bug] **Why it happens**
> Windows or macOS system configuration converted symlinks to actual files.
>
> [!success] **The Resolution**
> Enable symlink configuration:
>   ```bash
>   git config --global core.symlinks true
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 35: Storing absolute filepaths in configuration commits</b></span></summary>

> [!bug] **Why it happens**
> Absolute paths (like `/home/user/project/...`) are hard-coded in config files.
>
> [!success] **The Resolution**
> Replace absolute paths with relative paths (e.g. `./src/config...`) or use environment variables.

</details>

---

### 📂 3. Branching, Merging & Rebase Pitfalls (36-60)

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 36: fatal: A branch named '...' already exists.</b></span></summary>

> [!bug] **Why it happens**
> The branch name you chose is already in use.
>
> [!success] **The Resolution**
> Use force recreate or choose a different name:
>   ```bash
>   # Overwrite the existing branch:
>   git branch -f <branch-name>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 37: Merge conflict loop (conflicts reappear)</b></span></summary>

> [!bug] **Why it happens**
> Resolving conflicts without committing the final merge.
>
> [!success] **The Resolution**
> Ensure you complete the merge:
>   ```bash
>   git add resolved-file.txt
>   git commit -m "Merge branch-name"
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 38: git merge --abort fails</b></span></summary>

> [!bug] **Why it happens**
> You are trying to abort a merge when none is active, or you are in a rebase or cherry-pick conflict instead.
>
> [!success] **The Resolution**
> Check status:
>   ```bash
>   git status
>   # If in rebase:
>   git rebase --abort
>   # If in cherry-pick:
>   git cherry-pick --abort
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 39: fatal: rebase: Your local changes to the following files would be overwritten...</b></span></summary>

> [!bug] **Why it happens**
> You have uncommitted modifications that conflict with incoming rebase changes.
>
> [!success] **The Resolution**
> Stash, rebase, and restore:
>   ```bash
>   git stash
>   git rebase <target-branch>
>   git stash pop
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 40: Rebasing already pushed/shared commits</b></span></summary>

> [!bug] **Why it happens**
> Rebasing rewrites commit hashes. If others have based work on pushed commits, their parent commits vanish.
>
> [!success] **The Resolution**
> **Never rebase shared commits.** If you did this:
>   ```bash
>   # Undo the rebase by resetting to the remote branch state:
>   git reset --hard origin/main
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 41: error: cannot delete branch '...' checked out at '...'</b></span></summary>

> [!bug] **Why it happens**
> You cannot delete the branch you are currently on.
>
> [!success] **The Resolution**
> Switch away and delete:
>   ```bash
>   git switch main
>   git branch -d <branch-name>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 42: fatal: Cannot force update the current branch.</b></span></summary>

> [!bug] **Why it happens**
> Attempting to force update the checked-out branch using reference commands.
>
> [!success] **The Resolution**
> Switch away first, reset, or checkout:
>   ```bash
>   git switch main
>   git branch -f <target-branch> <commit-hash>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 43: Detached HEAD commits vanishing</b></span></summary>

> [!bug] **Why it happens**
> In a detached HEAD state, commits are not referenced by any branch. When you switch away, they become dangling.
>
> [!success] **The Resolution**
> Locate commits using reflog and save them on a branch:
>   ```bash
>   git reflog
>   # Find the hash of your detached commit (e.g. a1b2c3d)
>   git branch recovery-branch a1b2c3d
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 44: error: Your local changes to the following files would be overwritten by checkout...</b></span></summary>

> [!bug] **Why it happens**
> You have uncommitted modifications in files that are different in the target branch. Git protects you from losing them.
>
> [!success] **The Resolution**
> Stash modifications, switch, and apply:
>   ```bash
>   git stash
>   git switch <target-branch>
>   git stash pop
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 45: Merging the wrong branch (e.g., merging staging into feature branch)</b></span></summary>

> [!bug] **Why it happens**
> Incorrect branch names specified during merge.
>
> [!success] **The Resolution**
> Undo the merge commit immediately:
>   ```bash
>   git reset --hard HEAD~1
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 46: Wanting to exit/abort an interactive rebase</b></span></summary>

> [!bug] **Why it happens**
> Rebasing multiple commits triggered too many conflicts.
>
> [!success] **The Resolution**
> Abort the entire rebase operation:
>   ```bash
>   git rebase --abort
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 47: fatal: No rebase in progress?</b></span></summary>

> [!bug] **Why it happens**
> The rebase already finished, or you aborted it.
>
> [!success] **The Resolution**
> Check status using `git status` to verify current state.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 48: error: cherry-pick: Your local changes would be overwritten...</b></span></summary>

> [!bug] **Why it happens**
> Uncommitted changes are present in your workspace.
>
> [!success] **The Resolution**
> Stash changes or reset before cherry-picking:
>   ```bash
>   git stash
>   git cherry-pick <commit-hash>
>   git stash pop
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 49: Cherry-picked the wrong commit hash</b></span></summary>

> [!bug] **Why it happens**
> User copy-paste error.
>
> [!success] **The Resolution**
> Undo the cherry-pick commit:
>   ```bash
>   git reset --hard HEAD~1
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 50: Resolving merge conflicts incorrectly (deleting both code bases)</b></span></summary>

> [!bug] **Why it happens**
> Accidental deletion of code between the conflict markers.
>
> [!success] **The Resolution**
> Checkout the file to its pre-merge state and retry resolution:
>   ```bash
>   git checkout --merge path/to/conflict-file
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 51: Commit contains raw merge conflict markers</b></span></summary>

> [!bug] **Why it happens**
> Running `git add` and committing conflict files without checking for markers.
>
> [!success] **The Resolution**
> Search and clean the code, commit the fix, and remove markers.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 52: fatal: Refusing to merge unrelated histories</b></span></summary>

> [!bug] **Why it happens**
> You initialized a local repo and GitHub initialized a remote repo. Since they have no shared ancestor, Git blocks the merge.
>
> [!success] **The Resolution**
> Override the safety check:
>   ```bash
>   git merge origin/main --allow-unrelated-histories
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 53: fatal: No merge message; aborting commit.</b></span></summary>

> [!bug] **Why it happens**
> Leaving the merge commit editor message blank or commented out.
>
> [!success] **The Resolution**
> Provide a valid commit message in the editor window.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 54: Typos in branch names</b></span></summary>

> [!bug] **Why it happens**
> User typo.
>
> [!success] **The Resolution**
> Rename local and remote references:
>   ```bash
>   # Rename locally:
>   git branch -m feature-login
>   # If already pushed, delete remote branch and push corrected branch:
>   git push origin --delete featuer-login
>   git push -u origin feature-login
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 55: Nested branches (branching off stale feature branch)</b></span></summary>

> [!bug] **Why it happens**
> Forgetting to switch to `main` and pull updates before branching.
>
> [!success] **The Resolution**
> Rebase the branch onto `main`:
>   ```bash
>   git rebase --onto main <stale-parent-branch> feature-branch
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 56: Force pushing with --force overriding coworker commits</b></span></summary>

> [!bug] **Why it happens**
> Running `git push --force` blindly overwrites remote state.
>
> [!success] **The Resolution**
> Always use `--force-with-lease` to reject force push if remote branch has updates. To recover overwritten commits, ask your coworker for their local commit hashes and push them back.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 57: Editing files on the wrong branch</b></span></summary>

> [!bug] **Why it happens**
> Forgetting to switch branches.
>
> [!success] **The Resolution**
> Stash changes, switch, and apply:
>   ```bash
>   git stash
>   git switch -c new-feature-branch
>   git stash pop
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 58: fatal: Cannot rebase onto multiple branches.</b></span></summary>

> [!bug] **Why it happens**
> Specifying multiple branch names during the rebase command.
>
> [!success] **The Resolution**
> Specify exactly one target branch (e.g. `git rebase main`).

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 59: Merge conflict during a stash pop</b></span></summary>

> [!bug] **Why it happens**
> Changes in the stash conflict with updates made to the workspace since stashing.
>
> [!success] **The Resolution**
> Resolve conflicts manually, stage changes, and then delete the stash:
>   ```bash
>   git add resolved-file
>   git stash drop  # Manually drop the stash entry since pop failed to auto-drop it
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 60: Branching from a stale base branch</b></span></summary>

> [!bug] **Why it happens**
> Forgetting to pull first.
>
> [!success] **The Resolution**
> Fetch the latest commits and rebase your branch:
>   ```bash
>   git fetch origin
>   git rebase origin/main
>   ```

</details>

---

### 📂 4. Remote Synchronization & Syncing Mistakes (61-80)

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 61: error: failed to push some refs to '...'</b></span></summary>

> [!bug] **Why it happens**
> The remote repository has commits that you do not have locally.
>
> [!success] **The Resolution**
> Fetch and pull remote changes first, then push:
>   ```bash
>   git pull --rebase
>   git push
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 62: fatal: The current branch has no upstream branch.</b></span></summary>

> [!bug] **Why it happens**
> The branch was created locally and has no remote tracking counterpart.
>
> [!success] **The Resolution**
> Run push specifying origin and upstream tracking flags:
>   ```bash
>   git push -u origin <branch-name>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 63: fatal: 'origin' does not appear to be a git repository</b></span></summary>

> [!bug] **Why it happens**
> The remote remote-name `origin` was never added or was renamed.
>
> [!success] **The Resolution**
> Add remote configuration details:
>   ```bash
>   git remote add origin <url>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 64: error: src refspec ... does not match any</b></span></summary>

> [!bug] **Why it happens**
> The local branch name you specified does not exist. (For example, your local branch is named `master` or `Main` instead of `main`).
>
> [!success] **The Resolution**
> Check local branch names and correct the push command:
>   ```bash
>   git branch  # View active name
>   git push origin <correct-local-name>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 65: Pulled updates and triggered hundreds of unexpected conflicts</b></span></summary>

> [!bug] **Why it happens**
> Running `git pull` on a diverged branch instead of rebasing.
>
> [!success] **The Resolution**
> Abort the merge, check logs, and run rebase:
>   ```bash
>   git merge --abort
>   # Try rebasing instead:
>   git pull --rebase
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 66: fatal: Packfile is corrupt</b></span></summary>

> [!bug] **Why it happens**
> File transmission was interrupted or data is corrupted.
>
> [!success] **The Resolution**
> Clear git cache and retry download:
>   ```bash
>   git gc --prune=now
>   git fsck
>   # If failed, delete folder and re-clone.
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 67: Push rejected due to file size limits</b></span></summary>

> [!bug] **Why it happens**
> GitHub rejects files larger than 100MB to preserve infrastructure.
>
> [!success] **The Resolution**
> Install and use Git LFS (Large File Storage) for big binaries:
>   ```bash
>   git lfs install
>   git lfs track "*.zip"
>   # restage and commit.
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 68: fatal: remote end hung up unexpectedly over HTTPS</b></span></summary>

> [!bug] **Why it happens**
> The HTTPS post buffer is too small to handle massive changes.
>
> [!success] **The Resolution**
> Increase postBuffer size configuration:
>   ```bash
>   git config --global http.postBuffer 524288000 # 500MB buffer size
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 69: Pushing broken code to production main branch</b></span></summary>

> [!bug] **Why it happens**
> Not using PR guardrails or continuous integration (CI) tests.
>
> [!success] **The Resolution**
> Revert the broken commit immediately to restore service:
>   ```bash
>   git log --oneline  # Locate bad hash
>   git revert <bad-hash>
>   git push origin main
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 70: Tracked submodules showing up as "Modified" after a pull</b></span></summary>

> [!bug] **Why it happens**
> The submodule commit reference was updated on the remote, but your local files were not checked out.
>
> [!success] **The Resolution**
> Update submodules recursively:
>   ```bash
>   git submodule update --init --recursive
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 71: error: cannot lock ref on fetch</b></span></summary>

> [!bug] **Why it happens**
> Case-sensitivity mismatches between local filesystems and remote names (e.g. `feature/login` vs `Feature/login` conflict).
>
> [!success] **The Resolution**
> Prune remote branches:
>   ```bash
>   git remote prune origin
>   # Or run garbage collection to clean reference locks:
>   git gc --prune=now
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 72: fatal: fetch-pack: unable to write to status file</b></span></summary>

> [!bug] **Why it happens**
> Local hard drive is completely full or file permissions block writes.
>
> [!success] **The Resolution**
> Free up disk space or change file ownership:
>   ```bash
>   sudo chown -R $USER:$USER .git
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 73: Cloned repository is missing its submodules</b></span></summary>

> [!bug] **Why it happens**
> Standard cloning does not download submodule repositories automatically.
>
> [!success] **The Resolution**
> Clone recursively or initialize them manually:
>   ```bash
>   # In existing clone:
>   git submodule update --init --recursive
>   # In future clones:
>   git clone --recursive <url>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 74: Pushing local temporary branches to origin</b></span></summary>

> [!bug] **Why it happens**
> Running `git push origin --all`.
>
> [!success] **The Resolution**
> Clean up remote branches:
>   ```bash
>   git push origin --delete <temp-branch-name>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 75: error: failed to delete branch on remote: permission denied</b></span></summary>

> [!bug] **Why it happens**
> The branch is protected (e.g. `main` or `dev`) under repository settings, or you lack collaborator permissions.
>
> [!success] **The Resolution**
> Go to GitHub Repository Settings $\to$ **Branches**, disable protection temporarily, or request admin authorization.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 76: fatal: Invalid gitfile format</b></span></summary>

> [!bug] **Why it happens**
> The `.git` file inside a submodule or parent repository is corrupted or has syntax errors.
>
> [!success] **The Resolution**
> Inspect and repair the text contents of the `.git` file to point to the correct absolute directory of the submodule.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 77: Connection timeout over weak WiFi during fetch</b></span></summary>

> [!bug] **Why it happens**
> SSH network socket timeouts.
>
> [!success] **The Resolution**
> Configure keepalive parameters:
>   ```bash
>   echo "ServerAliveInterval 60" >> ~/.ssh/config
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 78: Committing and pushing local configuration values</b></span></summary>

> [!bug] **Why it happens**
> Not tracking configuration parameters in environment variables.
>
> [!success] **The Resolution**
> Undo the commit, replace values with `process.env.PORT` or similar, and use `.env` files added to `.gitignore`.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 79: Pulling changes with outstanding local uncommitted modifications</b></span></summary>

> [!bug] **Why it happens**
> Local edits conflict with changes made on the remote.
>
> [!success] **The Resolution**
> Stash, pull, and pop:
>   ```bash
>   git stash
>   git pull --rebase
>   git stash pop
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 80: fatal: Protocol ... not supported on clone</b></span></summary>

> [!bug] **Why it happens**
> Copy-paste error included trailing whitespace or HTML characters in the clone URL.
>
> [!success] **The Resolution**
> Re-copy the clone URL and ensure no spaces are present:
>   ```bash
>   git clone https://github.com/user/repo.git
>   ```

</details>

---

### 📂 5. Advanced Mistakes & Recovery (81-95)

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 81: Accidentally ran git reset --hard and lost local changes</b></span></summary>

> [!bug] **Why it happens**
> `--hard` wipes the index and working directory modifications.
>
> [!success] **The Resolution**
> * **If files were committed before**: Look up reflog and restore:
>     ```bash
>     git reflog  # Find the hash before reset
>     git reset --hard HEAD@{1}
>     ```
>   * **If files were NEVER committed or staged**: Check your IDE's local undo history cache (e.g. VS Code local history) to restore files.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 82: Running git stash clear accidentally</b></span></summary>

> [!bug] **Why it happens**
> Running clear instead of drop.
>
> [!success] **The Resolution**
> Use the filesystem check tool to identify unreachable commits:
>   ```bash
>   git fsck --unreachable | grep commit
>   # Check each dangling commit:
>   git show <commit-hash>
>   # Once found, apply it:
>   git stash apply <commit-hash>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 83: fatal: Reflog is empty</b></span></summary>

> [!bug] **Why it happens**
> The repository is newly cloned (clones don't download reflog data) or reflog was manually purged.
>
> [!success] **The Resolution**
> You cannot recover history using reflog in this case. Use `git fsck --lost-found` to check for loose commit files in the database.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 84: Accidentally deleted local branch containing unmerged changes</b></span></summary>

> [!bug] **Why it happens**
> Forced delete.
>
> [!success] **The Resolution**
> Find the last commit on the deleted branch using reflog:
>   ```bash
>   git reflog  # Find the commit hash for the branch tip
>   git branch <branch-name> <commit-hash>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 85: Hard resetting to the wrong commit hash</b></span></summary>

> [!bug] **Why it happens**
> Typo in commit hash.
>
> [!success] **The Resolution**
> Check reflog and reset back to the correct HEAD position:
>   ```bash
>   git reflog
>   git reset --hard HEAD@{1}
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 86: error: bad index file (Corrupted index)</b></span></summary>

> [!bug] **Why it happens**
> System crash or power outage corrupted the binary `.git/index` file.
>
> [!success] **The Resolution**
> Safe to delete the index file and rebuild it:
>   ```bash
>   # Delete index:
>   rm .git/index
>   # Rebuild index from current working directory:
>   git reset
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 87: Executable file permission bit changes tracked as modifications</b></span></summary>

> [!bug] **Why it happens**
> You are working across Windows and Linux filesystems, which handles file permission bits differently.
>
> [!success] **The Resolution**
> Tell Git to ignore file permission changes:
>   ```bash
>   git config core.filemode false
>   # Apply globally:
>   git config --global core.filemode false
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 88: Changing folder name case on case-insensitive filesystems</b></span></summary>

> [!bug] **Why it happens**
> The default operating system filesystem is case-insensitive, so Git does not detect the rename.
>
> [!success] **The Resolution**
> Perform a two-step rename:
>   ```bash
>   git mv Folder folder_temp
>   git mv folder_temp folder
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 89: Corrupted .git repository objects</b></span></summary>

> [!bug] **Why it happens**
> Hardware write failure or memory corruption.
>
> [!success] **The Resolution**
> 1. Back up your changes.
>   2. Re-clone the repository from the remote server.
>   3. Copy your local changes back into the clean clone.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 90: Lost files after running git checkout .</b></span></summary>

> [!bug] **Why it happens**
> Checkout discards unstaged modifications.
>
> [!success] **The Resolution**
> This cannot be recovered using Git. Check your IDE's local undo history cache.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 91: fatal: pathspec '...' did not match any files</b></span></summary>

> [!bug] **Why it happens**
> The file path specified is misspelled or does not exist in the repository.
>
> [!success] **The Resolution**
> Double-check the filename or path directory structure.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 92: fatal: index-pack failed on clone</b></span></summary>

> [!bug] **Why it happens**
> Slow network or memory exhaustions.
>
> [!success] **The Resolution**
> Clone with depth parameters:
>   ```bash
>   git clone --depth 1 <url>
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 93: Dangling commits bloating the repository</b></span></summary>

> [!bug] **Why it happens**
> Orphaned commits from interactive rebases are still cached.
>
> [!success] **The Resolution**
> Run garbage collection forcefully:
>   ```bash
>   git reflog expire --expire=now --all
>   git gc --prune=now
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 94: Accidentally deleting release tags locally</b></span></summary>

> [!bug] **Why it happens**
> Running delete commands instead of branch prune.
>
> [!success] **The Resolution**
> Pull tags back from remote repository:
>   ```bash
>   git fetch --tags
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 95: Modifying files directly inside .git/ folder</b></span></summary>

> [!bug] **Why it happens**
> Editing database files manually.
>
> [!success] **The Resolution**
> Re-clone the repository and copy changes over.

</details>

---

### 📂 6. GitHub Actions & CI/CD Failures (96-100)

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 96: GitHub Actions failing with unset secrets</b></span></summary>

> [!bug] **Why it happens**
> Secrets referenced in `.github/workflows/deploy.yml` (e.g. `${{ secrets.AWS_KEY }}`) were not added under Repository Settings $\to$ Secrets.
>
> [!success] **The Resolution**
> Navigate to GitHub Settings $\to$ **Secrets and Variables** $\to$ **Actions**, and add the secrets.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 97: Trigger loop: Action pushes and triggers itself</b></span></summary>

> [!bug] **Why it happens**
> The workflow triggers on push events, and inside the workflow steps, the runner pushes code using the default `GITHUB_TOKEN`.
>
> [!success] **The Resolution**
> Bypass push triggers by adding filter tags to the commit message:
>   ```yaml
>   # In workflow trigger:
>   on:
>     push:
>       branches:
>         - main
>       paths-ignore:
>         - 'dist/**' # Ignore changes in dist folder
>   ```
>   Alternatively, use `[skip ci]` in the automated commit message.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 98: Resource not accessible by integration in Actions</b></span></summary>

> [!bug] **Why it happens**
> The default `GITHUB_TOKEN` permissions are restricted to read-only.
>
> [!success] **The Resolution**
> Configure write permissions in the workflow file:
>   ```yaml
>   permissions:
>     contents: write
>     pull-requests: write
>   ```

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 99: PR blocked by deleted or missing status check</b></span></summary>

> [!bug] **Why it happens**
> The branch protection rules require a status check that was renamed or deleted from the GitHub Actions configuration.
>
> [!success] **The Resolution**
> Go to Repository Settings $\to$ **Rulesets** (or Branch Protection), locate the required checks list, and delete the obsolete check name.

</details>

<details>
<summary><span style="font-size: 1.1em; color: #d32f2f;"><b>❌ Error 100: Secret scanning blocks push containing false positive credentials</b></span></summary>

> [!bug] **Why it happens**
> You are pushing a mockup key or example token that matches regex patterns.
>
> [!success] **The Resolution**
> Bypass using the CLI bypass flag or mark it as a false positive in GitHub settings. Alternatively, modify the string to break the regex pattern.

</details>

---

## 🚀 GitHub Actions CI/CD Workflows
GitHub Actions allows you to automate workflows directly inside your repository. Workflows are defined using YAML files under `.github/workflows/`.

### Core Workflow Concepts:
* **Workflow:** An automated procedure added to your repository. Made of one or more jobs.
* **Events:** Triggers that start a workflow (e.g. `push`, `pull_request`, `release`).
* **Jobs:** A set of steps running on a specific runner (e.g. `ubuntu-latest`).
* **Steps:** Individual commands or actions to execute.

### Example Workflow: `.github/workflows/ci.yml`
```yaml
name: Continuous Integration

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  build-and-test:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout repository source
      uses: actions/checkout@v3

    - name: Set up Node.js environment
      uses: actions/setup-node@v3
      with:
        node-version: '18'
        cache: 'npm'

    - name: Install project dependencies
      run: npm ci

    - name: Run test suite
      run: npm test
```
