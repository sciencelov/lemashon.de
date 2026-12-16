# lemashon.de

Personal website and project portfolio of Abraham Lemashon.

- Website: https://lemashon.de
- Repository: https://github.com/sciencelov/lemashon.de

## Overview

`lemashon.de` is a lightweight static portfolio website built with semantic HTML5 and CSS3. It presents personal information, selected software projects, scientific interests, and contact information.

The implementation deliberately avoids unnecessary infrastructure:

- No JavaScript runtime
- No frontend framework
- No package manager or build pipeline
- No backend or database
- No third-party runtime dependencies

The website is published through GitHub Pages and uses a custom domain.

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Semantic document structure and content |
| CSS3 | Layout, responsive design, and visual presentation |
| Git | Version control |
| GitHub | Source hosting |
| GitHub Pages | Static website hosting |
| DNS / CNAME | Custom-domain configuration |

## Repository Structure

```text
lemashon.de/
├── CNAME
├── index.html
├── style.css
└── README.md
```

| File | Responsibility |
|---|---|
| `index.html` | Main page content and semantic structure |
| `style.css` | Visual design, layout, and responsive behavior |
| `CNAME` | Custom domain configuration for GitHub Pages |
| `README.md` | Project documentation |

## Architecture

The site is delivered as static files. The browser requests the HTML document and its stylesheet from GitHub Pages.

```mermaid
flowchart TD
    A["Visitor"] --> B["Custom domain: lemashon.de"]
    B --> C["GitHub Pages"]
    C --> D["index.html"]
    D --> E["style.css"]
    D --> F["Page content"]
```

There is no application server or client-side application layer.

## Design and Implementation

### HTML

The page uses a semantic HTML structure and contains sections for:

- About
- Projects
- Interests
- Contact

The document includes metadata such as its title and description. External links are configured with appropriate `rel` attributes when opened in a new tab.

### CSS

The stylesheet uses CSS custom properties for recurring design values, together with modern layout primitives.

The implementation includes:

- Flexbox and CSS Grid
- Responsive sizing with `clamp()`
- A centered content layout
- A mobile breakpoint at `650px`
- A dark visual theme
- A system-font stack with Inter as the preferred font

No external font service is required.

## Local Development

No installation or build step is necessary. Python 3 can serve the static files locally:

```bash
python3 -m http.server 8000
```

Open:

```text
http://localhost:8000
```

If port `8000` is already occupied, use another port:

```bash
python3 -m http.server 8001
```

Stop the server with `Ctrl+C`.

## Deployment

The website is hosted using GitHub Pages.

The `CNAME` file contains:

```text
lemashon.de
```

The custom domain must also be configured in the repository's GitHub Pages settings, with DNS records configured at the domain provider.

Changes pushed to the publishing branch are deployed by GitHub Pages.

## Security and Dependencies

The current website is static and has no backend, authentication system, database, or API integration.

It does not load third-party JavaScript libraries or require runtime package installation.

This reduces the application's runtime complexity and external dependency surface. It does not, by itself, constitute a formal security audit.

## Quality Assurance

There is currently no automated test suite or CI pipeline.

Useful future checks include:

- HTML validation
- Accessibility review
- Responsive layout testing
- Link verification
- Lighthouse performance and quality audits

## Related Projects

- [SAENI](https://github.com/sciencelov/SAENI) — A local-first AI assistant project.
- [MorgenBriefing](https://github.com/sciencelov/MorgenBriefing) — An Android application project.

## License

No explicit open-source license is currently specified. Unless a license is added, the source code remains subject to the applicable default copyright rules.
