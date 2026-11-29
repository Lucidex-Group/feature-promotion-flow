"""Lucidex Group's mark: an L inside a G, drawn as a maze, and turned 45°.

The G is an open square that runs round and turns in toward its centre; the L is the corner inside it. Both are drawn
on a square 210 units across, in bands 36 units wide, and the drawing is centred on the middle of that square before it
is turned. The guide shows the mark on its own (inline), and as an icon on a black rounded square, which build.py writes
to site/images/icon.svg; tools/icons.py renders that icon to the PNG files a browser, a home screen and the skills
package take.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(HERE, '..', 'images', 'icon.svg')
ORANGE = '#de4a0b'
GROUND = '#0d0d0d'
BAND = 36
G = f'M{-BAND / 2:g} 210H210V0H0V102H105'
L = 'M4 156H156V54'
# The turned mark's farthest point from its centre, band included: half the band's outer square, along its diagonal.
REACH = 175


def drawing(color, scale=1):
    """The mark's two lines, centred on 0,0, in the given color."""
    return (f'<g transform="{"scale(%g) " % scale if scale != 1 else ""}rotate(45) translate(-105 -105)" fill="none" '
            f'stroke="{color}" stroke-width="{BAND}"><path d="{G}"/><path d="{L}"/></g>')


def inline(cls='mark'):
    """The mark on its own, for the page, sized by the class it is given."""
    return f'<svg class="{cls}" viewBox="{-REACH} {-REACH} {2 * REACH} {2 * REACH}" aria-hidden="true">{drawing(ORANGE)}</svg>'


def icon():
    """The mark on a black rounded square, as a whole SVG file."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-200 -200 400 400">'
            f'<rect x="-200" y="-200" width="400" height="400" rx="72" fill="{GROUND}"/>{drawing(ORANGE, 0.86)}</svg>\n')
