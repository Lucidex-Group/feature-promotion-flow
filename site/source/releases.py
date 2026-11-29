"""The guide's releases: the Releases tab, the version line in the header, and each GitHub Release's notes, all from releases.json.

    python3 releases.py notes <version>   prints the notes for that version's GitHub Release, in Markdown

releases.json holds one entry for each release of the guide, newest first: its version, its date, a title, which skills
package and which Docket it carries, a sentence on what it is, and what it changed. The site and the GitHub Releases are
both drawn from it, so the two cannot differ. A release that is out of order, or that repeats a version, stops the build.
"""
import json, os, re, sys
from datetime import date
from html import escape as esc

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, 'releases.json')
REPO = 'https://github.com/Lucidex-Group/feature-promotion-flow'


def key(version):
    return tuple(int(n) for n in version.lstrip('v').split('.'))


def load():
    entries = json.load(open(SOURCE))
    versions = [e['version'] for e in entries]
    if any(not re.fullmatch(r'v\d+\.\d+\.\d+', v) for v in versions):
        raise SystemExit(f'releases.json: a version is not written v<major>.<minor>.<patch>: {versions}')
    if len(set(versions)) != len(versions) or versions != sorted(versions, key=key, reverse=True):
        raise SystemExit(f'releases.json: the releases are not each named once, newest first: {versions}')
    dates = [e['date'] for e in entries]
    if dates != sorted(dates, reverse=True):
        raise SystemExit(f'releases.json: the dates do not run newest first: {dates}')
    for e in entries:
        date.fromisoformat(e['date'])
        if not e['changes']:
            raise SystemExit(f'releases.json: {e["version"]} says nothing about what it changed')
    return entries


def when(e):
    d = date.fromisoformat(e['date'])
    return f'{d:%B} {d.day}, {d.year}'


def slug(e):
    return e['version'].replace('.', '-')


def docket(e):
    return f'Docket {e["docket"]}' if e['docket'] and e['docket'].startswith('v') else (f'Docket, {e["docket"]}' if e['docket'] else 'Docket not yet published')


def latest():
    return load()[0]


def masthead():
    """The line in the header naming the version the reader has in front of them, leading to its entry."""
    e = latest()
    return (f'<p class="version"><a href="#r-{slug(e)}" data-go="r-{slug(e)}">Version {esc(e["version"][1:])}</a>'
            f'<span>{esc(when(e))}</span><a href="#r-overview" data-go="r-overview">All releases</a></p>')


def section(e):
    carries = f'<p class="carries"><span>Released {esc(when(e))}</span><span>Skills package {esc(e["skills"])}</span><span>{esc(docket(e))}</span></p>'
    changes = ''.join(f'<li>{c}</li>' for c in e['changes'])
    tag = f'<p class="note">Tagged <a href="{REPO}/releases/tag/{e["version"]}" target="_blank" rel="noopener"><code>{e["version"]}</code></a>.</p>'
    return (slug(e), f'{e["version"]}: {e["title"]}', f'{carries}<p class="say">{esc(e["summary"])}</p><ul>{changes}</ul>{tag}')


def doc():
    entries = load()
    table = ''.join(f'<tr><td><a href="#{slug(e)}">{esc(e["version"])}</a></td><td>{esc(when(e))}</td><td>{esc(e["title"])}</td></tr>' for e in entries)
    first = [('every-release', 'Every release',
              '<p class="say">Each release of the guide and its skills, newest first: when it came out, what it changed, and which skills package and which Docket it carries.</p>'
              f'<div class="tablewrap"><table class="skilltable"><thead><tr><th>Version</th><th>Released</th><th>What it is</th></tr></thead><tbody>{table}</tbody></table></div>'
              f'<p class="note">The same notes are published with each release on GitHub, under <a href="{REPO}/releases" target="_blank" rel="noopener">Releases</a>. Docket\'s programs are published there too, as releases of their own named <code>docket-</code> and Docket\'s version.</p>')]
    return {
        'title': 'Releases',
        'lede': 'What each release of the guide and its skills changed.',
        'repo': 'github.com/Lucidex-Group/feature-promotion-flow',
        'intro': f'The guide in front of you is version {esc(entries[0]["version"][1:])}, released {esc(when(entries[0]))}.',
        'parts': [('All releases', 'Every release, newest first.', first + [section(e) for e in entries])],
    }


def notes(version):
    """The notes for one version's GitHub Release, in Markdown, drawn from the same entry as the site."""
    e = next((e for e in load() if e['version'] == version), None)
    if e is None:
        raise SystemExit(f'releases.json has no entry for {version}')
    def md(html):
        return re.sub(r'</?code>', '`', html)
    lines = [f'**{e["title"]}**, released {when(e)}.', '', md(e['summary']), '']
    lines += [f'- {md(c)}' for c in e['changes']]
    lines += ['', f'Skills package {e["skills"]}. {docket(e)}.',
              '', 'The guide: https://lucidex-group.github.io/feature-promotion-flow/ (every release is under the Releases tab).']
    return '\n'.join(lines)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'notes':
        print(notes(sys.argv[2]))
    else:
        raise SystemExit(__doc__)
