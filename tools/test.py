"""The project's tests: the site builds and is whole, and the skills package is a plugin that stands alone.

    python3 tools/test.py

Prints a line for each check and exits 1 if any fails.
"""
import os, re, subprocess, sys, tempfile, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PLUGIN = os.path.join(ROOT, 'plugin')
SKILLS = ['feature-promotion-flow', 'fpf-set-up-project', 'fpf-start-feature', 'fpf-build-to-development', 'fpf-release', 'fpf-hotfix']
# What a stand-alone package must not lean on: a folder or a commit only its authors have, another product, or wording about one particular person.
PRIVATE = re.compile(r'~/Development/(?!worktrees/|<Project>)|docket|global instructions|commit [0-9a-f]{7}|\b(he|his|him)\b', re.I)
failures = []


def check(name, problem):
    print(('ok    ' if not problem else 'FAIL  ') + name + (': ' + problem if problem else ''))
    if problem:
        failures.append(name)


def run(*cmd):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


def package_files():
    for folder, _, names in os.walk(PLUGIN):
        for name in names:
            if name.endswith(('.md', '.json')):
                yield os.path.join(folder, name)


def the_site_builds():
    done = run(sys.executable, os.path.join('site', 'source', 'build.py'))
    if done.returncode or done.stdout.strip() != 'ok':
        return 'the build did not print ok: ' + (done.stderr or done.stdout).strip()[-300:]
    page = open(os.path.join(ROOT, 'site', 'index.html')).read()
    ids = re.findall(r' id="([\w-]+)"', page)
    twice = sorted({i for i in ids if ids.count(i) > 1})
    nowhere = sorted(set(re.findall(r' href="#([\w-]+)"', page)) - set(ids))
    if twice:
        return 'places named twice: ' + ', '.join(twice)
    if nowhere:
        return 'links that lead nowhere: ' + ', '.join(nowhere)
    files = sorted(set(re.findall(r' (?:src|href)="(images/[^"]+)"', page)))
    missing = [f for f in files if not os.path.isfile(os.path.join(ROOT, 'site', f))]
    return 'images the page names that are not there: ' + ', '.join(missing) if missing else ''


def switching_tabs_leads_where_it_should():
    """The tab rules in site/source/tabs.js, run with Node against the places in the built page."""
    page = open(os.path.join(ROOT, 'site', 'index.html')).read()
    ids = re.findall(r' id="([\w-]+)"', page)
    # A section of the Skills or Docket tab may share its place name with one in another tab only where it shares its title
    # too, because switching tabs goes to the section of the same place name.
    titles = dict(re.findall(r' id="([\w-]+)"><header>(?:<span class="num">\d+</span>)?<h2>(.*?)</h2>', page))
    tabs = {'': {i for i in ids if not re.match(r'[dasr]-', i)}}
    tabs.update({p: {i[2:] for i in ids if i.startswith(p)} for p in ('d-', 's-', 'a-', 'r-')})
    common = {'overview'} | {i for i in ids if re.fullmatch(r'part-\d+', i)}
    shared = sorted({f'{p}{k}' for p in ('s-', 'a-', 'r-') for q in tabs if q != p and not (p == 'a-' and q == 's-') and not (p == 'r-' and q in ('s-', 'a-'))
                     for k in (tabs[p] & tabs[q]) - common if titles.get(p + k) != titles.get(q + k)})
    if shared:
        return 'the Skills, Docket or Releases tab has sections named as in another tab but titled differently, so switching would land on an unrelated one: ' + ', '.join(shared)
    # Each case: the place the reader is at, its part, and where each of the five tabs should then lead.
    cases = [
        ('', 'overview', 'part-1', ['overview', 's-overview', 'd-overview', 'a-overview', 'r-overview']),
        ('road', 'road', 'part-3', ['road', 's-overview', 'd-road', 'a-overview', 'r-overview']),
        ('d-why', 'why', 'part-2', ['why', 's-overview', 'd-why', 'a-overview', 'r-overview']),
        ('part-2', 'part-2', 'part-2', ['part-2', 's-overview', 'd-part-2', 'a-overview', 'r-overview']),
        ('d-adds', 'adds', 'part-1', ['part-1', 's-overview', 'd-adds', 'a-overview', 'r-overview']),
        ('a-releases', 'releases', 'part-2', ['overview', 's-overview', 'd-overview', 'a-releases', 'r-overview']),
        ('a-part-3', 'part-3', 'part-3', ['overview', 's-overview', 'd-overview', 'a-part-3', 'r-overview']),
        ('d-docket', 'docket', 'part-1', ['part-1', 's-overview', 'd-docket', 'a-docket', 'r-overview']),
        ('a-docket', 'docket', 'part-1', ['overview', 's-overview', 'd-docket', 'a-docket', 'r-overview']),
        ('s-install', 'install', 'part-1', ['overview', 's-install', 'd-overview', 'a-overview', 'r-overview']),
        ('s-part-3', 'part-3', 'part-3', ['overview', 's-part-3', 'd-overview', 'a-overview', 'r-overview']),
        ('r-overview', 'overview', 'part-1', ['overview', 's-overview', 'd-overview', 'a-overview', 'r-overview']),
        ('r-v0-6-0', 'v0-6-0', 'part-1', ['overview', 's-overview', 'd-overview', 'a-overview', 'r-v0-6-0']),
        ('r-every-release', 'every-release', 'part-1', ['overview', 's-overview', 'd-overview', 'a-overview', 'r-every-release']),
    ]
    script = ("const T = require(process.argv[1]); const ids = new Set(JSON.parse(process.argv[2])); const cases = JSON.parse(process.argv[3]);"
              "const out = cases.map(([id, key, part]) => { const p = T.parts(id); return [p.doc, p.key, ['flow', 'skills', 'docket', 'app', 'releases'].map(t => T.target(t, p.doc, key, part, x => ids.has(x)))]; });"
              "console.log(JSON.stringify(out));")
    import json
    done = run('node', '-e', script, os.path.join(ROOT, 'site', 'source', 'tabs.js'), json.dumps(ids), json.dumps(cases))
    if done.returncode:
        return 'node could not run the tab rules: ' + (done.stderr or done.stdout).strip()[-300:]
    for (id, key, _, want), (doc, got_key, got) in zip(cases, json.loads(done.stdout)):
        if got_key != key:
            return f'the place "{id or "(none)"}" was read as "{got_key}" in the {doc} guide'
        if got != want:
            return f'from "{id or "(none)"}" the tabs lead to {got}, not {want}'
    return ''


