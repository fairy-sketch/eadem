# Lotti, der Software-Lotse von megasoft: flache Figur im Instagram-Stil
NAVY = '#16243F'
BLUE = '#4A63E0'
BLUE_D = '#3651CF'
DBLUE = '#1F2FA0'
ORANGE = '#E9803F'
ORANGE_D = '#C9652B'
CREAM = '#F2ECE6'
GREY = '#D6D6D6'
MAG = '#A3307A'
INK = '#16243F'


def arm(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{BLUE}" stroke-width="15" stroke-linecap="round"></path>'


def hand(x, y):
    return f'<circle cx="{x}" cy="{y}" r="8.5" fill="{CREAM}"></circle>'


def compass(x, y, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{ORANGE}" stroke-width="4"></circle>'
            f'<polygon points="{x},{y - r + 5} {x + 4},{y} {x},{y + r - 5} {x - 4},{y}" fill="{DBLUE}"></polygon>'
            f'<polygon points="{x},{y - r + 5} {x + 4},{y} {x - 4},{y}" fill="{MAG}"></polygon>'
            f'<circle cx="{x}" cy="{y}" r="2.2" fill="{CREAM}"></circle>')


def magnifier(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="16" fill="#DCE4FB" fill-opacity="0.35" stroke="{ORANGE}" stroke-width="6"></circle>'
            f'<path d="M{x + 11} {y + 11} l14 14" stroke="{ORANGE_D}" stroke-width="8" stroke-linecap="round"></path>')


def shield(x, y):
    return (f'<path d="M{x} {y - 26} l24 9 v17 c0 17 -11 28 -24 33 c-13 -5 -24 -16 -24 -33 v-17z" fill="{DBLUE}"></path>'
            f'<path d="M{x} {y - 26} l24 9 v17 c0 17 -11 28 -24 33z" fill="{BLUE_D}"></path>'
            f'<path d="M{x - 9} {y + 2} l6 6 l12 -13" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"></path>')


def box(x, y):
    return (f'<rect x="{x - 18}" y="{y - 16}" width="36" height="32" rx="4" fill="{GREY}"></rect>'
            f'<rect x="{x - 18}" y="{y - 16}" width="36" height="8" rx="3" fill="#BDBDBD"></rect>'
            f'<path d="M{x - 7} {y + 4} l5 5 l10 -10" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"></path>')


def lotti(pose='hallo', shadow=True):
    """Figur in einem 220 x 250 Feld."""
    p = []
    if shadow:
        p.append(f'<ellipse cx="110" cy="238" rx="58" ry="8" fill="#000000" fill-opacity="0.22"></ellipse>')
    # Beine und Schuhe
    p.append(f'<rect x="80" y="198" width="18" height="34" rx="8" fill="{DBLUE}"></rect>'
             f'<rect x="122" y="198" width="18" height="34" rx="8" fill="{DBLUE}"></rect>'
             f'<ellipse cx="86" cy="233" rx="15" ry="7" fill="{ORANGE}"></ellipse>'
             f'<ellipse cx="134" cy="233" rx="15" ry="7" fill="{ORANGE}"></ellipse>')
    # Arme hinter dem Körper je nach Pose
    left, right, item = {
        'hallo':   ((52, 128, 26, 96), (168, 132, 190, 156), compass(196, 166)),
        'zeigen':  ((52, 132, 34, 160), (168, 124, 202, 92), ''),
        'suchen':  ((52, 132, 34, 160), (168, 130, 188, 146), magnifier(196, 140)),
        'schuetzen': ((52, 130, 32, 152), (168, 130, 186, 150), shield(196, 154)),
    }[pose]
    p.append(arm(*left))
    p.append(arm(*right))
    # Körper: abgerundete Software-Box mit Schattenseite
    p.append(f'<rect x="48" y="84" width="124" height="126" rx="32" fill="{BLUE}"></rect>'
             f'<path d="M140 84 h0 a32 32 0 0 1 32 32 v62 a32 32 0 0 1 -32 32 h-6 a28 28 0 0 0 20 -28 v-70 a28 28 0 0 0 -20 -28z" fill="{BLUE_D}"></path>')
    # Gesichtsfeld
    p.append(f'<rect x="64" y="104" width="92" height="64" rx="24" fill="{CREAM}"></rect>'
             f'<ellipse cx="94" cy="132" rx="5.5" ry="7.5" fill="{INK}"></ellipse>'
             f'<ellipse cx="126" cy="132" rx="5.5" ry="7.5" fill="{INK}"></ellipse>'
             f'<circle cx="96" cy="129" r="1.8" fill="#FFFFFF"></circle><circle cx="128" cy="129" r="1.8" fill="#FFFFFF"></circle>'
             f'<circle cx="80" cy="148" r="6" fill="#F2A07A" fill-opacity="0.75"></circle>'
             f'<circle cx="140" cy="148" r="6" fill="#F2A07A" fill-opacity="0.75"></circle>'
             f'<path d="M98 147 q12 10 24 0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"></path>')
    # Brustkachel: drei Software-Kacheln wie auf Instagram
    p.append(f'<rect x="88" y="178" width="12" height="12" rx="2" fill="{CREAM}"></rect>'
             f'<rect x="104" y="178" width="12" height="12" rx="2" fill="{ORANGE}"></rect>'
             f'<rect x="120" y="178" width="12" height="12" rx="2" fill="{DBLUE}"></rect>')
    # Lotsenmütze
    p.append(f'<path d="M58 82 q0 -38 52 -40 q52 2 52 40z" fill="{ORANGE}"></path>'
             f'<rect x="58" y="70" width="104" height="8" fill="{CREAM}"></rect>'
             f'<rect x="46" y="78" width="128" height="12" rx="6" fill="{ORANGE_D}"></rect>'
             f'<circle cx="110" cy="56" r="9" fill="{CREAM}"></circle>'
             f'<polygon points="110,49 112.5,56 110,63 107.5,56" fill="{DBLUE}"></polygon>'
             f'<polygon points="103,56 110,53.5 117,56 110,58.5" fill="{DBLUE}"></polygon>')
    # Hände und Gegenstand vorne
    p.append(hand(left[2], left[3]))
    p.append(hand(right[2], right[3]))
    if pose == 'zeigen':
        p.append(f'<path d="M{right[2]} {right[3]} l8 -8" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"></path>')
    p.append(item)
    return ''.join(p)


def svg(pose='hallo', w=220, h=250, style='', label='Lotti, das megasoft-Maskottchen', shadow=True):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="{style}">'
            f'{lotti(pose, shadow)}</svg>')
