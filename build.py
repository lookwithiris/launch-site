"""Builds the US page (public/index.html) and the Canada page (public/ca/index.html) from template.html."""
import os
T = open('template.html').read()
LOGO = open('logo.svg').read().replace('<svg ', '<svg class="logo" ', 1)
# The iris mark in the header gets its own wrapper so it can open on load.
i = LOGO.index('<g '); j = LOGO.rindex('</g>') + 4
LOGO = LOGO[:i] + '<g class="iris">' + LOGO[i:j] + '</g>' + LOGO[j:]
PRODUCTS = open('products.html').read()
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeACgSATHsnA8ZoNEELl4CePs1iUnZ9veS9UyoRTp67whT6MA"
DESC = "WithIris reads what your clinic already produces and tells you what needs attention and what to do about it. For med spa and aesthetic clinics. Opening early 2027."
# Ontario's health privacy law: Canada page only.
PHIPA = '''<li><svg viewBox="0 0 80 80" role="img" aria-label="PHIPA compliant"><circle cx="40" cy="40" r="38.5"/><circle cx="40" cy="40" r="33.5" class="in"/><text x="40" y="40" font-size="15" font-weight="600">PHIPA</text><text x="40" y="53" font-size="9.5">compliant</text></svg></li>'''
PAGES = {
    'public/index.html': dict(URL="https://lookwithiris.com/", FOOT="&copy; 2027 WithIris", HELP="Help center", PHIPA="", COUNTRY="United States"),
    'public/ca/index.html': dict(URL="https://lookwithiris.com/ca/", FOOT="A Canadian company. Your clinic's original files are stored in Canada.", HELP="Help centre", PHIPA=PHIPA, COUNTRY="Canada"),
}
for path, v in PAGES.items():
    s = T
    for k, x in dict(v, LOGO=LOGO, PRODUCTS=PRODUCTS, FORM=FORM, DESC=DESC).items():
        s = s.replace('@@' + k + '@@', x)
    assert '@@' not in s
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(s)
os.makedirs('public/privacy', exist_ok=True)
open('public/privacy/index.html', 'w').write(open('privacy.html').read().replace('@@LOGO@@', LOGO))   # one notice for both countries
us = open('public/index.html').read()
assert 'Canad' not in us and 'Toronto' not in us and 'centre' not in us and 'PHIPA' not in us
print('built', len(us))
