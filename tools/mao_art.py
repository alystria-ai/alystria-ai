"""Mao, drawn in code. One source for every Mao the site and README show.

body(uid, live=True)   inline mascot: all moods present, classes for CSS to switch
body(uid, live=False)  a single calm pose for favicons, cards and the banner
Coordinates: face centre (0, 0), hat tip near y -66, shoulders cut at y 50.
"""

NAVY_DK = "#161a52"
APRICOT = "#ffa94d"
GOLD = "#f0b94e"
SKY = "#55b6ff"
MAGENTA = "#ff5cc8"
MINT = "#46e6a8"
INK = "#241a52"


def defs(u):
    return f"""<defs>
  <linearGradient id="{u}hair" gradientUnits="userSpaceOnUse" x1="0" y1="-30" x2="0" y2="42">
    <stop offset="0" stop-color="#ffc27a"/><stop offset=".46" stop-color="{APRICOT}"/><stop offset=".72" stop-color="#7fb6ff"/><stop offset="1" stop-color="#3f86f5"/>
  </linearGradient>
  <linearGradient id="{u}fringe" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffcb86"/><stop offset="1" stop-color="#ff9a3f"/>
  </linearGradient>
  <linearGradient id="{u}lock" gradientUnits="userSpaceOnUse" x1="0" y1="-8" x2="0" y2="40">
    <stop offset="0" stop-color="#ffb55c"/><stop offset=".62" stop-color="#ff9a3f"/><stop offset="1" stop-color="#5eb0ff"/>
  </linearGradient>
  <linearGradient id="{u}iris" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#3a2fb8"/><stop offset=".55" stop-color="#4f8cff"/><stop offset="1" stop-color="#b5ecff"/>
  </linearGradient>
  <linearGradient id="{u}hat" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#3a42a8"/><stop offset="1" stop-color="{NAVY_DK}"/>
  </linearGradient>
  <linearGradient id="{u}robe" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#2f37a0"/><stop offset="1" stop-color="{NAVY_DK}"/>
  </linearGradient>
  <radialGradient id="{u}skin" cx=".5" cy=".4" r=".7">
    <stop offset="0" stop-color="#fff6ec"/><stop offset=".8" stop-color="#ffe9d8"/><stop offset="1" stop-color="#ffd7c0"/>
  </radialGradient>
  <radialGradient id="{u}glow">
    <stop offset="0" stop-color="{APRICOT}" stop-opacity=".5"/><stop offset=".55" stop-color="#9a7bff" stop-opacity=".2"/><stop offset="1" stop-color="#9a7bff" stop-opacity="0"/>
  </radialGradient>
</defs>"""


def eye_open(u):
    out = []
    for s in (-1, 1):
        cx = 11.5 * s
        out.append(
            f'<ellipse cx="{cx}" cy="6" rx="6.6" ry="8.2" fill="url(#{u}iris)"/>'
            f'<ellipse cx="{cx}" cy="5.2" rx="3.1" ry="4.5" fill="#1d1760"/>'
            f'<path d="M{cx-7.4} 3.4 C{cx-6} -3 {cx+6} -3 {cx+7.4} 3.4" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<ellipse cx="{cx-2.3}" cy="1.6" rx="2.3" ry="2.7" fill="#fff"/>'
            f'<circle cx="{cx+2.8}" cy="9.6" r="1.1" fill="#fff" opacity=".9"/>'
        )
    return "".join(out)


HAPPY_MOUTH = '<path d="M-5.4 17.4 q5.4 8 10.8 0z" fill="#8b2f4a"/><path d="M-2.6 20.8 q2.6 -2 5.2 0 q-2.6 1.8 -5.2 0z" fill="#ff8fa6"/>'
CALM_MOUTH = '<path d="M-3.4 18.6 q3.4 3.2 6.8 0" stroke="#8a3d55" stroke-width="1.8" fill="none" stroke-linecap="round"/>'