def the_plugin_is_valid():
    for target in ('plugin', '.'):
        done = run('claude', 'plugin', 'validate', target)
        if done.returncode:
            return f'claude plugin validate {target} failed: ' + (done.stdout + done.stderr).strip()[-300:]
    return ''


def every_skill_loads():
    found = sorted(os.listdir(os.path.join(PLUGIN, 'skills')))
    if found != sorted(SKILLS):
        return f'the skills are {found}'
    for skill in SKILLS:
        text = open(os.path.join(PLUGIN, 'skills', skill, 'SKILL.md')).read()
        front = re.match(r'---\nname: ([\w-]+)\ndescription: "(.+)"\n---\n', text)
        if not front or front.group(1) != skill:
            return f'{skill}: the front matter does not name it'
        if 'Use ' not in front.group(2) and 'Load ' not in front.group(2):
            return f'{skill}: the description does not say when to use it'
    return ''


def the_package_stands_alone():
    for path in package_files():
        text = open(path).read()
        hit = re.search(r'global instructions|commit [0-9a-f]{7}', text, re.I) if path.endswith('README.md') else PRIVATE.search(text)
        if hit:
            return f'{os.path.relpath(path, ROOT)} refers to "{hit.group(0)}"'
        for link in re.findall(r'\]\(([^)#]+)\)', text):
            if not link.startswith('http') and not os.path.exists(os.path.join(os.path.dirname(path), link)):
                return f'{os.path.relpath(path, ROOT)} points to {link}, which is not in the package'
    return ''


def a_zip_can_be_made():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, 'package.zip')
        done = run(sys.executable, os.path.join('tools', 'package.py'), out)
        if done.returncode:
            return done.stderr.strip()[-300:]
        names = zipfile.ZipFile(out).namelist()
        if any(not n.startswith('feature-promotion-flow/') for n in names):
            return 'the zip holds something outside the package'
        need = ['feature-promotion-flow/.claude-plugin/plugin.json'] + [f'feature-promotion-flow/skills/{s}/SKILL.md' for s in SKILLS]
        missing = [n for n in need if n not in names]
        if missing:
            return 'the zip lacks ' + ', '.join(missing)
        zipfile.ZipFile(out).extractall(tmp)
        done = run('claude', 'plugin', 'validate', os.path.join(tmp, 'feature-promotion-flow'))
        return 'the unpacked zip is not a valid plugin' if done.returncode else ''


