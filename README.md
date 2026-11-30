# KodDapter

A self-hosted Python course in English, Kazakh and Russian with a browser editor, independent student environments and automatic grading. Fifteen weeks include 15 lectures, 60 practice exercises and 15 labs. Each week awards 10 practice points and 20 lab points, for a course total of 450.

## Start the platform

Use Docker Engine with **Linux containers**, Compose v2 and access to Docker Hub, PyPI and npm for the initial build. GNU Make is convenient. The commands below also show the underlying Compose operations. Run them in the project directory.

On Ubuntu Server, install Docker Engine and the Compose plugin from [Docker’s apt repository](https://docs.docker.com/engine/install/ubuntu/#install-using-the-apt-repository). KodDapter requires `no-new-privileges` for student containers. Canonical documents a [Docker Snap limitation](https://github.com/canonical/docker-snap#usage) with that setting. On affected hosts the sandbox image can print its Python version at startup, while student runs fail with `exec /usr/local/bin/python: operation not permitted`. The confirming kernel audit entry contains `operation="exec"`, `info="no new privs"`, `profile="snap.docker.dockerd"`, and `target="docker-default"`.

```sh
cp .env.example .env
# Edit .env and replace all four example secrets.
docker compose up --build -d
docker compose run --rm seed
```

On PowerShell use `Copy-Item .env.example .env` for the first command. Use passwords of 12–128 characters. Open [KodDapter on localhost](https://localhost:8443). The local site uses a self-signed development certificate. The seed creates the accounts **teacher** and **demo** with the passwords in your environment, and installs the course allowlist. Running the seed again preserves existing accounts and teacher edits. The API applies Alembic migrations during startup. PostgreSQL and Redis use named volumes. The sandbox image build service exits successfully after printing its Python version.

## Student guide

Choose English, Kazakh or Russian in the header before or after signing in. The choice applies to the syllabus, lectures, practice and lab instructions, public test names and hidden-test categories. Your browser starts in English and remembers your selection for the next visit. Copy function names, example inputs and expected values exactly as shown. Each language edition uses the same Python interfaces and grading rules.

Register or sign in. Open a lecture from Course overview, execute Python examples, then mark it read. The example runner uses the week's **practice** environment. A lecture example using input() expects a line of standard input. Its example control accepts that input. Install any third-party imports in the practice workspace before running its lecture examples.

Open Practice or Lab. The task page specifies inputs, return values, edge cases and examples. The starter has a small direct-run entry point. Edit main.py and add other Python or data files as needed. The editor saves after a short pause. A revision conflict protects a newer draft opened in another tab. Reload before editing again.

- **Run** executes main.py with the text in Standard input. The console displays output and errors.
- **Check** runs public cases. Expand individual rows for expected and received values or error details.
- **Submit** saves an immutable copy of the code and its package environment, then runs public and hidden cases. Hidden cases reveal category and pass/fail only.
- **Reset** asks for confirmation and restores the original starter files. Submission history retains earlier attempts. Download ZIP exports the current saved workspace.
- **Libraries** searches the allowlist by exact normalized package name. Leave version blank for the approved pin. Install or uninstall rebuilds the complete environment and displays pip output. Export requirements.txt records installed versions, including resolved dependencies. Request an unlisted distribution by name and exact numeric version.
- **My progress** shows the best submitted score for each work. Unlimited checks carry no score. A late penalty applies multiplicatively to that submission's earned points. A failed infrastructure job has no score.

## Teacher guide

Open the teacher dashboard to create, enable or disable student accounts and toggle self-registration. Inspect all submissions, page through older entries, inspect snapshots or request an independent regrade. Regrades preserve the student's original package volume and applied penalty. Best-score reporting includes completed regrades. Export gradebook CSV returns one row per student and one column per assignment plus the total.

Set a deadline for a particular practice or lab using local browser time. The server stores UTC. Empty dates remove deadlines. The default late penalty is zero. Manage pinned packages under Package allowlist and review student requests. Approving a request sets that exact release as the approved pin for future installs. Existing environments continue to work. An installation with an obsolete direct pin must update or remove it before rebuilding.

## Verification

```sh
make test
make validate-course
cd frontend
npm install
npx playwright install chromium
TEACHER_PASSWORD='your-seeded-teacher-password' npx playwright test
```

Run tests against a dedicated stack. The live resource-limit suite launches disposable containers and the browser test creates a uniquely named student with a real package volume. For environments without Make, run `docker compose run --rm -e PYLAB_LIVE_RUNNER=1 validator python -m pytest -q tests`, `docker compose run --rm -e PYLAB_LIVE_SANDBOX=1 runner python -m unittest discover -s tests -v`, `docker build --target test frontend`, and `docker compose run --rm validator`. The GitHub Actions workflow also installs and exercises Chromium.

The curriculum validator runs only version-controlled instructor examples and reference/starter fixtures. With Python 3.12 and the dependencies from requirements.txt and course-requirements.txt installed locally, use `python scripts/validate_course.py` or select a batch by number, e.g. `python scripts/validate_course.py 7 8 9`. Keep uploaded student files out of this workflow.

## Course authoring

The API discovers week folders by their numeric prefix. Each meta.yaml contains title, objectives, points, required package pins and the time limit in seconds. Each lecture contains standalone fenced Python examples. Practice and lab each have a task.md, starter/, solution/, tests_public/cases.json and tests_hidden/cases.json.

For each week, keep the English source in those files and add the Kazakh and Russian editions under `i18n/kk/` and `i18n/ru/`. Each edition has five files:

- `meta.json` contains the translated title and learning objectives in syllabus order.
- `lecture.md`, `practice.md` and `lab.md` contain the corresponding teaching materials. Preserve fenced Python examples and the signatures and literal data in inline code.
- `labels.json` maps that week's English public test names and test categories to translated display text. Hidden tests disclose only their category and outcome. Keep all grader definitions in their original test directories.

After editing a week, validate its editions together, for example with `python scripts/validate_course.py 9`. The validator checks the translated sections, runnable examples, inline literals, and test label coverage alongside the original reference and starter solutions.

Each ordinary case has a descriptive name, category, function, JSON array of positional args, expected JSON value and positive weight. Reference and starter files use the same function names. Each function is called in a fresh sandbox and must return a JSON-compatible value. Numeric comparisons use relative and absolute tolerances of 1e-8. JSON booleans remain distinct from numbers. A practice exercise earns one quarter of its week's practice points. A lab distributes its points across the supplied case weights. Week 13 also accepts a variant name for evaluating a student's parametrized pytest cases against the published billing contract and deliberately broken behaviors. The worker validates declared expectations independently. It also re-runs the submitted pytest module on observed outputs for its declared inputs, requiring a green baseline and assertion failures on mutants. The sandbox never receives the instructor implementation.

To add a week, create the same layout, write the objectives and original lecture, four practice interfaces and one larger lab. Specify every boundary in task.md. Include at least three cases per practice exercise and ten per lab, at least forty percent hidden in each lab. Run the validator with the new week number. To lengthen the course beyond fifteen weeks, also update the full-course test, validation range, progress denominator and dashboard assignment selector. New packages need compatible pins in both the seed and validation image.

## Operations, backup and deployment

See [the architecture note](ARCHITECTURE.md) for the trust boundaries and [design decisions](DECISIONS.md) for the course and scoring choices. Only the runner receives the Docker socket. Keep it on a dedicated Linux VM and daemon before accepting untrusted traffic. Use a trusted TLS certificate, a private service network, strong secrets, regular OS and image updates, resource monitoring and disk retention. The development web binding listens only on loopback. Never expose PostgreSQL, Redis, the runner or the installer proxy publicly.

Check service state with `docker compose ps -a` and inspect `docker compose logs api dispatcher worker runner`. A job stuck after a worker crash is reconciled by the dispatcher when RQ marks it failed. Failed sandbox cleanup can leave labeled containers on the runner host. Inspect `docker ps -a --filter label=pylab.disposable=1` and remove only verified inactive containers. Apply an infrastructure-wide storage quota and retain environment volumes for as long as historical regrades are needed.

For a consistent backup, stop new submissions and drain queued work, then stop api, dispatcher and worker. Use `docker compose exec -T db pg_dump -U pylab -Fc pylab > pylab.dump` in a shell supporting binary-safe redirection. Back up every volume listed by `docker volume ls --filter label=pylab.environment=1` using the host's volume snapshot facility, preserving its exact name. Save the deployment version and protect .env separately. Restart the stopped services after the backup.

Restore into an isolated deployment using the matching release. Start only the database service against an empty data volume before restoring the dump. Restore the environment volumes under their original names, restore the dump with `docker compose exec -T db pg_restore -U pylab -d pylab < pylab.dump`, run migrations and start the services. Verify one historical submission, its environment and the exported gradebook before switching traffic. Redis is a delivery mechanism. With a drained queue, PostgreSQL and the package volumes contain the durable student records.

After changing Docker installations, verify the runner using its normal container restrictions from the project directory:

```sh
docker compose exec -T runner python -c 'from engine import run; print(run({"payload":{"files":{"main.py":"print(2 + 2)"}}}))'
```

Expect `status` to be `ok`, `out` to contain `4\n`, and `err` to be empty. Run the same example from a student workspace to verify the queue and browser path.
