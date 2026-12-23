---
name: fpf-build-to-development
description: "Finish a feature under Feature Promotion Flow: test it, have its code reviewed and the findings answered, merge it into development by pull request, and rework it. Use when a feature's code is written, when its own tests pass, when a code review comes back, when a pull request into development shows a conflict, or when asked whether a feature is ready for stage."
---

# Build a feature to `development`, and make it ready for `stage`

The method these steps belong to is in the `feature-promotion-flow` skill; load it first if it is not loaded. These are steps 1 to 4 of the testing process in its table, which says what starts each one.

## The fast standard

- Work the user has said to work is built, code reviewed and merged into `development` without waiting for a plan to be approved. A standing instruction ("work the backlog") is enough. The exception is work where a wrong call would be costly after it is merged: new behavior nobody has asked for, a change to a format or a schema that other features depend on, anything that cannot be undone, and anything that contradicts a recorded decision. That waits for a plan the user approves.
- Several agents may work at once, each on its own piece of work, its own branch and its own folder. How refining, building and release testing are set up to run side by side is under "Working in parallel" in the reasons for the flow, `reference/why.md` in the `feature-promotion-flow` skill.
- A lower standard means the features on `development` have not been run together in full: after each merge only its build, its linter and the tests the merged feature shares with another unreleased feature there are run (step 3), and the release is proved on `stage`. It does not mean placeholders, stubs or unfinished work.
- Say what the work is: built and on `development`. Do not call it verified.
- **Before the project's first release, `foundation` takes the place of `development`, and of `main` in the pulls** (under "Before the first release: the foundation" in the `feature-promotion-flow` skill): the feature pulls `origin/foundation` at step 1 and before its merge, and step 4's pull request is into `foundation`. The bar for `stage` is checked at the first release, without the check that a feature stands alone.

## Steps 1 and 2: pull `main`, then test the feature

