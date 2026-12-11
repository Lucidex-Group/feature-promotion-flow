"""The third tab: Docket, the application. What it is, what it does, what it looks like, and how it runs Feature Promotion Flow.

The screenshots are files in site/images/docket/, taken of Docket v0.41.0, the released program, on December 11, 2026,
serving a made-up project, a lending library, written for this guide, with a remote of its own. Each page was reached by
clicking through the app.
"""
from html import escape as esc

SHOTS = 'images/docket/'
# The Docket release this tab describes, and where its files are published.
VERSION = 'v0.41.0'
RELEASE = f'https://github.com/Lucidex-Group/feature-promotion-flow/releases/tag/docket-{VERSION}'
FILES = [
    ('macOS, Apple silicon', f'docket-{VERSION}-darwin-arm64', 'macOS 13.0 or later. Not signed by Apple, not notarized.'),
    ('macOS, Intel', f'docket-{VERSION}-darwin-amd64', 'macOS 13.0 or later. Not signed by Apple, not notarized.'),
    ('Linux, 64-bit ARM', f'docket-{VERSION}-linux-arm64', 'Statically linked: it needs no other libraries.'),
    ('Linux, x86-64', f'docket-{VERSION}-linux-amd64', 'Statically linked: it needs no other libraries.'),
    ('Windows, x86-64', f'docket-{VERSION}-windows-amd64.exe', 'Never run by anyone. Untested.'),
]
LIMITS = [
    'The navigation of the guide inside Docket does not follow the reader in Safari.',
    'A commit-hook folder given relative to the project leaves the record\'s own folder without the hook.',
    'The adoption skill, by default, treats a conversion as a trial run on a copy.',
    'No agent has yet been run through a whole adoption with the adoption skill.',
    'No program from this release has been started on a Mac older than the one it was built on, or on Windows. The minimum of macOS 13.0 is what the programs say they need, read from them, not something run.',
    'Where only a person\'s own fetches from the Git host have run and one of them fails, the time of the last fetch that succeeded, shown at the top of Docket\'s pages, can be lost.',
    'A call that does several things at once is checked before anything is written, but a write that fails partway through, such as on a disk error, can still leave part of it written.',
    'An argument needed only in some cases is refused with the kind "refused", not "invalid argument".',
    'For an agent on an older revision of the Model Context Protocol, the name and version of its software are left out of the record; only the newest revision carries them on each call.',
    'WebMCP is a trial of a draft standard: no stable browser offers it, and Claude in Chrome does not call it. A call that writes is marked for the agent to confirm with the person, but that is advice to the agent, not a lock: any agent the browser lets act on the page can write to the record.',
    'From v0.38.0, each call\'s answer is described so that fields added later still fit, so an agent that stays connected across a later upgrade keeps working. An agent connected to an earlier build must reconnect once after upgrading to v0.38.0, since some answers changed shape.',
    'An agent\'s answers are smaller by default, but still large on a large record. Answers that place work or change a release list now give only what changed, and the answers to reporting a suite\'s run and QA\'s run are short, saying where the rest is read. An agent can ask for counts alone, or a page at a time.',
    'Work built on another work item\'s branch cannot be listed in a release, or shown as released from the merges; it is set done by hand.',
    'On Docket\'s own record of about 800 work items, measured on v0.37.0 on a quiet Mac, the Work page and a work item\'s page each answer in about a second. A work item\'s page still reads every test run in the project to show its own.',
    'The loop runs only where a project turns it on. Docket starts agents in its lanes: Triage, which takes in everything that comes in and sends each kind where it belongs, then Refinement and Build, and at a release QA and an integrity check. Where the owner confirms a release list in Waiting on you, stage is built from it; where the list and story gates are on, the release waits there for the owner, and a project\'s release steps that deploy or touch real data wait for the owner\'s word. Docket starts agents with the claude or codex program on the machine\'s PATH, under the machine\'s own login.',
    'Where Docket commits the record itself, the project\'s own Git hooks do not run for those commits.',
    'Docket\'s pages are not yet laid out for a phone. At phone width the Work and Loop pages are cut off or scroll sideways, and every page opens with the full sidebar.',
    'The flow\'s skills this build delivers are taken from the development standards of December 8, 2026. They do not have the standards\' changes of December 10, 2026: that a fix on stage after a run of the whole suite that ran to its end and failed only in tests the fix corrects runs only what it reaches, and that a rework of wording alone runs only the tests of that wording. Docket\'s own guide states three of the method\'s testing rules as they stood before the standards of December 8 and 10, 2026. It has the whole suite run on stage again whenever stage changes, a fix merged on top included (the suite\'s entry in its table of the checks, and its section and figure on a failure on stage), and a fix on top run only what it reaches only after a passing run, without the case where the project cannot tell which tests a fix reaches (its step 7). It has QA after a fix check only the feature that was fixed (its step 9), or that and what its fix touched (its figure on a failure on stage), where QA now also checks any scenario whose words changed and any the earlier check failed or found no test for. And it has any rework run all of the feature\'s own tests (its step 2, and the Test entry in its table of the checks), where a rework of wording alone now runs only the tests of that wording. The Feature Promotion Flow tab states the method as it now is.',
    'A decision that is accepted and then set back to proposed forgets whom it waits on.',
    'Once the release list is confirmed, no page lets the owner change it before stage is built. Agents and the agent interface can.',
    'In the loop, the starter for Codex refuses, so work that needs a plan cannot pass plan review there.',
    'On the Release planning page, the New release button writes a planned release even before "Change the plan" is chosen; it is meant to work only after that.',
    'On the Work table\'s shaded rows, the status marks fall under a contrast of 3 to 1. This is worked out from the stylesheet, not measured on the page.',
    'On the Release planning page, the search for work to add also offers work that is on stage; choosing it is refused, and nothing is written.',
    'On the Release planning page, a found item chosen while an earlier change is still being saved is dropped, with no message.',
    'The explanation of a development-time estimate says "counted by its type" where it names several items.',
    'Refusals shown on the Release planning page run two sentences together with no full stop between them.',
    'Where finished work took under a minute of agent time, a release\'s development time reads "0 minutes to 0 minutes".',
    'A work item\'s page does not show a test run or code review that cannot be read.',
    'Where Git fails to read which branches were merged into the released branch, or how far a branch has gone, Docket can show a work item as not yet released instead of saying it could not tell.',
    'A Cucumber step that is ambiguous or of unknown status still counts as passing.',
    'Where Docket does not commit the record, every write still waits its turn for the record, and a write that cannot get it within two minutes is refused.',
    'Where the record\'s branch on a machine tracks no branch, Docket reads which remotes hold docket-record from the last fetch, so a clone that has never fetched docket-record is told that no remote holds it.',
    'Docket\'s guide says, at its foot, that it is drawn from the development standards as they stood on November 24, 2026, though the parts later releases changed follow later standards, up to those of December 8.',
    'Several faults recorded against one unreleased work item each open a rework attempt of their own.',
    'Docket does not work out what a fix on stage reaches. The agent works it out with the project\'s own tools and reports the commands it ran; Docket records them as stated.',
    'A rerun of what a fix reaches is refused only on the grounds Docket can read from Git and the record: where it stands on a rerun, on a run that failed or was withdrawn, on another environment\'s run, on a commit the new one does not hold, on a run whose work items differ, or on a run of the same commit. It does not check that the commands reported cover what the fix reaches. Since December 10, 2026 the method also lets a fix run only what it reaches after a run of the whole suite that ran to its end and failed only in tests the fix corrects; Docket refuses a rerun standing on that run, so it cannot yet record one.',
    'Where the earlier run of the whole suite made no regression count, a rerun is recorded with only its own count, and nothing stands from the earlier run.',
    'The chart of how long the suite takes leaves reruns out, and counts them among what it left out.',
    'A coordination whose last member was released before 0.40.0 is not set done by it; set it done by hand.',
]
SHOT_SIZE = (800, 692)
# The made-up project the screenshots are taken from, published as a repository of its own, and the Docket release
# its README says to serve it with. The suite fails when that is not VERSION, so the two cannot drift apart.
SAMPLE = 'https://github.com/Lucidex-Group/docket-sample-lending-library'
SAMPLE_DOCKET = 'v0.41.0'


