# company-website-official

Public website for Universal HR Management & Legal Services Private Limited.

## Run locally

From the repository root, use Python 3 to build the site and serve the output:

```sh
python3 build.py
python3 -m http.server 3000 --bind 0.0.0.0 --directory dist
```

Open `http://localhost:3000/` in a browser on the same machine. After a content or asset change, rerun `python3 build.py` and refresh. The build uses the Python standard library and bundles all site assets locally.

## Content and hosting

- Edit the homepage, contact details and page layout in `build.py`. Edit service copy in `content.py`.
- Publish the contents of `dist/` to a static HTTPS host that serves directory indexes, with the site at the domain root.
- Consultation enquiries go through the displayed department phone lines. Confirm the contact details and draft service copy with the company before publishing. The office images are illustrative.
