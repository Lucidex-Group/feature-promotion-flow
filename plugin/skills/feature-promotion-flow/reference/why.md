# Why Feature Promotion Flow is shaped as it is

## What it separates

Most branching methods tie two decisions together: testing a feature with the others, and releasing it. Where features are cut from a shared `development` branch and merged back into it, whatever is on that branch is in the next release unless someone backs it out. Feature Promotion Flow separates the two. A feature is merged into `development`, where its conflicts with the others show, and that says nothing about release. The release is built separately, on `stage`, from the features the maintainer lists for it, each merged from its own branch, and it is tested and checked there.

## Why features are cut from `main` and nowhere else

Git can merge a branch into any other branch it shares an ancestor with. A feature cut from `main` holds its own commits and what is released, so it can be merged into `development` and later into `stage` for release, and neither merge brings another feature's code along. A feature cut from `development` would carry every other feature on `development` into `stage` with it. That is the whole of what lets a release be chosen feature by feature.

Before a project's first release that reason does not hold: nothing is released, and the first release ships everything built so far. Sending each piece of a new project through `stage` to `main` before the next piece can be built on it costs a round trip and buys nothing. So until then work is cut from, and lands on, one branch, `foundation`, and each piece starts from everything already built. A founding phase lasts until the first release whatever branches the project has, a piece may merge another it needs that has not landed, and `main` receives the first release only by promotion.

## How the history says where work is

A commit does not record the branch it was made on, but a merge commit's title names the branch merged and the branch merged into, and every merge in this method is a real merge. So the history shows each arrival of a feature on `development` and on `stage`, and a promotion of `stage` carries those merges onto `main`. Only the branch merged says whose work arrived: a feature that pulls `main` makes a commit titled "Merge remote-tracking branch 'origin/main' into feature/…", which is a release arriving in the feature, not the feature arriving anywhere.

## Two standards

`development` is where features are merged, and only its quick build, its linter and the tests a merging feature shares with another unreleased feature are run on it after each merge; `stage` is where the release is proved. Building to `development` is held to a fast standard and choosing for `stage` to a strict one, on purpose.

## Why the whole suite runs once, on `stage`

What is tested, where, and what starts each step is stated once, as a table of twelve steps, in the `feature-promotion-flow` skill under "The testing process". What follows is why it is as it is.

A step is taken when what starts it has happened, and not otherwise. A feature's whole set of tests runs when its code is ready for code review, and again after a rework changes its code; a rework that changes only wording (the text of a message, a page, a comment or a description) runs, with the quick build, only the tests that check that wording; each scenario's test is written first and seen to fail; while the code is being written, only the tests of the scenarios a change touches are run, with a quick build, and each scenario is proved at the lowest layer that can prove it. Its code is reviewed once. Running the whole suite each time a feature lands on `development`, again on a copy of the release built on a machine, and again on `stage`, runs it several times on code that has not changed between runs. So on `development` only its quick build, its linter and the tests a merging feature shares with another unreleased feature are run after each merge; no copy of the release is built and tested before `stage`; the whole suite runs once, on `stage`, and again only when `stage` is rebuilt or where the project cannot tell which tests a fix reaches; and QA reads each scenario against its tests and checks by hand, and does not run the suite.

*Every released scenario is tested again at every release.* Not every piece of work is worked on in every release, but the suite run on `stage` holds the tests of everything already released, so all of it is tested each time: the run on `stage` is the regression test of everything released. It is reported with a count of how far it reaches, and a skipped test has not checked its scenario. A test that names a scenario is not thereby shown to check it, and a weakened test still passes; the count says how far the suite reached, not how well each test checks.

*A fix on `stage` runs what it reaches.* After the whole suite has passed on `stage`, a fix merged on top of it runs only what it reaches: the project's quick build and its linter, and the tests the changed files reach, those of the changed code and of everything that depends on it, and any test that names a scenario whose words changed, on each platform the suite runs on. There is no line to judge for what is small: a fix to code much depends on reaches many tests, and runs them. The whole suite's other results stand, and its regression count is carried from its run. The whole suite runs again when `stage` is rebuilt, with a feature taken off or added, and where the project cannot tell which tests a change reaches.