def cards(rows, cls='gives'):
    return f'<ul class="{cls}">' + ''.join(f'<li><h3>{esc(t)}</h3><p>{d}</p></li>' for t, d in rows) + '</ul>'


def shot(name, alt, caption):
    """A screenshot that opens full size when chosen, with its caption under it."""
    src = f'{SHOTS}{name}.jpg'
    return (f'<figure class="shot"><a href="{src}" target="_blank" rel="noopener" aria-label="Open the screenshot full size">'
            f'<img src="{src}" alt="{esc(alt)}" loading="lazy" width="{SHOT_SIZE[0]}" height="{SHOT_SIZE[1]}"></a>'
            f'<figcaption>{caption}</figcaption></figure>')


DOES = [
    ('It keeps the backlog', 'Use cases and their flows, the stories sliced from them, the work items that deliver each story, and the scenarios each one has to meet. Each item carries its status, its order, its priority (high, normal or low) and who it is assigned to.'),
    ('It keeps the decisions and the evidence', 'Decisions are kept in the words of whoever made them, beside the thing they are about. Estimates, attempts, test runs and code reviews are kept on the work item they belong to. A failure found against a known work item is recorded in one call, which sends it on as any fault of its kind is sent, or says plainly why it was not. Wherever Docket names a record, in an answer, a sentence, a refusal or a page, it gives the record\'s title beside its id.'),
    ('It shows where work stands', 'Where each work item is, on <code>development</code>, <code>stage</code> or <code>main</code>, is read from the merges of the branch named for it. It is not a status someone sets. Recording a release sets done the work items it brought, and each coordination whose last member it brings.'),
    ('It serves a person and an agent the same record', 'Web pages for a person, and a connection for an agent (the Model Context Protocol). Both call the same code. An agent is given the rules of the flow in the instructions Docket gives every agent that connects, and names itself and its model on every call that writes the record: nothing is remembered between calls.'),
    ('It checks the record', '<code>docket check</code> reports slips against the flow. <code>docket assess</code> says what adopting a project would involve, and changes nothing.'),
    ('It gives an agent the open work', 'An agent reading the work is given the open work items, with done and cancelled ones left out and counted unless it asks for them.'),
    ('It gives an agent only what it asks for', 'An agent can read the work as counts alone, a page at a time, or narrowed to a story, use case, status, type, priority, planned release or person, and asks for the long parts (a scenario\'s text, a work item\'s full history, every decision) only when it needs them. A brief, what an agent reads before it starts a work item, can be asked for in parts too, such as only the branch name. The open work can also be read as one compact table: the columns once, a row for each work item, and each story named with its title.'),
    ('It takes and lands work in one call each', 'An agent claims a work item in one call, which assigns it, starts it, records the estimate and opens the attempt. Where Docket commits and pushes the record, the claim holds only once the Git host holds it, so two agents cannot take the same one; where the Git host cannot be reached, the claim is refused and nothing is written. Where whoever writes the record commits it, the claim holds for others once it is committed and pushed. Where the flow\'s steps are turned on and Docket commits the record, a tested and code reviewed feature is brought into <code>development</code> by one call that runs the flow\'s step and waits for it. Where the project names its quick build and linter in its setup, the flow\'s steps build and lint <code>development</code> after every merge they make, and after each merge when <code>development</code> is rebuilt; where it names none, building and linting <code>development</code> stays with the agent. A coordination\'s members tested together on its branch are recorded as a run on each member whose scenarios its tests name, recording a release sets the work items it brought done, and every answer that writes the record names every file it wrote where Docket does not commit them.'),
    ('It offers its calls in the browser', 'Where a browser offers WebMCP (a draft in a Chrome trial), Docket\'s pages offer Docket\'s calls to an agent in the browser.'),
    ('It plans releases', 'One page shows the releases, newest first, each a candidate release kept as a record with its items and where each stands. A list may hold work in any state until it is released, drafts included, each shown with what it lacks to be ready; being on a list makes nothing eligible for <code>stage</code>. Work moves between releases by drag and drop or from the keyboard, and each planned release has a search that adds any open work. Each forecasts its development time and its likely release date as ranges worked out from the project\'s own history, and says what they rest on. A New release button starts the next one. The plan binds nothing: work on no plan can still be released.'),
    ('It keeps the work\'s assets beside the record', 'Beside the record, <code>workspace/</code> holds the assets for the work, such as a design to build from, a schema or a data set. It is not the record, and Docket writes nothing there, but it is committed on <code>docket-record</code> too, and the record\'s commit hook and <code>docket check</code> accept it. A feature takes it by pulling that branch.'),
    ('It sizes work, and times it', 'A story or a work item may carry a rough size, XS to XL. Nothing requires one and Docket never guesses one. Every test run records how long it took, read from the report the project\'s tooling wrote where there is one.'),
    ('It runs a loop, where a project turns it on', 'The Loop page draws the whole process as one figure, as rings or as a straight path, with every piece of open work at its place and a tab for each lane; each step has its own settings: how many may run at once, and the tool and model. Requests go in a box on the pages, by a call, or from conversation. Everything that comes in enters at one front door, Triage. For each piece, Docket starts an agent that names its kind and sends it where it belongs: a request becomes a draft work item in the requester\'s words or is settled, and one the owner declines is recorded as declined, in his name and with his reason, and a report of something wrong is recorded as observed, tied to the work it is in, and routed, through the hotfix gate where it cannot wait. The outcome is checked against the record.'),
    ('It makes every wait on a person a gate', 'Every point where work waits on the project\'s owner is a gate with a switch. On, the work waits for the owner; off, it passes by the gate\'s rule or a judge\'s answer. Every passing is recorded with what decided it.'),
    ('It builds stage from the confirmed list', 'The owner confirms the release list in place in Waiting on you, and <code>stage</code> is built from it. A feature that fails on <code>stage</code> comes off with every feature that requires it.'),
    ('It records a fix\'s rerun on stage', 'After the whole suite has passed on stage, a fix merged on top runs only what it reaches. Docket records that run as a rerun, standing on the whole suite\'s run of the earlier commit. It names that run and its commit, and lists the files changed since, read from Git. It also lists the scenarios whose words changed or that are newly built. The regression count stands from the earlier run, with the rerun\'s results laid over it, and each result names the run and commit it comes from. A scenario whose words changed is counted only from a test of the rerun. QA of the new commit is recorded as a run beside it: a scenario it does not check again stands from its earlier check, marked so. A scenario that failed there, had no test, or whose words changed is refused as standing. A failed rerun is never taken as the suite passing.'),
    ('It runs a feature\'s own tests at fixed points', 'A feature\'s own tests, those that name its scenarios, are run alone in its folder: when its builder says it is ready for review, and again after a rework that changed its code, never only because something else changed. A fix that keeps failing is stopped at its limit.'),
    ('It has the release checked for integrity beside QA', 'An agent of another kind of model than the release\'s builders checks the release against the project\'s decisions, use cases and design, on the same commit QA checks. What it finds goes to the owner, and blocks nothing by itself.'),
    ('It runs the flow\'s fixed steps as scripts', 'The steps that never change, each a script of plain Git and host commands that <code>docket steps</code> lists, can be run from the Loop page where the project\'s setup turns them on, and every run is kept.'),
    ('It runs a project\'s own release steps', 'A project can declare release steps of its own in its setup, such as migrating a database or deploying. They run in order after QA and the integrity check, and each run is recorded. One that fails stops the ones after it. A step that deploys or touches real data waits for the owner\'s word, and no step runs twice for one release.'),
    ('It gathers what waits on you', 'Waiting on you lists everything that waits on the project\'s owner, the answers that free the most work first, each answered in place.'),
    ('It keeps judgments', 'An agent\'s answer to a typed question is kept as a record, with who gave it and what it was given. Whether it stood is worked out later, from what became of the thing it was about. A judgment never authorizes anything.'),
    ('It reports', 'On delivery, quality, agents, effort and coverage, read out of the record: time in each status, the flow week by week, and what finished work of each size actually took. The reports are partly built.'),
]
WORKS = [
    ('One program, run on your own machine', 'Docket is installed apart from the projects it serves, and puts nothing of its own into them: no packages, no database, no plugin. <code>docket serve</code>, started in any folder of a project, serves that project on its own port, on the local machine only. One server is one project.'),
    ('The record is files, and there is no database', 'The record is files under <code>.docket/</code> and <code>features/</code>, with the project\'s own documents. Everything Docket shows is read from those files and from Git on each request.'),
    ('It writes files, and commits them only where a project turns that on', 'By default Docket never stages, commits or pushes: whoever did the work commits it. A project can have Docket commit and push the record itself, on its Setup page or by a call; Docket then commits on <code>docket-record</code> only what each call or form wrote, pushes it and never forces. Either way it refuses a write based on a file that has changed since it was read.'),
    ('It says when it is behind', 'Beside its build on every page, and when an agent starts a session, Docket says whether a newer release of it has been published on this guide\'s repository: the newest <code>docket-v</code> release that is not a draft or a pre-release. It reads that when it starts serving and once an hour after, in the background. With no network it says it could not check, and when it last tried.'),
    ('It reads Git', 'Who the people are, from the authors of commits. Whether a record file is committed and pushed. And where a work item is, from the titles of the merges on <code>development</code>, <code>stage</code> and <code>main</code>.'),
    ('It is served from the record\'s folder', 'The record has a permanent branch, <code>docket-record</code>, checked out in a folder of its own. Docket reads and writes only that folder, so it always shows one record.'),
    ('The server keeps the time', 'Every call is stamped by the server when it arrives, so the times in the record do not rest on an agent\'s say-so.'),
]
STEPS = [
    ('Before the work', 'The use case, the story and its scenarios are written through Docket, on <code>docket-record</code>. A new scenario is tagged <code>@wip</code>, so a test runner leaves it out until it is built. Work that names no scenario, and gives no reason, is not ready, and Docket names no branch for it.'),
    ('Starting', 'An agent asks for its brief: the work item, its story, its scenarios and the decisions that bear on it, with the branch to cut. It records what it expects the work to take, and opens an attempt. The server stamps the start.'),
    ('Building', 'The feature is built on its own branch, cut from <code>docket-record</code>, so the work item and its scenarios are in the feature\'s folder from its first commit. The feature removes the <code>@wip</code> tag from the scenarios it builds, in the same commits as the code.'),
    ('Testing and code review', 'Test runs are reported against the work item, scenario by scenario or from a JUnit or Cucumber report. A code review is reported with who reviewed it, the commit read, the decision, and each finding with what was done about it.'),
    ('Merging', 'Pull requests are reported against the work item. Where it stands is then read from the merges themselves: on <code>development</code>, on <code>stage</code>, or released.'),
    ('The suite, QA and release', 'The run of the whole suite on <code>stage</code> is reported against the commit it ran on, with each command and its result. QA of <code>stage</code> is reported as a run of its own, with a result for each scenario the release list names, never mixed with the feature\'s own tests. A release is marked by its two tags on <code>main</code>, and Docket reads the history of releases from them; a release can also be reported to Docket, which checks it against Git.'),
]
GUARDS = [
    ('A commit hook', 'Keeps code off <code>docket-record</code> and the record off features. The one change to the record a feature may make is taking the <code>@wip</code> tag off the scenarios it builds.'),
    ('Status against the merges', 'A work item cannot be set done while a branch of its own holds work that is not released. <code>docket check</code> lists each status the merges contradict.'),
    ('A plan to rebuild', '<code>docket rebuild</code> gives the plan, with the commands, to rebuild <code>development</code> or <code>stage</code> from the released branch, leaving out what must come out. It runs none of them.'),
    ('The skills that go with it', 'Docket installs the skills an agent needs: five of the flow\'s, as the standards write them, and two of its own, under <a href="#its-skills">Its own skills</a>. <code>docket skills install</code> says what it will write before it writes it.'),
]
OWN_SKILLS = [
    ('docket-flow', 'What Docket changes in the flow', 'What Docket adds to Feature Promotion Flow in a project that keeps its record with Docket: the <code>docket-record</code> branch between <code>main</code> and a feature, where the record is written, and what is recorded at each step. An agent loads it together with the flow\'s own skills, before any Git command that changes anything, in a project that has a <code>.docket/</code> folder.'),
    ('adopt-project', 'Adopting a project', 'Brings an existing project under Docket. It keeps a record of the run in the project itself, checks that the project is safe to work in, assesses it, proposes the changes, applies them only after the project\'s owner agrees, and tells the owner what the run met. An agent uses it when asked to adopt a project, or when <code>docket assess</code> reports something missing.'),
]
START = [
    ('Assess the project', '<code>docket assess &lt;folder&gt;</code> reports what adopting the project would involve: what is in place, what is missing, and what waits on a decision. It changes nothing.'),
    ('Adopt it', 'The adoption skill proposes the changes, and applies them only after the project\'s owner agrees: <code>.docket/config.yaml</code>, the <code>docket-record</code> branch and its folder, a section in the instructions for agents, the agent connection and the commit hook. It takes each template, the hook and the schemas from the program, with <code>docket carries</code>. What the adoption set up is kept in <code>.docket/setup.yaml</code>; a later change to the project\'s setup that is not record goes on a <code>setup/…</code> branch, which needs no work item.'),
    ('Serve it', '<code>docket serve</code>, from any folder of the project, finds the folder where <code>docket-record</code> is checked out and serves it on the project\'s own port. The port is <code>port</code> in the project\'s <code>.docket/config.yaml</code>, chosen when the project is adopted: <code>docket ports</code> lists the ports taken on the machine and the next one free, and the server refuses a port another project holds.'),
    ('Connect an agent', 'An agent connects to Docket at <code>/mcp</code> on the same address. For Claude Code: <code>claude mcp add --transport http docket http://127.0.0.1:&lt;port&gt;/mcp</code>.'),
]