def the_docket_tab_stops_on_what_it_does_not_know():
    """The second tab is built from Docket's pinned guide; a part, a section or a link it does not know must stop the build,
    naming it, and so must a mark of the Loop page's key that this site has no drawing of."""
    import copy, importlib, json
    sys.path.insert(0, os.path.join(ROOT, 'site', 'source'))
    docket = importlib.import_module('docket')
    real = json.load(open(docket.GUIDE))
    def unknown_section(d):
        d['parts'][2]['sections'][1]['id'] = 'a-section-no-one-mapped'
        return 'a-section-no-one-mapped'
    def unknown_link(d):
        s = d['parts'][2]['sections'][1]
        s['html'] = s['html'].replace('</section>', '<a href="#/guide/nowhere">x</a></section>', 1)
        return '#/guide/nowhere'
    def missing_part(d):
        d['parts'] = [p for p in d['parts'] if p['name'] != 'mistakes']
        return 'mistakes'
    def undrawn_mark(d):
        s = next(p for p in d['parts'] if p['name'] == docket.KEY)['sections'][0]
        s['html'] = s['html'].replace('</ul>', '<li><span class="lmark" data-mark="a-mark-no-one-drew"></span>x</li></ul>', 1)
        return 'a-mark-no-one-drew'
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        for change, build in ((unknown_section, docket.doc), (unknown_link, docket.doc), (missing_part, docket.doc), (undrawn_mark, docket.loop_key)):
            d = copy.deepcopy(real)
            named = change(d)
            path = os.path.join(tmp, 'guide.json')
            json.dump(d, open(path, 'w'))
            docket.GUIDE = path
            try:
                build()
                problems.append(f'{change.__name__.replace("_", " ")}: the tab was built')
            except SystemExit as stop:
                if named not in str(stop):
                    problems.append(f'{change.__name__.replace("_", " ")}: it stopped without naming {named}')
    docket.GUIDE = os.path.join(ROOT, 'site', 'source', 'docket-guide', f'{docket.VERSION}.json')
    return '; '.join(problems)


def the_docket_footer_names_no_commit():
    """Docket's guide may name the commit of the private standards its skills came from; the public footer never does."""
    import copy, importlib, json
    sys.path.insert(0, os.path.join(ROOT, 'site', 'source'))
    docket = importlib.import_module('docket')
    pinned = os.path.join(ROOT, 'site', 'source', 'docket-guide', f'{docket.VERSION}.json')
    real = json.load(open(pinned))
    named = re.compile(r'\bcommit [0-9a-f]{7,40}\b')
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        d = copy.deepcopy(real)
        d['foot'] = d['foot'].rstrip() + ' The skills this build delivers were taken from the development standards at commit 0123abc, of December 2, 2026.'
        for label, guide in (('the pinned guide', real), ('a guide whose foot names a commit', d)):
            path = os.path.join(tmp, 'guide.json')
            json.dump(guide, open(path, 'w'))
            docket.GUIDE = path
            footer = docket.doc()['footer']
            if named.search(footer):
                problems.append(f'{label}: the footer names a commit')
            if not footer.strip():
                problems.append(f'{label}: the footer is empty')
    docket.GUIDE = pinned
    return '; '.join(problems)


def the_loop_marks_follow_the_theme():
    """The Loop page's key reads in the light and the dark theme as Docket draws it: no mark holds a fixed color, and
    each ring's color the marks use is given in shell.css for the light theme and again for the dark."""
    import json
    folder = os.path.join(ROOT, 'site', 'source', 'docket-guide')
    css = open(os.path.join(ROOT, 'site', 'source', 'shell.css')).read()
    problems = []
    for name in sorted(n for n in os.listdir(folder) if n.endswith('-marks.json')):
        marks = json.load(open(os.path.join(folder, name)))
        for key, svg in marks.items():
            paints = re.findall(r' (?:fill|stroke)="([^"]*)"', svg) + re.findall(r'(?:^|;|")\s*(?:fill|stroke):([^;"]*)', svg)
            fixed = [v for v in paints if v.strip() != 'none' and not v.strip().startswith(('var(', 'color-mix('))]
            if fixed:
                problems.append(f'{name}: {key} holds a fixed color {fixed[0]}')
        for var in sorted(set(re.findall(r'var\((--lf-[a-z]+)\)', ''.join(marks.values())))):
            if len(re.findall(re.escape(var) + r':', css)) < 3:
                problems.append(f'{var} is not given for the light theme and both ways of asking for the dark')
    return '; '.join(problems)


def the_sample_is_served_with_the_offered_docket():
    """The Docket tab offers one Docket release and says the sample is served with a release; they are the same, so a
    reader who takes the offered program can open the sample."""
    import importlib
    sys.path.insert(0, os.path.join(ROOT, 'site', 'source'))
    app = importlib.import_module('docket_app')
    if app.SAMPLE_DOCKET != app.VERSION:
        return f'the sample is served with Docket {app.SAMPLE_DOCKET}, but the tab offers {app.VERSION}'
    page = open(os.path.join(ROOT, 'site', 'index.html')).read()
    if f'It is served with Docket {app.VERSION}' not in page or app.SAMPLE not in page:
        return 'the built page does not name the sample\'s repository and the release it is served with'
    return ''


