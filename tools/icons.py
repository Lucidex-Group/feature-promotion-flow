"""Render the guide's icon to the PNG files that cannot take a vector.

    python3 tools/icons.py [path to a Chrome or Chromium program]

Reads site/images/icon.svg, which the build writes from site/source/mark.py, and writes, with a headless Chrome:
site/images/icon-32.png, the browser-tab icon for a browser that takes no SVG icon; site/images/icon-180.png, the
icon a phone shows on its home screen; and plugin/icon.png, 512 pixels, the skills package's icon. It also writes
site/images/icon-png.sha256, the digest of the SVG they came from. Run it after the mark changes, and commit what it
writes. Without an argument it looks for Chrome where macOS and Linux install it.
"""
import hashlib, os, shutil, subprocess, sys, tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SOURCE = os.path.join(ROOT, 'site', 'images', 'icon.svg')
# The SHA-256 of the icon.svg the PNGs were rendered from, so the suite can tell when they are out of date.
RENDERED_FROM = os.path.join(ROOT, 'site', 'images', 'icon-png.sha256')
OUTPUTS = [(os.path.join(ROOT, 'site', 'images', 'icon-32.png'), 32),
           (os.path.join(ROOT, 'site', 'images', 'icon-180.png'), 180),
           (os.path.join(ROOT, 'plugin', 'icon.png'), 512)]
CHROMES = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
           '/Applications/Chromium.app/Contents/MacOS/Chromium',
           'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser']


def chrome():
    if len(sys.argv) > 1:
        return sys.argv[1]
    for candidate in CHROMES:
        found = candidate if os.path.isfile(candidate) else shutil.which(candidate)
        if found:
            return found
    raise SystemExit('No Chrome or Chromium found; give the path to one as the argument.')


def render(program, svg, out, size):
    with tempfile.TemporaryDirectory() as tmp:
        page = os.path.join(tmp, 'icon.html')
        with open(page, 'w') as f:
            f.write(f'<!doctype html><html><head><style>html,body{{margin:0;background:transparent}}'
                    f'svg{{display:block;width:{size}px;height:{size}px}}</style></head><body>{svg}</body></html>')
        shot = os.path.join(tmp, 'icon.png')
        done = subprocess.run([program, '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                               '--default-background-color=00000000', f'--window-size={size},{size}',
                               f'--screenshot={shot}', 'file://' + page], capture_output=True, text=True)
        if done.returncode or not os.path.isfile(shot):
            raise SystemExit(f'Chrome did not render {os.path.relpath(out, ROOT)}: ' + (done.stderr or done.stdout).strip()[-300:])
        shutil.move(shot, out)


def main():
    program = chrome()
    svg = open(SOURCE).read()
    for out, size in OUTPUTS:
        render(program, svg, out, size)
        print(os.path.relpath(out, ROOT))
    with open(RENDERED_FROM, 'w') as f:
        f.write(hashlib.sha256(svg.encode()).hexdigest() + '\n')
    print(os.path.relpath(RENDERED_FROM, ROOT))


main()