def body(u="m", live=True, mood="calm", blink=False):
    p = [defs(u)]
    p.append(f'<circle class="mao-glow" cx="0" cy="-2" r="58" fill="url(#{u}glow)"/>')
    p.append('<g class="mao-wobble">')
    # back hair, orange fading to blue like her real bob
    p.append(f'<path d="M-35 -12 C-41 10 -39 30 -31 39 C-20 45 20 45 31 39 C39 30 41 10 35 -12 C31 -36 -31 -36 -35 -12Z" fill="url(#{u}hair)"/>')
    # robe and hoodie
    p.append(f'<path d="M-36 52 C-36 36 -20 31 0 31 C20 31 36 36 36 52Z" fill="url(#{u}robe)"/>')
    p.append('<path d="M-9.5 31 L0 45 L9.5 31Z" fill="#fffaf2"/>')
    p.append(f'<path d="M-2 40 v8 M2 40 v8" stroke="{MAGENTA}" stroke-width="1.4" stroke-linecap="round"/>')
    p.append(f'<path d="M-25 35 C-22 41 -21 47 -22 52 M25 35 C22 41 21 47 22 52" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round"/>')
    p.append(f'<circle cx="-14" cy="44" r="2.6" fill="{MAGENTA}"/><circle cx="15" cy="47" r="2" fill="{MINT}"/><circle cx="-8" cy="49" r="1.5" fill="{SKY}"/><circle cx="27" cy="41" r="1.5" fill="{APRICOT}"/>')
    # neck and face
    p.append('<rect x="-6" y="22" width="12" height="12" rx="4" fill="#ffdcc6"/>')
    p.append(f'<ellipse cx="0" cy="3" rx="27.5" ry="25.5" fill="url(#{u}skin)"/>')
    # eyes
    p.append('<g class="eyes">')
    if live:
        p.append(f'<g class="eye-open">{eye_open(u)}</g>')
        p.append(f'<g class="eye-shut" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"><path d="M-18 8 q6.5 5.5 13 0"/><path d="M5 8 q6.5 5.5 13 0"/></g>')
        spiral = "m-5 0 a5 5 0 1 1 5 5 a3.2 3.2 0 1 1 -3 -3.2 a1.5 1.5 0 1 1 1.5 1.5"
        p.append(f'<g class="eye-dizzy" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"><path d="M-11.5 5 {spiral}"/><path d="M11.5 5 {spiral}"/></g>')
    elif mood == "happy":
        p.append(f'<g fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"><path d="M-18 9 q6.5 -6 13 0"/><path d="M5 9 q6.5 -6 13 0"/></g>')
    elif blink:
        # SMIL blink for static art: squash the eyes about their centre line (y = 6) now and then
        p.append(
            '<g transform="translate(0 6)"><g><animateTransform attributeName="transform" type="scale" '
            'values="1 1;1 1;1 .08;1 1;1 1" keyTimes="0;.9;.93;.96;1" dur="4.6s" repeatCount="indefinite"/>'
            f'<g transform="translate(0 -6)">{eye_open(u)}</g></g></g>'
        )
    else:
        p.append(eye_open(u))
    p.append('</g>')
    p.append('<ellipse class="cheek" cx="-19" cy="15.5" rx="5" ry="3" fill="#ff6fa8" opacity=".42"/><ellipse class="cheek" cx="19" cy="15.5" rx="5" ry="3" fill="#ff6fa8" opacity=".42"/>')
    if live:
        p.append(f'<g class="mouth">{CALM_MOUTH}</g><g class="mouth-happy">{HAPPY_MOUTH}</g>')
    elif mood == "happy":
        p.append(HAPPY_MOUTH)
    else:
        p.append(CALM_MOUTH)
    # fringe and side locks
    p.append(f'<path d="M-30 -6 C-31 -26 -17 -35 0 -35 C17 -35 31 -26 30 -6 C28 -13 25 -16 21 -17 L19 -2 L11 -16 L7 -1 L-1 -16 L-7 -2 L-13 -16 L-20 -2 L-22 -17 C-26 -15 -29 -11 -30 -6Z" fill="url(#{u}fringe)"/>')
    p.append(f'<path d="M-30 -8 C-37 8 -39 24 -35 42 C-29 38 -26 26 -26 12 C-25 3 -27 -4 -30 -8Z" fill="url(#{u}lock)"/>')
    p.append(f'<path d="M30 -8 C37 8 39 24 35 42 C29 38 26 26 26 12 C25 3 27 -4 30 -8Z" fill="url(#{u}lock)"/>')
    # hat
    p.append('<g class="mao-hat">')
    p.append(f'<ellipse cx="0" cy="-23" rx="47" ry="11.5" fill="url(#{u}hat)"/>')
    p.append(f'<path d="M-46 -23 C-30 -14 30 -14 46 -23" fill="none" stroke="{GOLD}" stroke-width="1.6" opacity=".9"/>')
    p.append(f'<path d="M-26 -25 C-24 -44 -12 -56 3 -64 C11 -68 24 -64 22 -57 C16 -58 11 -55 14 -50 C22 -42 26 -34 27 -25 C14 -19 -13 -19 -26 -25Z" fill="url(#{u}hat)"/>')
    p.append(f'<path d="M-26.4 -27 C-12 -21 12 -21 27 -27 L26.6 -32 C12 -26 -12 -26 -26 -32Z" fill="{GOLD}"/>')
    p.append(f'<path d="M-19 -26 q-11 -9 -10 2 q1 8 10 -2z M-19 -26 q9 -10 10 1 q-1 8 -10 -1z" fill="{NAVY_DK}" stroke="{GOLD}" stroke-width="1"/><circle cx="-19" cy="-26" r="2.3" fill="{MAGENTA}"/>')
    p.append(f'<circle cx="-6" cy="-45" r="1.9" fill="{MAGENTA}"/><circle cx="10" cy="-39" r="1.5" fill="{MINT}"/><circle cx="-13" cy="-36" r="1.3" fill="{SKY}"/><circle cx="5" cy="-54" r="1.1" fill="{APRICOT}"/>')
    p.append('<g transform="translate(33 -26)"><path d="M-3 -3 q-1 -7 1.4 -7 q1.6 2 .4 7z M1 -3 q1 -7 3.2 -6 q.6 3 -1.6 6z" fill="#fff"/><ellipse cx="0" cy="0" rx="4.4" ry="3.8" fill="#fff"/><circle cx="-1.4" cy="-.4" r=".6" fill="#241a52"/><circle cx="1.6" cy="-.4" r=".6" fill="#241a52"/></g>')
    p.append('</g>')
    if live:
        p.append(f'<g class="spark" fill="#fff4c4"><path d="M38 -44 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z"/><path d="M-40 -8 l1.4 3.4 3.4 1.4 -3.4 1.4 -1.4 3.4 -1.4 -3.4 -3.4 -1.4 3.4 -1.4z" fill="{SKY}"/></g>')
    p.append('</g>')
    return "".join(p)


def svg(view="-50 -70 100 122", size=None, u="m", live=False, mood="calm", extra=""):
    w, h = size or (100, 122)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" width="{w}" height="{h}"{extra}>{body(u, live, mood)}</svg>'


if __name__ == "__main__":
    import pathlib
    import sys

    out = pathlib.Path(sys.argv[1])
    out.write_text(svg(), encoding="utf-8")
    print("wrote", out)
