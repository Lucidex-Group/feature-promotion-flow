"""The second tab: Feature Promotion Flow as a project on Docket runs it, built from Docket's own guide.

Docket carries its guide, and a running Docket gives it at GET /api/guide. A copy taken from the released program is
pinned for each Docket release this site describes, in docket-guide/<version>.json, and this module lays it out as the
public guide's other tabs are laid out. The words, figures and tables are Docket's, under CC BY 4.0. What is the public
site's alone is here: the card that points to the Docket tab, the repository line, and the footer.

Docket's guide is not a fixed format: its shape and its ids can change in any release. So nothing here guesses. A part,
a section or a link this module does not know stops the build and names it, and a new Docket release is taken in by
pinning its copy and bringing the maps below up to it.
"""
import json
import os
import re

from docket_app import VERSION


def public_foot(foot):
    """The guide's foot without any sentence that names a commit: Docket's guide may say which commit of the
    development standards its skills were taken from, and those standards are not public."""
    kept = [s for s in re.split(r'(?<=\.)\s+', foot.strip()) if not re.search(r'\bcommit [0-9a-f]{7,40}\b', s)]
    return ' '.join(kept)

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, 'docket-guide', f'{VERSION}.json')
# The marks of the Loop page's key. Docket's app draws them, and its guide carries only their names, so this site keeps
# a copy of each as Docket draws it, taken from the released program's Guide page, for the release it describes.
MARKS = os.path.join(HERE, 'docket-guide', f'{VERSION}-marks.json')

# Docket's parts, in order, as the public tab numbers them; its sources become the tab's reference page.
PARTS = ['project', 'why', 'flow', 'releases', 'trouble', 'mistakes', 'who']
SOURCES = 'sources'
# Docket's key to its Loop page: a part of its guide that describes the page and adds nothing to the method. The Docket
# tab shows it beside the Loop page, so this tab keeps following the first one section by section.
KEY = 'loop'
KEY_SECTION = 'the-loop-s-marks'
# Docket's section ids, and the shorter ids this tab has always used, kept so that links people have saved still lead there.
IDS = {
    'what-using-docket-commits-a-project-to': 'commits',
    'what-docket-keeps': 'keeps',
    'what-docket-adds-to-a-project': 'adds',
    'a-project-with-no-docket-record-branch': 'not-moved',
    'why-it-exists-and-why-the-record-has-its-own-branch': 'why',
    'its-limits-stated-first': 'limits',
    'where-docket-keeps-your-tickets': 'tracker',
    'what-the-parts-add-up-to': 'addup',
    'problems-teams-commonly-report-and-what-this-does-about-them': 'problems',
    'working-with-ai-agents': 'agents',
    'the-road-from-the-record-to-main': 'road',
    'one-feature-step-by-step': 'steps',
    'seeing-a-feature-before-it-is-tested': 'see',
    'the-checks-in-order': 'checks',
    'what-makes-a-feature-eligible-for-stage': 'eligible',
    'what-each-branch-holds': 'holds',
    'where-everyone-works': 'folders',
    'a-release': 'release',
    'rebuilding-development-after-a-release': 'rebuild',
    'the-whole-cycle-as-a-loop': 'loop',
    'the-testing-process': 'testing',
    'how-the-history-says-where-work-is-and-how-a-release-is-named': 'history',
    'rework-after-a-code-review': 'rework',
    'when-a-feature-fails-on-stage': 'fails',
    'when-items-need-to-come-out-of-development': 'comeout',
    'a-hotfix': 'hotfix',
    'a-bad-release-already-on-main': 'rollback',
    'resolving-a-conflict': 'conflict',
    'features-that-require-each-other': 'coordination',
    'why-every-branch-is-cut-from-the-record': 'cut',
    'the-other-mistakes-in-pairs': 'mistakes',
    'who-may-do-what-without-asking': 'who',
}
# Links inside Docket's app, and where each leads in this tab.
LINKS = {
    '#/guide/flow/what-each-branch-holds': '#holds',
    '#/guide/sources': '#sources',
    '#/guide/why/why-it-exists-and-why-the-record-has-its-own-branch': '#why',
}


def stop(problem):
    raise SystemExit(f'Docket\'s guide {VERSION} ({os.path.relpath(GUIDE)}): {problem}. Bring docket.py up to it; nothing has been built.')


def links(html):
    """Docket's in-app links as links in this tab; any other in-app link stops the build."""
    unknown = sorted(set(re.findall(r'href="(#/[^"]*)"', html)) - set(LINKS))
    if unknown:
        stop('links this tab does not know: ' + ', '.join(unknown))
    return re.sub(r'href="(#/[^"]*)"', lambda m: f'href="{LINKS[m.group(1)]}"', html)


def inner(section):
    """A section's content without its own <section> and <header>, which this site's builder writes."""
    html = section['html']
    m = re.fullmatch(r'<section id="([^"]+)"[^>]*>\s*<header>.*?</header>(.*)</section>\s*', html, re.S)
    if not m or m.group(1) != section['id']:
        stop(f'section {section["id"]} is not a <section> with its header first')
    return links(m.group(2))


def whole(section, our):
    """A section kept whole, as the opening sections of a part are, with this tab's id."""
    html = section['html']
    if not html.startswith(f'<section id="{section["id"]}"'):
        stop(f'section {section["id"]} does not open with its own id')
    return links(html.replace(f'id="{section["id"]}"', f'id="{our}"', 1))