*After a failed run too.* A fix merged on top of a run of the whole suite that ran to its end, every test run, and failed only in tests the fix is meant to correct, also runs only what it reaches, every test that failed in that run among them. Sending such a fix into a second whole run costs the length of the suite again, and checks nothing the first run had not already checked. A run that stopped early leaves tests that never ran, and those cannot stand; then the whole suite runs again.

*A test that fails when the release is not at fault.* A test that depends on timing can fail on a busy machine though nothing in the release touched it. A later pass does not clear such a failure: its cause is found first, since a test that fails only sometimes may be showing a real fault in the product. A fault in the test is fixed on a branch of its own that changes only tests and weakens none. That fix may go onto `stage` under the maintainer's confirmation of the release list, though it was not on the list, and the maintainer is told of it: it changes nothing the product does, and without it `stage` would wait on a fault that is not the release's. A hotfix has no release list: the maintainer's word for its pull request into `stage` covers such a fix, which skips `development`, as the hotfix does, and reaches it with the hotfix.

*The build of `development` is shown with the release list.* Before `stage` is built the maintainer is told whether `development` was built and linted with every listed feature in it, and whether that passed. A missing or failed run does not hold `stage`: a feature outside the release could be what failed it, and the suite on `stage` tests what ships.

*The tests features on `development` share.* Features that each pass alone are otherwise first run together on `stage`, where a failure costs the release a feature and costs QA a round. A feature's own run already covers every test but those that another unreleased feature also reaches: only those can give a different result once the two are together. So after each merge into `development` only those shared tests are run: nothing where nothing is shared, or where the project cannot tell which tests a change reaches. A failure is a fault of the pair. Each of the two can still be released alone, and the two cannot be on the same release list until it is fixed, so a feature that would fail the release is known before `stage` is built. Features that collide only through data or settings they share, with no test reached by both, are still first found on `stage`.

*What ships is what was verified.* `stage` is merged into `main` as a real merge, so `main` then holds the files that were verified on `stage`. That is true by construction, and it is checked: after the merge and before the tags, `git diff --quiet origin/stage origin/main` confirms it. It fails only where `main` held something `stage` did not, such as a hotfix merged while the release was being checked, and then nothing is tagged. The method prescribes no build of its own; a project that ships something built builds it from the release tag.

*Database changes.* The method resets and rebuilds branches, and a database keeps what was applied to it. So the method warns of four things, in the `feature-promotion-flow` skill under "Database changes", and adds no step for them: how a project changes its database is its own to decide.

*What it costs.* `stage` is the first place the release's features are together without the rest of `development`. A failure between features that breaks the build, the linter or a test both reach is found earlier, on `development`, at the merge that caused it. Any other failure between them, such as through data or settings they share, and a conflict between the release's features alone, is found on `stage`, by pull request and in the open, and not before; so is every failure only their tests show where the project cannot tell which tests a change reaches. A resolution Git recorded when the features met on `development` is replayed on `stage` only in the clone that recorded it.

*Showing a release before it is built.* Where people need to see a release running before `stage` is built, `development` can be reset to `main` and rebuilt from the release list, each feature by its own pull request. That is one of the cases under "Resetting `development` and `stage`" in the skill. Nothing in the testing process depends on it.

## Working in parallel: refining, building and release testing

Building one feature after another is slow. The work can be split across sessions, each in a folder of its own, so that they run side by side:

