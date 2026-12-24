# Python-GitHub-Practical

## 1. Project Introduction

`Python-GitHub-Practical` is a beginner-friendly Software Engineering practical project for **Debre Berhan University**. It demonstrates how to write modular Python functions, test them with `pytest`, manage multiple Git email identities, work with feature branches and Pull Requests on GitHub, and intentionally create and resolve a Git merge conflict using **Visual Studio Code** and **Windows PowerShell**.

---

## 2. Project Objectives

By completing this project, you will learn how to:

1. Create and connect a local project to a GitHub repository.
2. Configure and switch between two different Git author email identities.
3. Write simple Python functions (`add`, `multiply`, `subtract`) and unit tests with `pytest`.
4. Create feature branches, push them to GitHub, and open, review, and merge Pull Requests.
5. Intentionally generate a Git merge conflict across two branches and resolve it cleanly.

---

## 3. Project Structure

```text
Python-GitHub-Practical/
│
├── addition.py
├── subtraction.py
├── test_addition.py
├── test_subtraction.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 4. Installation Requirements

Before running the project in **PowerShell** inside **Visual Studio Code**, make sure you have:

1. **Python 3.10 or newer** installed (check "Add Python to PATH" during installation, or install via PowerShell):
   ```powershell
   winget install Python.Python.3.12
   ```
   Verify Python is installed:
   ```powershell
   python --version
   ```
2. **Git** installed:
   ```powershell
   git --version
   ```
3. **Visual Studio Code** with a PowerShell terminal (`Ctrl + ~`).
4. A **GitHub account** (for remote repository, Pull Requests, and branches).

---

## 5. How to Install `pytest`

Open PowerShell in the project folder (`Python-GitHub-Practical`) and run:

### Option A: Install directly using `requirements.txt`

```powershell
python -m pip install -r requirements.txt
```

### Option B: Install inside a virtual environment (recommended)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Verify `pytest` is installed:

```powershell
pytest --version
```

---

## 6. How to Run the Python Files

Run each Python module directly from PowerShell:

```powershell
python addition.py
python subtraction.py
```

---

## 7. How to Execute Unit Tests

Run all unit tests using `pytest`:

```powershell
pytest
```

For detailed test output (showing each test function name and pass/fail status):

```powershell
pytest -v
```

To run only one test file:

```powershell
pytest test_addition.py -v
pytest test_subtraction.py -v
```

---

## 8. Step-by-Step Practical Guide (Questions 5–8)

> **Email Note:** Verify your exact email spelling before committing so GitHub links commits to your account:
> - First email: `jonathencommingjona@gmail.com` (check spelling — avoid trailing typos like `.coma`)
> - Second email: `yoniy5006@gmail.com`

---

### Question 5: GitHub Repository and Two Email Identities

#### Step 1: Create a GitHub Repository
1. Log in to GitHub and click **New** (or the `+` icon -> **New repository**).
2. Name the repository `Python-GitHub-Practical`.
3. Keep it **Public** (or Private if required by your instructor) and click **Create repository**.
4. Copy the repository URL, e.g. `https://github.com/<your-username>/Python-GitHub-Practical.git`.

If you have not initialized or connected the local folder yet:
```powershell
git init
git branch -M main
git remote add origin https://github.com/<your-username>/Python-GitHub-Practical.git
```
*(If you already cloned `https://github.com/yoni90m/Python-GitHub-Practical.git`, `origin` and `main` are already configured.)*

#### Step 2: Configure the First Git Email Identity
```powershell
git config user.name "Jonathan"
git config user.email "jonathencommingjona@gmail.com"
```
- `git config user.name` sets the author name for commits in this repository.
- `git config user.email` sets the author email for commits in this repository.

#### Step 3: Commit `addition.py` Using the First Email
Make sure `addition.py` contains:
```python
def add(a, b):
    return a + b
```
Then stage and commit:
```powershell
git add addition.py
git commit -m "Add addition function using first email"
```
- `git add addition.py` places `addition.py` in the staging area for the next commit.
- `git commit -m "..."` saves a snapshot of staged files with a descriptive message.

#### Step 4: Switch to the Second Git Email Identity
```powershell
git config user.name "yonatan zeleke"
git config user.email "yoniy5006@gmail.com"
```
Verify the active identity:
```powershell
git config user.email
```

#### Step 5: Create `test_addition.py` and Run `pytest`
`test_addition.py` includes positive and negative number test cases (for example, `add(2, 3) == 5` and `add(-4, -6) == -10`).
Run tests:
```powershell
pytest -v
```
Commit `test_addition.py` using the second email:
```powershell
git add test_addition.py
git commit -m "Add pytest unit tests for addition using second email"
```

#### Step 6: Push Both Contributions to GitHub
```powershell
git push -u origin main
```
- `git push -u origin main` uploads your local `main` commits to the `origin` remote on GitHub and links local `main` to `origin/main`.