def loop_key():
    """Docket's key to the Loop page, for the Docket tab: its lede, and its body with each mark drawn as Docket draws it."""
    d = json.load(open(GUIDE))
    key = next((p for p in d['parts'] if p.get('name') == KEY), None)
    if key is None or [s['id'] for s in key['sections']] != [KEY_SECTION]:
        stop(f'no part "{KEY}" holding the one section {KEY_SECTION}')
    m = re.match(r'\s*<p class="lede">(.*?)</p>(.*)', inner(key['sections'][0]), re.S)
    if not m:
        stop(f'section {KEY_SECTION} does not open with its lede')
    marks = json.load(open(MARKS))
    named = re.findall(r'<span class="lmark" data-mark="([^"]+)"></span>', m.group(2))
    if not named or sorted(set(named)) != sorted(marks):
        stop(f'marks the key names and {os.path.relpath(MARKS)} does not draw: '
             + (', '.join(sorted(set(named) - set(marks))) or 'none')
             + '; marks drawn that the key does not name: ' + (', '.join(sorted(set(marks) - set(named))) or 'none'))
    body = re.sub(r'<span class="lmark" data-mark="([^"]+)"></span>',
                  lambda x: f'<span class="lmark" aria-hidden="true">{marks[x.group(1)]}</span>', m.group(2))
    return {'title': key['sections'][0]['title'], 'for': key['for'], 'lede': m.group(1), 'html': body}


# Where the guide Docket carries is behind the method. It is this site's own, shown at the top of the tab, above everything of Docket's guide but its title and first line, and is
# taken out when a Docket release brings its guide up to the method.
BEHIND = ('<p class="note"><b>Where this tab is behind the method.</b> This tab is Docket\'s own guide, shown as Docket carries it, '
          'and it states some rules as they stood before December 13, 2026. It says that no test is run on <code>development</code>. '
          'Since then, after each merge into <code>development</code>, the tests the merged feature shares with another unreleased feature '
          'are run, and at promotion <code>main</code>\'s files are checked to be exactly <code>stage</code>\'s before the tags. '
          'The Feature Promotion Flow tab states the method as it now is. Each place where Docket or its guide is behind, and what an agent '
          'does meanwhile, is among Docket\'s known limits, under Get Docket in the Docket tab.</p>')


def doc():
    d = json.load(open(GUIDE))
    for key in ('title', 'text', 'flow', 'parts', 'foot'):
        if key not in d:
            stop(f'no "{key}"')
    names = [p.get('name') for p in d['parts']]
    if names != PARTS + [KEY, SOURCES]:
        stop(f'parts {names}, where this tab expects {PARTS + [KEY, SOURCES]}')
    seen = [s['id'] for p in d['parts'] if p['name'] != KEY for s in p['sections']]
    if sorted(seen) != sorted(IDS):
        stop('sections this tab does not know: ' + ', '.join(sorted(set(seen) - set(IDS)))
             + '; sections it expects and does not find: ' + ', '.join(sorted(set(IDS) - set(seen))))
    parts = {p['name']: p for p in d['parts']}

    first = [{'id': 'docket', 'title': 'What Docket is',
              'html': '<section id="docket"><header><h2>What Docket is</h2></header><p class="say">What Docket is, what it does, what its pages look like, how it runs the flow, and where to get it are in the <a href="#a-overview">Docket</a> tab. This tab is the flow as a project on Docket runs it, in the words of the guide Docket carries.</p></section>'}]
    first += [{'id': IDS[s['id']], 'title': s['title'], 'html': whole(s, IDS[s['id']])} for s in parts['project']['sections']]
    why = [s for s in parts['why']['sections'] if s['number'] == 0]
    if len(why) != 1:
        stop('Part 2 does not open with exactly one unnumbered section')
    legend = parts['flow'].get('lead') or {}
    if not legend.get('html', '').startswith('<div class="legend">'):
        stop('Part 3 does not open with its legend')
    # This site spaces the block that opens a part with the class "top".
    legend = legend['html'].replace('<div class="legend">', '<div class="top legend">', 1)

    sections = []
    for n, name in enumerate(PARTS, 1):
        for s in parts[name]['sections']:
            if s['number'] == 0:
                continue
            body = inner(s)
            m = re.match(r'\s*<p class="lede">(.*?)</p>(.*)', body, re.S)
            if not m:
                stop(f'section {s["id"]} does not open with its lede')
            sections.append((n, IDS[s['id']], s['title'], m.group(1), m.group(2)))
    unnumbered = [s['id'] for name in PARTS[2:] for s in parts[name]['sections'] if s['number'] == 0]
    if unnumbered:
        stop('unnumbered sections after Part 2, which this tab has no place for: ' + ', '.join(unnumbered))
    sources = parts[SOURCES].get('lead') or {}
    if 'html' not in sources:
        stop('the sources have no table')

    return {
        'name': 'With Docket',
        'title': 'Feature Promotion Flow with Docket',
        'lede': d['text'],
        'notice': BEHIND,
        'intro': re.sub(r'`([^`]+)`', r'<code>\1</code>', d['flow']['text']),
        'parts': [(parts[name]['title'], parts[name]['for']) for name in PARTS],
        'first': first,
        'repo': ('', '', f'From the guide Docket {VERSION} carries. Docket\'s source is not public; its programs are published as a release of this repository: see Get Docket in the Docket tab.'),
        'why': {'id': 'why', 'title': why[0]['title'], 'html': whole(why[0], 'why')},
        'legend': links(legend),
        'sections': sections,
        'sources': links(sources['html']),
        'sources_desc': parts[SOURCES]['for'],
        'footer': f'{public_foot(d["foot"])} Laid out here from the guide Docket {VERSION} carries; the standards are Lucidex Group\'s own.',
    }