1. **Pull `main` into the feature before it is first tested** (`git fetch origin`, then `git merge origin/main`, in the feature's folder), so that it is tested on what is released.
2. **Commit the feature's code and run all of its own tests in its own folder:** the tests that name its scenarios. Note the commit they were run on. They pass before anything else here.

Write each scenario's test first, from the scenario's words, and see it fail before writing the code that makes it pass. While the code is being written, run only the tests of the scenarios the change touches, with a quick build; the feature's whole set is run here, once, when the code is ready for review. The project's whole suite is never run for a feature or for a merge: it is run on `stage`, in step 7 of the `fpf-release` skill. Prove each scenario at the lowest layer that can prove it: a unit test where one is enough, a slower test only for what needs the parts together.

The whole set is run again only when a rework changes the feature's code. A rework that changes only wording (the text of a message, a page, a comment or a description) runs, with the quick build, only the tests that check that wording, not the feature's whole set. A pull does not start them, and neither does a release made since: the suite's run on `stage` covers how the feature sits with later releases.

## Step 3: the code review, before the first merge

A feature is code reviewed on its own branch, and its findings answered, before it goes into `development`, so that it is merged once. A code review is required before a feature is eligible for `stage`.

1. **Have the code reviewed** by an agent that did not write it, of a different kind of model from the one that wrote it wherever one is available. Where none is available, another session of the same model reviews it, and the review says so.
   - It reads the feature's own code and tests: what changed on the branch since it was cut. It runs nothing.
   - For members of a coordination built together, it reads the coordination's work once, asks whether each member really needs the others, and says so where one could have been built alone. Its findings are answered on each member.
   - The reviewer first reads what is already settled: the project's decisions and the code reviews of earlier features. A finding already rejected is not raised again unless something has changed.
2. **Verify every finding against the source** before accepting it: the file and the line.
3. **Classify each finding yourself, and act on its kind.** The reviewer's own label, blocking or not, is not the classification.

   | Kind | What it is | What happens to it |
   | --- | --- | --- |
   | Defect | The code does not do what a scenario or a stated requirement says. A test that accepts behavior the scenario's words rule out is a defect, not a weak test. | Fixed on the feature's own branch. It holds the feature until the behavior is built or the scenario comes off. |
   | Risk | The tests pass, but a wrong thing can happen: lost data, a race, an unsafe command. | Fixed, or put to the maintainer to accept as it is. |
   | Missing or weak test | A scenario, or part of one, that no test really checks. | Fixed where the scenario is otherwise unverified; otherwise noted, for QA to report. |
   | Untrue wording | A document, a message or a comment that says something untrue. | Fixed. It never holds a feature back on its own. |
   | Design or style | A preference about how the code is shaped, with no defect or risk in it. | Put in the backlog. It never holds a feature back. |
   | Wrong | The finding misreads the code or a convention of the repository. | Rejected with the evidence. A tie-breaker confirms it: any agent that neither wrote the code nor raised the finding, given the finding and the evidence. It is then listed for the maintainer with its reason, and the work moves on; it is not asked. |

   A finding put to the maintainer keeps the feature out of `stage` until the maintainer answers, to fix it or to accept it as it is.
4. **Report the code review:** the decision, and each finding with its kind and how it ended.
5. **Say how much churn the code review caused,** and discuss it with the user.

## Step 4: into `development`

1. **Pull `main` into the feature first** (`git fetch origin`, then `git merge origin/main`). If it merges cleanly, go on: it starts no new test and no new code review, even where it brought in a release made since the feature was tested. Only if there is an issue, a conflict in the feature's code or a change to the wording of a scenario the feature names, is the feature put right on its own branch and tested again, and reviewed again only where the fix is to a defect or a risk.
2. **Merge by pull request,** never on your own machine. For work the user has said to work, this needs no asking:
   ```
   git push -u origin feature/<id>-<name>
   gh pr create --base development --head feature/<id>-<name> --title "Merge branch 'feature/<id>-<name>' into development" --body "<what the feature is>"
   gh pr merge <number> --merge --subject "Merge branch 'feature/<id>-<name>' into development" --body "Pull-request: <the pull request's URL>"
   ```
   If the pull request shows a conflict, it is yours to resolve, by the `merge/…` branch in the `feature-promotion-flow` skill: the merge resolves the conflict and nothing else.
3. **Build and lint `development`, and run the tests the feature shares with another.** Take it as it now is on GitHub (`git fetch origin`, then `git switch --detach origin/development`, in a folder used for that) and run the project's quick build and its linter, as the project names them (its setup, or its instruction file where the setup has no place for them): a compile or a type check, the test files included where the language compiles them. A project with neither runs nothing here. If either fails, say so to the user: no further feature is merged into `development` until a fix, on a branch of its own through steps 1 to 4, makes it pass.

   Then, on the same commit, run only the tests reached both by the feature just merged and by another unreleased feature on `development`. A feature's changes are what it holds that `main` does not, and the tests they reach are those of the changed code and of everything that depends on it, and any test that names a scenario whose words changed. Those shared tests are the only ones whose result can differ from each feature's own run. Where nothing is shared, nothing is run; where the project cannot tell which tests a change reaches, nothing is run, and the features are first run together on `stage`. Members of one coordination are not run as a pair here, since they are run together in the coordination. A pair already run together, neither feature changed since, is not run again, so a rebuild of `development` runs only the pairs of which one has changed. Record what ran, on which commit of `development` and with which other feature, or why nothing ran, with the feature's work, where the project keeps it.

   A test that fails here is a fault of the pair: record it against both features, each naming the other, and say so to the user, naming each feature by what it does. Each feature is still eligible for `stage` alone; the two cannot go on the same release list until it is fixed. It stops no further merge into `development`. The fix is made on the branch of whichever feature's code is at fault, through steps 1 to 4, and its merge runs the shared tests again; a pass clears the fault. Features that collide only through data or settings they share, which no test reached by both shows, are not caught here but on `stage`. The release's whole suite runs once, on `stage`. Nothing is ever fixed by committing on `development`.
4. **If the feature is on a release list, check the list** (step 5, in the `fpf-release` skill), and tell the maintainer what it shows.

## Rework

Rework after a code review is made on the feature's own branch. Any agent may take it; say who wrote the feature and who reworked it.

A rework is code reviewed again only when it fixed a defect or a risk. That code review reads whether the fix closes the finding, and what the fix itself changed; it is not a second reading of the feature. Rework for a test, for wording, or for a backlog item is not reviewed again. A feature that was already on `development` is merged into it again by pull request; `development` is not reset for it.

## Eligible for `stage`

A feature is eligible only when all of these hold. Say what a feature lacks. The release list is recommended when the release is planned, and is the maintainer's to confirm (the `fpf-release` skill).

- Its work names its scenarios, or says why it has none; naming none, with no reason, does not meet this. Its tests pass in the feature's own folder for the feature's own code as it stands: a run made before the feature's code last changed does not count, and the tests are run again. A pull that brought in what was released does not make a run out of date.
- Its code has been reviewed by an agent that did not write it, and each finding has been dealt with as its kind requires.
- It stands alone: it holds no other unreleased feature's commits, apart from those of the members of a coordination it is built together with.
- No open defect is known against it. A fault of a pair (step 3) is not one: it is checked on the release list.
- Every decision it rests on is accepted by the product owner, and any story an agent wrote for it has been seen and agreed by the product owner.

Members of a coordination built together are each eligible on their own, once the coordination branch has been merged into each, and are chosen only together. A member of a coordination whose tests cannot pass alone is eligible on a passing run from the coordination branch's folder, naming the commit of each member it was run with, when no member has changed since. It is chosen only with, or after, the members it requires.

Drawn from Lucidex Group's development standards, as they stood on December 23, 2026.
