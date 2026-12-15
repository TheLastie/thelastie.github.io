"""Vector components for the photography section. The seven apertures and
the ornament above the lettering share the same geometry throughout."""
from math import sin, cos, radians

def xy(r,angle):
    a=radians(angle)
    return f'{r*sin(a):.2f} {-r*cos(a):.2f}'

def rim(teeth=24):
    return 'M'+' '.join(xy(r,360*(tooth+offset)/teeth)
        for tooth in range(teeth)
        for r,offset in ((106,-.47),(106,-.22),(121,-.146),(121,.146),(106,.22),(106,.47)))+'Z'

def gear():
    windows=[]
    for i in range(7):
        a=(i+.5)*360/7
        def p(r,d):return xy(r,a+d)
        windows.append(f'M{p(44,-13)} Q{p(32,0)} {p(44,13)} Q{p(83,30)} {p(86,12)} A86 86 0 0 0 {p(86,-12)} Q{p(83,-30)} {p(44,-13)}Z')
    return '<path fill="currentColor" fill-rule="evenodd" d="'+rim()+''.join(windows)+'M-23 0a23 23 0 1 1 46 0a23 23 0 1 1 -46 0Z"/>'

WHEEL=gear()

def dial():
    # Keep the outer teeth and clock hands legible in a compact navigation bar.
    indices=''.join(f'<path d="M{xy(82,30*i)}L{xy(66 if i%3==0 else 75,30*i)}" stroke-width="{8 if i%3==0 else 5}"/>' for i in range(12))
    return f'''<g class="dial">
    <path d="{rim()}" fill="currentColor"/>
    <circle r="94" fill="var(--dial-face,#231b16)" />
    <circle r="89" stroke="currentColor" fill="none" stroke-width="2.5"/>
    <g opacity=".18" transform="scale(.56)">{WHEEL}</g>
    <g stroke="currentColor" stroke-linecap="round" fill="none">{indices}
    <path d="M-39 -25 0 0 53 -35" stroke-width="12" stroke-linejoin="round"/></g>
    <circle r="13" fill="currentColor"/><circle r="5.6" fill="var(--dial-face,#231b16)"/>
    </g>'''

def emblem():
    return f'<svg class="gear-clock" aria-hidden="true" focusable="false" viewBox="-124 -124 248 248">{dial()}</svg>'

NEEDLE="""<path fill="currentColor" fill-rule="evenodd" d="M0 0 89 -4C136 -5 151 -28 199 -11L221 -7C266 -5 302 -42 356 -14C376 -4 396 -6 410 -18A28 28 0 1 1 410 18C396 6 376 4 356 14C302 42 266 5 221 7L199 11C151 28 136 5 89 4Z M116 0Q154 -11 181 -7L182 7Q154 11 116 0Z M226 0Q266 -6 294 -12L294 12Q266 6 226 0Z M321 -14Q344 -12 361 0Q344 12 321 14Z M416 0a13 13 0 1 1 26 0a13 13 0 1 1 -26 0Z"/>
<circle cx="191" cy="0" r="15" fill="currentColor"/><circle cx="308" cy="0" r="20" fill="currentColor"/>"""
LETTERING="""<g class="lettering" fill="currentColor">
<path d="M417 52C397 -1 307 1 304 63C301 111 363 128 392 160C421 192 402 226 376 228C400 212 402 187 381 166C348 133 291 114 291 64C291 -13 400 -14 430 44L422 55Z"/>
<path d="M357 107C382 125 409 143 415 172C428 251 333 271 296 205L282 215C322 297 456 258 429 170C419 134 385 111 362 94Z"/>
<path d="M282 215l14 -24 9 10-9 13ZM416 39l14 5-15 17-8-7Z"/>
<circle cx="352" cy="57" r="15"/><path d="M344 202h5v40h-5z"/><path d="M336 188l10-10 10 10M336 203l10-10 10 10" fill="none" stroke="currentColor" stroke-width="5"/>
<g fill="none" stroke="currentColor" stroke-width="12.6" stroke-linecap="square" stroke-linejoin="round">
 <path d="M464 167Q491 159 491 185V239H466C444 239 446 189 476 187H490"/>
 <path d="M555 147V240H563M538 166H573M828 147V240H836M811 166H846"/>
 <path d="M655 239H635Q620 239 620 222V201Q620 181 638 164Q655 178 655 199V219H621"/>
 <path d="M931 239H911Q896 239 896 222V201Q896 181 914 164Q931 178 931 199V219H897"/>
 <path d="M708 145V239M761 183V239"/>
</g>
<circle cx="761" cy="149" r="8.5"/><path d="M697 246V240L708 232L719 240V246ZM750 246V240L761 232L772 240V246Z"/>
</g>"""

def signature():
    return f'''<svg class="signature" viewBox="0 0 954 265" aria-hidden="true" focusable="false">
<g class="alloy" transform="translate(126 140)">{dial()}</g>
{LETTERING}<g class="alloy" transform="translate(475 107)">{NEEDLE}</g></svg>'''

def hand():
    return f'<svg class="spindle" viewBox="-4 -34 467 68" aria-hidden="true">{NEEDLE}</svg>'

def clock():
    marks=[]
    for i in range(60):
        start=80 if i%5==0 else 86
        marks.append(f'<path d="M{xy(start,6*i)}L{xy(90,6*i)}" stroke-width="{2.2 if i%5==0 else 1}" />')
    numerals=''.join(f'<text x="{xy(65,i*90).split()[0]}" y="{xy(65,i*90).split()[1]}" dy="4.3">{s}</text>' for i,s in enumerate(('XII','III','VI','IX')))
    return f'''<svg aria-hidden="true" viewBox="-124 -124 248 248" class="timepiece">
<path fill="currentColor" fill-rule="evenodd" d="{rim()}M-99 0a99 99 0 1 1 198 0a99 99 0 1 1 -198 0Z"/>
<g fill="none" stroke="currentColor"><circle r="100" opacity=".34"/><circle r="94" stroke-width="1.5"/>
{''.join(marks)}<circle r="76" opacity=".35"/><circle r="42" stroke-dasharray="1 3" opacity=".45"/></g>
<g text-anchor="middle" fill="currentColor" font-family="Georgia,serif" font-size="14">{numerals}</g>
<g opacity=".19" class="mechanism" transform="scale(.285)">{WHEEL}</g>
<g id="clock-hour"><g transform="rotate(90) translate(-54 0) scale(.127)">{NEEDLE}</g></g>
<g id="clock-minute"><g transform="rotate(90) translate(-84 0) scale(.197 .119)">{NEEDLE}</g></g>
<g id="clock-second"><path d="M0 22V-83" stroke="currentColor" stroke-width="1"/><circle cy="20" r="3" fill="currentColor"/></g>
<circle r="5" fill="currentColor"/><circle r="2" fill="var(--bar-bg)"/></svg>'''

def arc():
    ticks=''.join(f'<path d="M{xy(312 if n%5==0 else 321,n*2)}L{xy(333,n*2)}" stroke-width="{1.5 if n%5==0 else .7}"/>' for n in range(-48,49))
    return f'''<svg class="horology" viewBox="-400 -348 800 231" fill="none" stroke="currentColor" aria-hidden="true">
<circle r="344" opacity=".44"/><circle r="338" opacity=".75"/>{ticks}
<circle r="308" opacity=".65"/><circle r="303" stroke-dasharray="2 5"/>
<circle r="285" opacity=".35"/></svg>'''

def icon_file():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-124 -124 248 248" color="#eabe8f">{dial()}</svg>'
