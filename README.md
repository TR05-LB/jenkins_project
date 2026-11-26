# Lab 10 Jenkins Python CI/CD

**Taha Ramadan**

The `Python-CI-CD` Jenkins job builds the `main` branch of this repository using
[Jenkinsfile_Taha_Ramadan](Jenkinsfile_Taha_Ramadan). The app prints
`Hello, World from Taha Ramadan!` when run as a script. The tests check that
greeting, a second name, and the script entry point.

## Jenkins setup

Jenkins 2.580.3 ran locally in Docker with Python 3.13.5. Git, Pipeline, SSH Agent,
Workspace Cleanup, and JUnit were installed. The job uses **Pipeline script from
SCM**, Git, branch `*/main`, and script path `Jenkinsfile_Taha_Ramadan`. Deploy
installs the app locally inside Jenkins, so it needs no remote credentials.

## Pipeline changes

| Stage | What it does |
| --- | --- |
| Setup | Creates a Python virtual environment and installs the pinned dependencies. |
| Lint | Checks the app, deployment script, and tests with flake8. |
| Test | Runs pytest and publishes the JUnit report in Jenkins. |
| Coverage | Runs the tests under coverage.py and produces text, XML, and HTML reports for `app.py`. |
| Security Scan | Runs Bandit on `app.py` and `deploy.py` and saves its JSON report. |
| Deploy | Stages the app, verifies the greeting, and replaces the installed script at `${JENKINS_HOME}/lab10-deployment/app.py`. Jenkins then runs the installed script. |

Jenkins archives the reports before cleaning the build workspace. The deployment
directory is outside the workspace, so cleanup preserves the installed script.

## Build results

| Exercise | Jenkins build | Revision | Result |
| --- | --- | --- | --- |
| Part 3 | [#1 console log](evidence/jenkins-build-1.txt) | `6e73f3c` | **SUCCESS**. Setup, Lint, Test, and Deploy ran. All 3 tests passed. |
| Part 4 | [#2 console log](evidence/jenkins-build-2.txt) | `4a6d042` | **SUCCESS**. All 6 stages ran. All 3 tests passed, app coverage was 100% (4 of 4 statements), and Bandit reported 0 findings. |

The deployed script printed `Hello, World from Taha Ramadan!` in build #2.