def no_pinned_guide_names_a_commit():
    """The copies of Docket's guide kept in this public repository hold no commit id: Docket's guide may name one of
    the development standards, which are not public, and it is left out when the copy is pinned."""
    folder = os.path.join(ROOT, 'site', 'source', 'docket-guide')
    named = re.compile(r'commit[`:\s]*[0-9a-f]{7,40}\b', re.I)
    found = [f'{name}: "{m.group(0)}"' for name in sorted(os.listdir(folder)) for m in named.finditer(open(os.path.join(folder, name)).read())]
    return '; '.join(found)


def every_release_has_its_notes():
    """Every version tag of the guide has an entry in site/source/releases.json, on the date of its tagged commit; every entry but the newest, the release being made, has its tag; and each entry's notes can be written."""
    import importlib
    sys.path.insert(0, os.path.join(ROOT, 'site', 'source'))
    releases = importlib.import_module('releases')
    try:
        entries = {e['version']: e for e in releases.load()}
        for v in entries:
            releases.notes(v)
    except SystemExit as stop:
        return str(stop)
    tags = [t for t in run('git', 'tag', '-l', 'v*').stdout.split() if re.fullmatch(r'v\d+\.\d+\.\d+', t)]
    if not tags:
        return 'the repository has no version tags to check against; fetch them (git fetch --tags)'
    missing = sorted((t for t in tags if t not in entries), key=releases.key)
    if missing:
        return 'version tags with no entry in releases.json: ' + ', '.join(missing)
    untagged = [v for v in list(entries)[1:] if v not in tags]
    if untagged:
        return 'releases older than the newest with no version tag: ' + ', '.join(untagged)
    wrong = [f'{t} is dated {entries[t]["date"]} but its commit {run("git", "log", "-1", "--format=%cs", t).stdout.strip()}'
             for t in tags if run('git', 'log', '-1', '--format=%cs', t).stdout.strip() != entries[t]['date']]
    return '; '.join(wrong)


def the_icons_are_there():
    """The package's manifest names its icon, and every icon is a PNG of the size it is named for."""
    import hashlib, json, struct
    manifest = json.load(open(os.path.join(PLUGIN, '.claude-plugin', 'plugin.json')))
    if not manifest.get('icon'):
        return 'the package\'s manifest names no icon'
    named = os.path.normpath(os.path.join(PLUGIN, manifest['icon']))
    if not named.startswith(PLUGIN + os.sep):
        return f'the manifest\'s icon {manifest["icon"]} is outside the package'
    for path, size in [(named, 512), (os.path.join(ROOT, 'site', 'images', 'icon-32.png'), 32), (os.path.join(ROOT, 'site', 'images', 'icon-180.png'), 180)]:
        if not os.path.isfile(path):
            return f'{os.path.relpath(path, ROOT)} is not there'
        head = open(path, 'rb').read(24)
        if head[:8] != b'\x89PNG\r\n\x1a\n' or struct.unpack('>II', head[16:24]) != (size, size):
            return f'{os.path.relpath(path, ROOT)} is not a {size} by {size} PNG'
    svg = open(os.path.join(ROOT, 'site', 'images', 'icon.svg')).read()
    stamp = os.path.join(ROOT, 'site', 'images', 'icon-png.sha256')
    if not os.path.isfile(stamp) or open(stamp).read().strip() != hashlib.sha256(svg.encode()).hexdigest():
        return 'the PNG icons were not rendered from the current icon.svg; run python3 tools/icons.py'
    return ''


check('The site builds, with no place named twice, no link that leads nowhere and no image missing', the_site_builds())
check('The tab built from Docket\'s guide stops the build, naming what it does not know: a section, an in-app link, a missing part, a mark of the Loop page\'s key with no drawing', the_docket_tab_stops_on_what_it_does_not_know())
check('The footer of the tab built from Docket\'s guide names no commit, even where Docket\'s guide does', the_docket_footer_names_no_commit())
check('No copy of Docket\'s guide kept here names a commit', no_pinned_guide_names_a_commit())
check('The sample is served with the Docket release the Docket tab offers', the_sample_is_served_with_the_offered_docket())
check('Every mark of the Loop page\'s key takes its colors from the theme, as Docket\'s do, in the light and the dark', the_loop_marks_follow_the_theme())
check('Switching tabs leads to the same place, the same part, or the overview, as the guide says', switching_tabs_leads_where_it_should())
check('The package is a valid plugin, and the repository a valid marketplace', the_plugin_is_valid())
check('Every skill loads: a name matching its folder and a description that says when to use it', every_skill_loads())
check('The package stands alone: no private reference, and every file it points to is inside it', the_package_stands_alone())
check('The package names its icon, and every icon is a PNG of its size, rendered from the current mark', the_icons_are_there())
check('A zip can be made that unpacks to the plugin and nothing else', a_zip_can_be_made())
check('Every version tag has its release notes, on the date of its tagged commit, every older release has its tag, and every entry\'s notes can be written', every_release_has_its_notes())
sys.exit(1 if failures else 0)