- *Refining.* One session keeps ahead of the builders: it places new work under its use case, writes the story and its scenarios, and puts them to the product owner, so that work is ready before anyone takes it. It gives each piece of ready work a rough size, XS, S, M, L or XL, and the sizes are calibrated against what the work of each size actually took. The estimate made when work starts stays. A builder who takes ready work does not stop to ask.
- *Building.* Several builders work at once, each on its own piece of work, its own branch and its own folder. Each tests its own feature (steps 1 and 2 of the testing process); a feature that needs another unreleased feature is built with it in a coordination. Before several builders start on pieces that plug into the same place, the plan names the shared seams: the points every piece registers with, and any reading they share. One piece builds them first, or the plan fixes them, so that builders do not each invent their own; pieces built in parallel without that can take as long to bring together as to build.
- *Release testing.* The run of the whole suite on `stage` and QA are made from a folder of their own, by the agent assembling the release and a fresh QA agent, so that a release does not hold up the builders.

## What it is related to

No published method has this exact shape or this name. Three come close:

| Name | Who | How it compares |
| --- | --- | --- |
| gitworkflow | The Git project's own method, in Git's manual: <https://git-scm.com/docs/gitworkflows>. Explained for other teams at <https://github.com/rocketraman/gitworkflow>. | The parent. Topic branches, integration branches a topic "graduates" through, throw-away integration, tagged releases. |
| Branch Per Feature | Adam Dymitruk, 2012: <https://dymitruk.com/blog/2012/02/05/branch-per-feature/>. In practice: <https://bitbashing.io/2015/02/10/bpf-in-practice.html>. | The closest. Every feature starts from the same commit, the released branch changes only at a release, the QA branch is rebuilt from scratch, and a release is assembled from the features that are ready. |
| FeiFlow | <https://dev.to/feiflow/feiflow-an-opinioned-git-branching-and-release-management-strategy-33l3> | Similar in one respect: an integration branch that is never merged anywhere and is recreated to clear it. |

Gitflow is the method it most often replaces. In gitflow, features are cut from `development` and merged back into it, so a feature on `development` is in the next release unless someone backs it out.

## Where it differs from Git's documentation

Only the differences that matter in practice.

| Git's documentation | Feature Promotion Flow | Why it matters |
| --- | --- | --- |
| A topic is forked from the oldest integration branch it will ever be merged into. Git keeps a maintenance branch, so fixes fork from there. | Everything forks from `main`. There is one released line. | Simpler. A project that must keep fixing an older release while a newer one is out would need a maintenance branch, which this method does not have. |
| The testing branch `next` is long-lived. Rewinding and rebuilding it after a release is optional. Only `seen` is throw-away. | `development` and `stage` are permanent. `development` is usually reset to `main` after a release, with the features still in progress merged again, and whenever items need to come out of it; `stage` when a feature fails on it, before a hotfix, and before a release is built on it if it holds anything `main` does not. | When either is reset, every surviving feature is merged again, so the same conflict can come up again: this is what reuse of recorded resolutions is for. |
| Topics graduate to `master` one at a time as each proves stable. `master` is the next release, not production. | A release list is built on `stage` and promoted as a whole. `main` is production. | `stage` is what is verified, because it is the only place the release exists together without the rest of `development`. The whole suite is never run on `development`; it shows that the features merge, and its build, its linter and the tests two features share, run after each merge, show that they still fit together. |
| "Merge to downstream only at well-defined points": do not merge the released line into a topic by habit, only for a good reason. | The released line reaches a feature at well-defined points: before it is first tested and as part of its merge into `development`, when the feature pulls `main`. | The same idea, with the point fixed. |

A feature never takes anything from `development` or `stage`, and a feature that has already been merged into either is never rebased. This agrees with Git's documentation, which says never to base work on a throw-away integration branch and not to rebase a topic that has already been merged elsewhere.

## What it does not cover

The method does not say how a project changes its database; it warns of four things a project with a database has to plan for. It says nothing about fixing an older version while a newer one is out. It does not say how a release is built or deployed, beyond that what ships is built from the release tag, and its rollback assumes the previous release can be deployed again and still runs against the database as it now is. It does not say where a project keeps its backlog, its decisions or its code reviews: that is the project's to state.

Drawn from Lucidex Group's development standards, as they stood on December 16, 2026.