def get_docket():
    """Where to download Docket, how to check the download, and how to run it the first time."""
    rows = ''.join(f'<tr><td>{esc(sysname)}</td><td><a href="{RELEASE.replace('/tag/', '/download/')}/{esc(f)}"><code>{esc(f)}</code></a></td><td>{esc(note)}</td></tr>' for sysname, f, note in FILES)
    mac = f'docket-{VERSION}-darwin-arm64'
    return (f'<p class="say">Docket is one program file, with nothing else to install. Download the file for your system from the release <a href="{RELEASE}" target="_blank" rel="noopener">docket-{VERSION}</a>, check it, make it runnable, and put it where your shell finds it, named <code>docket</code>: the adoption skill and <code>docket assess</code> give commands that begin with <code>docket</code>. Docket also needs Git installed and on your <code>PATH</code>: it reads the repository by running <code>git</code>, and without it cannot read a project.</p>'
            f'<div class="tablewrap"><table class="setup"><thead><tr><th>System</th><th>File</th><th>Note</th></tr></thead><tbody>{rows}</tbody></table></div>'
            '<h3 class="sk">Check the download</h3>'
            f'<p>Download <code>docket-{VERSION}-checksums.txt</code> from the same release into the same folder, then:</p>'
            f'<pre class="cmd">shasum -a 256 -c --ignore-missing docket-{VERSION}-checksums.txt</pre>'
            '<p>It should say OK for each file you downloaded. On Linux, <code>sha256sum -c --ignore-missing</code> does the same.</p>'
            '<h3 class="sk">The first run on macOS</h3>'
            '<p>The macOS programs are not signed by Apple and not notarized, and macOS blocks a program from the web that is not. These commands make the file runnable, clear the block, and run it:</p>'
            f'<pre class="cmd">chmod +x {mac}\nxattr -d com.apple.quarantine {mac}\n./{mac} version</pre>'
            f'<p>The last line prints <code>{VERSION}</code>. If your browser did not mark the file, the second prints <code>No such xattr: com.apple.quarantine</code>: that is not an error, there was nothing to clear. For an Intel Mac, use the <code>darwin-amd64</code> file the same way.</p>'
            '<h3 class="sk">On Linux</h3>'
            f'<pre class="cmd">chmod +x docket-{VERSION}-linux-amd64\n./docket-{VERSION}-linux-amd64 version</pre>'
            '<h3 class="sk">Putting it on your path</h3>'
            '<p>Move the file you downloaded there, named <code>docket</code>. For the Apple silicon program:</p>'
            f'<pre class="cmd">sudo mv {mac} /usr/local/bin/docket\ndocket version</pre>'
            '<p>For any other system, put the name of the file you downloaded in place of the first name, such as '
            f'<code>docket-{VERSION}-linux-amd64</code> on Linux on x86-64. <code>/usr/local/bin</code> belongs to the system, hence <code>sudo</code>. A folder on your <code>PATH</code> that you own, such as <code>~/bin</code>, needs none.</p>'
            '<h3 class="sk">Windows</h3>'
            '<p>The Windows program is offered as built, but no one has yet run it. The command Docket gives to install its commit hook is written for a Unix shell.</p>'
            '<h3 class="sk">License</h3>'
            '<p>The program is under the MIT License, copyright (c) 2026 Lucidex Group. The skills and the guide it carries are under CC BY 4.0. The names Docket, Feature Promotion Flow and Lucidex Group are not licensed beyond credit. The release carries the license and the notices of what Docket is built with, and <code>docket license</code> prints them.</p>'
            '<p class="note"><b>Known limits.</b> Recorded in Docket\'s own backlog, and taken off this list as each is fixed:</p>'
            '<ul class="limits">' + ''.join(f'<li>{esc(x)}</li>' for x in LIMITS) + '</ul>')


