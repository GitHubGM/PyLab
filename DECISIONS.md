# Implementation decisions

- English, Kazakh and Russian editions share one browser language setting. First visits use English. Per-week files contain translated course text and learner-visible test labels. The executable examples, interfaces, test inputs, expected values and scoring rules are common to all three editions. Stored grading results can be displayed in another language without running the submission again.
- The application keeps its established Docker resource names, database, queue, session cookie and request headers for compatibility with existing deployments.
- The default Compose site is local HTTPS with a self-signed certificate so secure cookies work in development. Production supplies its own TLS termination.
- Every week has four equally weighted practice exercises and one lab. Within each exercise cases have equal weight. Results are rounded only after totaling weights and applying the late penalty. The submission stores the effective penalty calculated against its deadline at admission.
- Early weeks use tiny supplied function headers as input/output adapters. Students fill in expressions and statements before the formal treatment of functions. Week 14 injects offline HTTP responses.
- The requirements export includes resolved wheel versions. Each installation produces a separately named, persistent Docker volume, retained for exact regrading. Backups and retention are administrator operations.
- One active operation per student and at most three outstanding jobs. Disposable containers are named and labeled for recovery. An example run uses the same isolation as an assignment.
- The repository started empty. Course validation may execute only checked-in instructor fixtures locally. Student execution always requires Docker.
- Week 13 students declare the inputs and expected results used by their parametrized pytest module. The trusted grader checks the assertions independently, then runs that module in fresh containers on baseline and mutant observations. Only the selected input/output observations cross into the sandbox.
- The process-limit regression uses at most forty short-lived children to exercise a 32-process ceiling. This tests exhaustion without using a recursively replicating program.