#### Step 7: Verify the Two Different Email Identities in Commit History
```powershell
git log --pretty=format:"%h - %an <%ae> : %s"
```
- `%h` shows the short commit hash, `%an` shows the author name, `%ae` shows the author email, and `%s` shows the commit message. You will see both email addresses listed in the output.

---

### Question 6: Pull Request and Merge

#### Step 1: Create and Switch to `feature-addition`
```powershell
git checkout -b feature-addition
```
- `git checkout -b feature-addition` creates a new branch named `feature-addition` and switches to it.

#### Step 2: Add Multiplication Function to `addition.py`
Add `multiply(a, b)` inside `addition.py` and test it with `pytest -v`.

#### Step 3: Commit and Push the Branch to GitHub
```powershell
git add addition.py test_addition.py
git commit -m "Add multiply function and tests on feature-addition"
git push -u origin feature-addition
```

#### Step 4: Create, Review, and Merge the Pull Request on GitHub
1. **Create Pull Request:** Open your repository on GitHub. Click **Compare & pull request** (or go to **Pull requests** -> **New pull request**). Set **base** to `main` and **compare** to `feature-addition`, enter a title and description, and click **Create pull request**.
2. **Review Pull Request:** Open the **Files changed** tab on the PR page to inspect every added and modified line (`+` green lines). Confirm the code is clean and tests pass.
3. **Merge Pull Request:** Click **Merge pull request** -> **Confirm merge** to merge `feature-addition` into `main`.
4. **Update Local `main`:**
   ```powershell
   git checkout main
   git pull origin main
   ```
   - `git checkout main` switches back to your `main` branch.
   - `git pull origin main` downloads the merged PR changes from GitHub to your local `main`.

---

### Question 7: Subtraction Function and Unit Tests

#### Step 1: Configure the Second Email Identity
```powershell
git config user.name "yonatan zeleke"
git config user.email "yoniy5006@gmail.com"
```

#### Step 2: Create Branch `feature-subtraction`
```powershell
git checkout -b feature-subtraction
```

#### Step 3: Implement `subtraction.py` and `test_subtraction.py`
- `subtraction.py` defines `subtract(a, b)` returning `a - b`.
- `test_subtraction.py` contains pytest test cases for positive numbers, negative numbers, and zero.

#### Step 4: Execute the Tests
```powershell
pytest test_subtraction.py -v
```

#### Step 5: Commit Both Files and Push to GitHub
```powershell
git add subtraction.py test_subtraction.py
git commit -m "Add subtraction function and pytest unit tests"
git push -u origin feature-subtraction
```

---

### Question 8: Branches and Merge Conflict

#### Step 1: Start from an Updated `main` Branch
```powershell
git checkout main
git pull origin main
```

#### Step 2: Create `branch-one` and Modify `add(a, b)`
```powershell
git checkout -b branch-one
```
Edit `add(a, b)` in `addition.py` (for example, add validation or logging):
```python
def add(a, b):
    """Return the sum of two numbers (branch-one)."""
    return a + b
```
Commit and push `branch-one`:
```powershell
git add addition.py
git commit -m "Update add function in branch-one"
git push -u origin branch-one
```

#### Step 3: Switch Back to `main`, Create `branch-two`, and Modify `add(a, b)` Differently
```powershell
git checkout main
git checkout -b branch-two
```
Edit the **same lines** of `add(a, b)` in `addition.py` differently (for example, `return float(a + b)` or a different docstring/body):
```python
def add(a, b):
    """Return the addition result of a and b (branch-two)."""
    result = a + b
    return result
```
Commit and push `branch-two`:
```powershell
git add addition.py
git commit -m "Update add function differently in branch-two"
git push -u origin branch-two
```

#### Step 4: Merge `branch-one` into `main`
```powershell
git checkout main
git merge branch-one
```
This succeeds cleanly (fast-forward or clean merge).

#### Step 5: Merge `branch-two` into `main` to Trigger a Merge Conflict
```powershell
git merge branch-two
```
Git stops and prints a message similar to:
```text
Auto-merging addition.py
CONFLICT (content): Merge conflict in addition.py
Automatic merge failed; fix conflicts and then commit the result.
```

#### Step 6: Identify the Conflict and Understand Conflict Markers
Run `git status` to see unmerged files (`both modified: addition.py`). Open `addition.py` in VS Code. Git inserts markers around the conflicting lines:
- `<<<<<<< HEAD`: Start of the version currently on `main` (from `branch-one`).
- `=======`: Separator dividing the two conflicting versions.
- `>>>>>>> branch-two`: End of the incoming version from `branch-two`.

#### Step 7: Resolve the Conflict, Test, Commit, and Push
1. Edit `addition.py` to remove all conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) and keep clean, valid Python code:
   ```python
   def add(a, b):
       """Return the sum of two numbers."""
       return a + b
   ```
2. Run `pytest -v` to confirm all tests pass.
3. Stage, commit, and push the resolved `main` branch:
   ```powershell
   git add addition.py
   git commit -m "Resolve merge conflict in addition.py between branch-one and branch-two"
   git push origin main
   ```