def sample():
    """Where to get the made-up project the screenshots are taken from, how to open it, and what not to start."""
    return (f'<p class="say">The lending library the screenshots are taken from is published as a repository of its own, <a href="{SAMPLE}" target="_blank" rel="noopener">docket-sample-lending-library</a>, so you can open a project on Docket and look round it before you adopt Docket for one of yours. '
            'Everything in it is made up: the library, its five people, their addresses at <code>example.com</code>, its requests, its decisions and its whole history. Its pull requests are recorded at <code>git.example.com</code>, a host that does not exist; the merges they made are in its history.</p>'
            f'<p>It is served with Docket {SAMPLE_DOCKET}, the release offered <a href="#get">above</a>: a later Docket may not read its record until the sample has been brought up to it. Once Docket is on your path, clone it with every branch, since Docket reads where work stands from the merges on <code>development</code>, <code>stage</code> and <code>main</code>, and serve it:</p>'
            f'<pre class="cmd">git clone {SAMPLE}\ncd docket-sample-lending-library\ngit fetch origin \'refs/heads/*:refs/heads/*\' --update-head-ok\ndocket serve</pre>'
            '<p>Then open <code>http://127.0.0.1:8602</code>, the project\'s own port. The repository opens on <code>docket-record</code>, the branch Docket serves.</p>'
            '<p class="note"><b>Leave the loop off.</b> The Loop page shows the whole process with the loop off, as it is in the sample. Starting the loop starts agents at once, with the <code>claude</code> or <code>codex</code> program on your machine, under your own login. Docket\'s committing of the record is off too. The Setup page shows the commit hook and Git\'s reuse of recorded resolutions as not in place: both belong to a clone, and a fresh clone has neither. Nothing else depends on them while you only look.</p>'
            f'<p class="note">The sample is under the MIT License, copyright (c) 2026 Lucidex Group, and grows with each Docket release: each adds a stretch of the library\'s work that uses what that release brought. Its <a href="{SAMPLE}/blob/docket-record/README.md" target="_blank" rel="noopener">README</a> says the same.</p>')


