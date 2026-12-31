# WithIris launch page

The public launch page for lookwithiris.com.

- `public/index.html`: United States, the default.
- `public/ca/index.html`: Canada.
- `public/_redirects`: sends visitors in Canada from `/` to `/ca/`.

Both pages are generated from one template: edit `build.py`, run `python3 build.py`, commit.
Hosted on Netlify from the `main` branch; only `public/` is served.