def doc():
    from docket import loop_key  # docket imports VERSION from here, so the key is read only when the tab is built
    key = loop_key()
    pages_intro = (f'<p class="note shotnote"><b>About the screenshots.</b> They are of Docket {VERSION}, the released program, serving a made-up project, a lending library with five people and four agents at work on it, written for this guide. '
                   f'The library, its people and its history are invented, and no real project\'s record is shown. The project is published, so you can open it yourself: see <a href="#sample">Try it on the sample</a>. Across the top of each page, a strip names the four branches, <code>development</code>, <code>stage</code>, <code>docket-record</code> and <code>main</code>, each with a few words on where it stands. Choose a screenshot to open it full size.</p>')
    parts = [
        ('What Docket is', 'For a person deciding whether to put a project on Docket.', [
            ('docket', 'What Docket is',
             '<p class="say">Docket is a program that keeps a record of everything a software project creates, in the project\'s own repository, for people and agents to work through: use cases, stories, scenarios, work items, decisions, and the evidence of what was done and tested.</p>'
             '<p class="note">It is a ticket tracker whose tickets are files in the repository. It was built to run Feature Promotion Flow, and the second tab of this guide describes the flow as a project on Docket runs it.</p>'
             + pages_intro + shot('work', 'Docket\'s Work page for the made-up lending library: 96 entries in one table, from the use case Borrow a book through its stories, decisions and work items, with status, size and estimates.',
                    '<b>The Work page.</b> The backlog as one table: each use case, the stories sliced from it, the decisions beside them and the work items that deliver them, in the order of work, with status, size, estimate and actual effort. The tabs above narrow it, counting every kind shown: 41 in the backlog, 26 in progress and 21 closed, 96 in all; the buttons beside them show or hide each kind. Under them, a search by id or title, and filters by exact status, type, priority, release, assignee and size, which the page keeps in its address, so a filtered view can be saved or shared. The strip at the top says four items on <code>development</code> are not released, <code>stage</code> holds what <code>main</code> holds, and <code>main</code> is at v0.4.0.')),
            ('does', 'What it does', cards(DOES)),
            ('works', 'How it works', cards(WORKS, 'gives two')),
            ('not', 'What it is not',
             '<p class="say">Docket is not a hosted service. It has no sign-in and no database shared between users, and it does not deploy anything.</p>'
             '<p class="note">Docket is in active development. Its commands, and what an agent\'s calls return, can change between releases without notice. A project on Docket can be worked on without it, because every step is plain Git and the record is plain files.</p>'
             f'<p class="note"><b>Getting it.</b> Docket\'s source is not public. The program itself is published, for macOS, Linux and Windows: see <a href="#get">Get Docket</a>.</p>'),
        ]),
        ('Its pages', 'What a person sees, page by page.', [
            ('layout', 'How the pages are arranged',
             '<p class="say">The pages follow the life of the work. <b>Define:</b> Principles and Decisions. <b>Do:</b> Work, the backlog as one table; the Loop, the whole process as one figure, with what waits on you; Release planning; and Requests, each in the words it was given. <b>Deliver:</b> Environments, History and Reports. <b>Project:</b> Setup, Artifacts, Participants, Record health and the Guide. <b>You:</b> Settings.</p>'
             '<p class="note">Everything in the backlog opens where it is, in the Work table: choose a row and it unfolds beneath itself, with what can be done to it.</p>'),
            ('work-item', 'A work item',
             '<p class="say">A work item, opened in the Work table, shows where it stands, how it got there and what it was tested against.</p>'
             + shot('work-item', 'A work item opened in Docket\'s Work table, Borrowing at the desk: its effort and budget, its status done, released and accepted, a button to object and reopen it, and its size.',
                    '<b>A work item, done, released and accepted.</b> Its effort against its estimate and budget, with hours a person can add. Its status, and beside it "Released", read from the merges. Under it, Docket says why it counts as accepted: \u201cAn agent reported it done, and that work and its record are committed and pushed.\u201d A person can still object and reopen it. Beside them, its size and its priority, normal. Below, its size: M, as it was when work on it started, with the history of its size.')
             + shot('work-item-tests', 'Further down the same work item: its line of stamped times, then each scenario with its text, a passing test result, and QA\'s result for it.',
                    '<b>Further down: its times, its scenarios and its tests.</b> The line of its times, each stamped by Docket\'s server, from the start of work to its release. Then each scenario with its words, its latest result, who ran it and when, and QA\'s result for it on <code>stage</code>: verified by a test, which test, and the commit of <code>stage</code> it was checked against.')),
            ('use-case', 'A use case and its stories',
             '<p class="say">A use case, opened in the Work table the same way, holds the goal, its flows, and the stories sliced from each flow.</p>'
             + shot('use-case', 'A use case opened in Docket\'s Work table, Join the library: its actors and state, its text with a main flow and two alternate flows, and its flows with their stories and where each stands.',
                    '<b>A use case.</b> Join the library: its primary and supporting actors, its state, who wrote it, its text, and below, each flow with the stories sliced from it and where each stands. Getting a library card at the desk is delivered and proven; a child\'s card linked to an adult, replacing a lost card and joining online are in progress.')),
            ('loop-page', 'The loop',
             '<p class="say">The Loop page draws the whole process as one figure: five rings, or the same rings straightened into a path, with every piece of open work at its place, and under it a tab for each lane and one for what waits on you. It shows the work whether or not the loop is running; the loop itself runs only where a project turns it on.</p>'
             + shot('loop', 'Docket\'s Loop page for the made-up lending library, as rings: five rings from Defined on the outside to Released at the center, each lane\'s steps and gates on its ring with the work at its place, and the last release, 0.4.0, at the center.',
                    '<b>The rings.</b> Outside in: Defined on <code>docket-record</code>, In build on a feature branch, Combined on <code>development</code>, Proved on <code>stage</code>, and Released on <code>main</code>. Triage, Refinement and Build run round the outer rings, and the release\'s lanes round the inner, with each piece of work at its step. At the center, the last release, 0.4.0, with no release in flight. Under the figure, the tabs: Waiting on you, with 17 entries, then one for each lane: 4 in Triage, 20 in Refinement, 7 in Build, 4 in Release planning, none on Stage.')
             + shot('loop-path', 'The same Loop page as a path: the rings straightened into two strips, one row for each ring, with each step and gate labeled, and below, the first of 17 entries waiting on you: a story to agree.',
                    '<b>The path.</b> The same figure straightened: the work\'s lanes in the upper strip and the release\'s in the lower, one row for each ring, every step and gate labeled. Below it, Waiting on you: 17 entries, the answer that lets the most work move first. Here, the story Borrow with a card scan at the kiosk, to agree.')
             + shot('waiting-list', 'Waiting on you, at the release list for 0.5.0: two work items ticked as able to ship now, the choice of which part of the version moves, a box for the owner\'s own words, and a button to confirm the list.',
                    '<b>Confirming the release list in place.</b> The list for 0.5.0 waits on the owner at the list gate. Docket says what can ship now, replacing a lost card and the fix to searching for authors whose names have accents, and what cannot yet and why: returns and late fines has an open finding from its code review, and the daily circulation report has no code review. The owner ticks what ships, chooses which part of the version moves, may say why in their own words, and confirms. The confirmation covers building <code>stage</code> from the list, not promotion.')
             + shot('loop-steps', 'The Loop page\'s panel of the flow\'s steps: seven steps Docket would run as scripts, each with the work it would act on, a note that none can run while Docket does not commit the record, and no runs yet.',
                    '<b>The flow\'s fixed steps.</b> Where a project turns them on, the Loop page offers each step that never changes as a script: bringing a feature into <code>development</code>, running the test commands, running a feature\'s set, and rebuilding <code>development</code> after the release just made, each with the work it would act on now. The steps need Docket to commit the record, which is off in the sample, so none can run here, and none has. Below, the project\'s own release steps: the sample declares none.')
             + f'<h3 class="sk">{esc(key["title"])}</h3><p>{key["lede"]}</p>{key["html"]}'
             + '<p class="note">The key is the part of Docket\'s guide that describes this page, with each mark as the program draws it.</p>'),
            ('release-planning', 'Release planning',
             '<p class="say">The Release planning page shows the releases, newest first, each a candidate release with its items and where each stands. A list may hold work in any state until it is released, drafts included: a draft is shown as a draft, with what it lacks to be ready, and holds nothing back. Being on a list makes nothing eligible for <code>stage</code>, and the plan binds nothing: whatever is ready can ship.</p>'
             '<p class="say">Once “Change the plan” is chosen, work moves between releases by drag and drop, or with each card\'s Move to control from the keyboard. Work that depends on other work moves with it as one group, and a move that would put work ahead of what it depends on is refused; nothing can be dropped on the last release shipped, and nothing on <code>stage</code> can be dragged. Each planned release has a search that finds any open work by its id or title and adds it. For each item on <code>development</code>, the page says whether it meets the bar for <code>stage</code> and what it lacks, in the same words as the loop\'s path.</p>'
             '<p class="say">Each planned release gives its development time as a range of agent time, never one figure: for each item not yet built, the middle half of what finished work of its type took, or of its size where there are at least five of that size. Its likely release date is a range of two dates, from 2,000 runs over the work done each day in the last 14 days, counting the releases ahead of it: the first date is reached in half the runs, the second in 85 of 100. “How these are worked out” says what each rests on, among it that a draft is counted as if it were refined; where the history is too thin, the page gives no figure and says what is missing. An agent is given the same figures and words.</p>'
             + shot('release-planning', 'Docket\'s Release planning page for the made-up lending library: a key to the marks, New release offering 0.7.0, then 0.6.0 and 0.5.0 planned, each with its development time and likely release as ranges, and its items, and 0.4.0 released.',
                    '<b>The releases, newest first.</b> Above them, the key: a draft, not ready yet; ready; being built, on <code>development</code> or on <code>stage</code>; released. First, New release, which would start 0.7.0. Then 0.6.0, planned, with two items being built: borrowing at the kiosk, and large-text mode on the kiosk, which depends on it, so the two go together. Its development time reads 0 minutes to 0 minutes, because the made-up project\'s finished work recorded almost no agent time, and its likely release is December 18 to December 27, 2026; none of its items is on <code>development</code> yet, where the bar for <code>stage</code> is read. Then 0.5.0, its four items all on <code>development</code>, so no development time is left, likely December 14 to December 22. Two of its four meet the bar for <code>stage</code>, and each that does not says what it lacks, such as returns and late fines, whose code review has a finding still waiting on the owner. Then 0.4.0, released. “Change the plan” opens the plan for changes.')),
            ('decisions', 'Decisions',
             '<p class="say">The Decisions page lists the project\'s decisions, each with whether it is in force, proposed, decided against or replaced: first those recorded through Docket, then the project\'s own numbered decision files. A file that a recorded decision names is listed once, as recorded. An agent is given those in force or proposed that bear on its work when it asks for its brief.</p>'
             + shot('decisions', 'Docket\'s Decisions page for the made-up lending library: 18 in force, 5 proposed, 1 decided against and 2 superseded, the first of them recorded through Docket.',
                    '<b>The decisions.</b> 26 in all: 18 in force, 5 proposed, 1 decided against and 2 superseded. First the 17 recorded through Docket, such as that a member may hold five books at once, in force, that fines stop at the price of the book, proposed, and the owner\'s agreement to each story; held books waiting five days is superseded by their waiting seven. Below them, the project\'s nine numbered decision files, each with its state as the project wrote it, such as keeping one catalog for every branch library. Choose a row to read the decision.')),
            ('environments', 'Where work is',
             '<p class="say">The Environments page shows what each branch carries, read from the merges each time.</p>'
             + shot('environments', 'Docket\'s Environments page: Development carries eleven work items, from the fix to searching with accents to borrowing at the desk.',
                    '<b>Environments.</b> The branch is the environment, and a merge into it is the promotion. <code>development</code> carries eleven work items, newest first: the four not yet released, such as the fix to searching for authors whose names have accents, the daily circulation report and replacing a lost card, and those already released, such as borrowing at the desk. Nothing was recorded to say so: it is read from the merge titles. Below, <code>stage</code> and the QA runs made on it.')),
            ('releases', 'The releases',
             '<p class="say">The History page lists the releases, newest first, as an agent reported each one after the promotion.</p>'
             + shot('history', 'Docket\'s History page: release v0.4.0 with its date, commit, the pull request that promoted it, its two tags, its two work items, QA, what was verified, its notes, and who accepted it.',
                    '<b>A release.</b> v0.4.0: the pull request that promoted it, its two tags, the two work items it brought (sending books between branches, and the hold shelf) and the pull request of each, the QA run and the commit it tested, that all four of its scenarios were verified after the whole suite passed on <code>stage</code>, its notes, and who accepted it. Docket checked against Git that the commit, the tags and the merges are where the agent said; the rest is as the agent stated it, and the page says which is which.')),
            ('setup-page', 'The project\'s setup',
             '<p class="say">The Setup page checks the project against the Docket build serving it, beside what the project\'s setup file records, and gives the command that puts each missing step right.</p>'
             + shot('setup', 'Docket\'s Setup page for the made-up lending library: each step of the project\'s setup, with whether it is in place.',
                    '<b>The setup.</b> Each step of putting a project on Docket, checked against the build serving it: the branches, the record\'s folder, the commit hook, the instructions for agents, the agent connection, reuse of recorded resolutions, and the mailmap. Beside each, what the setup file records, and for a step that is missing, the command that puts it right. Below them, the switch that has Docket commit the record itself, here off; then the quick build and linter, which the made-up project does not name, so Docket\'s steps build and lint nothing after the merges they make; then the skills the build carries. It was taken in the sample\'s own working copy, where the commit hook and reuse of recorded resolutions are set up; a fresh clone shows them as not in place until they are.')),
            ('guide', 'The guide inside Docket',
             '<p class="say">Docket carries its own guide to what a project on it has to be, and to Feature Promotion Flow, for a person on the Guide page, and for an agent through the <code>get_guide</code> call, which Docket\'s instructions tell it to read before its first work in a project.</p>'
             + shot('guide', 'The Guide page inside Docket: one guide in nine parts, each a page of its own, with its contents in the navigation on the left.',
                    '<b>The guide.</b> One guide in nine parts, from what a project on Docket has to be to who decides what, then the key to the Loop page and the sources, each a page of its own, with its contents in the navigation on the left. The same text is given to a person here, to an agent through its connection, and at a terminal: <code>docket guide</code> lists its parts, and <code>docket guide &lt;part&gt;</code> gives one.')),
        ]),
        ('How Docket runs the flow', 'What Docket records and checks at each step of Feature Promotion Flow.', [
            ('record-branch', 'The record has its own branch',
             '<p class="say">The record is kept on <code>docket-record</code>: <code>main</code> plus everything recorded since. Work is cut only from it, so a work item, its scenarios and the evidence of its attempts and tests travel in the same history as the code that delivers it, and a build carries its own work items.</p>'
             '<p class="note">Why the record has a branch of its own, and what each branch holds, are in the second tab: <a href="#d-why">Why it exists</a> and <a href="#d-holds">What each branch holds</a>.</p>'),
            ('each-step', 'What is recorded at each step', cards(STEPS)),
            ('guards', 'What keeps the flow straight', cards(GUARDS, 'gives two')),
            ('its-skills', 'Its own skills',
             '<p class="say">Docket installs five of the flow\'s skills as the standards write them, each with a note that a project on Docket reads it together with <code>docket-flow</code>, which governs where they differ, and two of its own. Setting a project up is done by its own adoption skill, in place of the flow\'s. The flow\'s skills are in the <a href="#s-overview">Skills</a> tab; Docket\'s own two are these.</p>'
             + '<ul class="gives two">' + ''.join(f'<li><h3>{esc(t)}</h3><p class="skillname">The skill <code>{esc(n)}</code></p><p>{d}</p></li>' for n, t, d in OWN_SKILLS) + '</ul>'
             + '<p class="note">The text of these two skills is not shown here. It comes with the program: <code>docket skills</code> lists the skills it carries, and <code>docket skills install</code> writes them into a project. It says each file it will write and asks first, and leaves a skill that differs alone unless told to replace it.</p>'),
        ]),
        ('Getting started', 'Getting Docket, and putting a project on it.', [
            ('get', 'Get Docket', get_docket() + '<h3 class="sk" id="sample">Try it on the sample</h3>' + sample()),
            ('start', 'From a project to a project on Docket', cards(START, 'gives two')
             + '<p class="note">What adopting adds to a project, and what using Docket commits it to, are in the second tab: <a href="#d-adds">What Docket adds to a project</a>.</p>'),
        ]),
    ]
    return {
        'title': 'Docket',
        'lede': 'The program that keeps a project\'s record in its own repository, and runs Feature Promotion Flow: what it does, what it looks like, and how it runs the flow.',
        'intro': 'Docket keeps everything a software project creates as files in the project\'s own repository, and shows that record as pages to a person and through a connection to an agent. It reads where each piece of work stands from the merges in Git, so what it shows is the history, not what someone remembered to set.',
        'repo': f'Docket\'s source is not public. Its programs are published as the release docket-{VERSION} of Lucidex-Group/feature-promotion-flow.',
        'parts': parts,
    }
