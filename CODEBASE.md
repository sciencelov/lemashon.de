# Codebase Documentation — lemashon.de

Technical reference for the source code, structure, styling system,
runtime behavior, and deployment architecture of the personal website
and project portfolio at https://lemashon.de.

---

## 1. System Overview

`lemashon.de` is a static, single-page portfolio website.

The implementation consists of one HTML document, one CSS stylesheet,
and a domain configuration file used by GitHub Pages.

The architecture intentionally avoids application frameworks,
JavaScript execution, backend services, databases, and build tooling.

### 1.1 Architectural Characteristics

| Property | Implementation |
|---|---|
| Application type | Static website |
| Document model | Single HTML document |
| Markup | HTML5 |
| Presentation | CSS3 |
| Client-side logic | None |
| Routing | Native fragment navigation |
| Backend | None |
| Database | None |
| Build system | None |
| Package manager | None |
| Hosting | GitHub Pages |
| Custom domain | lemashon.de |

### 1.2 High-Level Architecture

```mermaid
flowchart TD
    U["Visitor / Browser"]
    DNS["DNS Resolution"]
    GH["GitHub Pages"]
    HTML["index.html"]
    CSS["style.css"]
    DOM["Rendered Document"]

    U --> DNS
    DNS --> GH
    GH --> HTML
    HTML --> CSS
    HTML --> DOM
    CSS --> DOM
```

The browser retrieves the HTML document and its stylesheet from the
static hosting platform. The browser then constructs and renders the
document using the HTML structure and CSS presentation rules.

There is no application server or client-side application layer.

---

## 2. Repository Structure

```text
lemashon.de/
├── CNAME
├── index.html
├── style.css
├── README.md
└── CODEBASE.md
```

| File | Responsibility |
|---|---|
| `CNAME` | Custom-domain configuration for GitHub Pages |
| `index.html` | Complete page structure and content |
| `style.css` | Visual system, layout, and responsive behavior |
| `README.md` | Project introduction and usage documentation |
| `CODEBASE.md` | Detailed technical and architectural reference |

The repository contains no application source directories,
dependency manifests, generated bundles, or build output.

---

## 3. Source Code Architecture

### 3.1 HTML Entry Point

**File:** `index.html`

The HTML document is the application's entry point and defines
the complete content structure.

Document metadata:

- Character encoding: UTF-8
- Viewport configuration: device-width and initial scale 1
- Language attribute: `en`
- Theme color: `#101114`
- External stylesheet: `style.css`

The document title is:

`Abraham Lemashon — Mathematics & Computational Science`

The description metadata identifies the website as a personal
portfolio covering mathematics, computational science, and physics.

### 3.2 Document Hierarchy

```mermaid
flowchart TD
    HTML["html lang=en"]
    HEAD["head"]
    BODY["body"]

    HEADER["header.topbar"]
    MAIN["main"]
    FOOTER["footer"]

    HERO["section.hero"]
    ABOUT["section#about"]
    PROJECTS["section#projects"]
    INTERESTS["section#interests"]
    CONTACT["section#contact"]

    HTML --> HEAD
    HTML --> BODY
    BODY --> HEADER
    BODY --> MAIN
    BODY --> FOOTER

    MAIN --> HERO
    MAIN --> ABOUT
    MAIN --> PROJECTS
    MAIN --> INTERESTS
    MAIN --> CONTACT
```

### 3.3 Header and Navigation

The header uses the `.topbar` class.

Its elements are:

- `.brand`: textual AL identity with an accent-colored punctuation mark.
- `nav`: primary navigation.
- Navigation anchors: `#about`, `#projects`, `#interests`, and `#contact`.

Navigation uses native HTML fragment links. It does not require
a JavaScript router or navigation library.

### 3.4 Hero Section

The `.hero` section provides the primary introduction.

Its content consists of:

- `.eyebrow`: portfolio classification.
- `h1`: personal name and visual emphasis.
- `.subtitle`: academic and technical fields.
- `.intro`: short descriptive paragraph.
- `.text-link`: internal link to the projects section.

The heading uses a nested span to apply the accent color to
the second part of the name.

### 3.5 Content Sections

The main document contains four numbered content sections.

| Section ID | Class | Responsibility |
|---|---|---|
| `about` | `.section` | Personal and academic introduction |
| `projects` | `.section` | Selected software projects |
| `interests` | `.section` | Scientific and technical interests |
| `contact` | `.section` | Contact-oriented information |

Each section uses `.section-label` and `.section-content`
to separate its label from its primary content.

### 3.6 Project Components

The projects section contains two `.project` articles:

1. Saeni
2. MorgenBriefing

Each article contains a project category, title, description,
and an external GitHub link.

External links that open a new browsing context use:

`target="_blank" rel="noopener noreferrer"`

This prevents the opened page from receiving access to the
originating browsing context through `window.opener`.

### 3.7 Interests Component

The `.interest-list` element contains six interest entries.

Its layout is implemented using CSS Grid. The desktop layout
uses two columns; the mobile layout switches to one column.

### 3.8 Footer

The footer contains:

- Copyright notice for 2026.
- The website domain.

It uses a horizontal Flexbox layout on wider screens.

---

## 4. CSS Architecture

**File:** `style.css`

The stylesheet is organized around global design tokens,
element-level rules, reusable component classes, and a
single responsive media query.

### 4.1 Design Tokens

The `:root` selector defines the global visual properties.

| Variable | Value | Purpose |
|---|---|---|
| `--bg` | `#101114` | Main background |
| `--surface` | `#17191e` | Surface color token |
| `--text` | `#e9e9e7` | Primary text |
| `--muted` | `#92949b` | Secondary text |
| `--accent` | `#c5a77b` | Accent color |
| `--line` | `#303239` | Borders and separators |

The document uses a dark color scheme.

The font stack prefers Inter, followed by system UI fonts
and operating-system-specific sans-serif fallbacks.

No external font file or font service is loaded by the current
HTML document.

### 4.2 Global Rules

The global CSS rules establish:

- `box-sizing: border-box` for all elements.
- Smooth scrolling for the HTML document.
- Zero body margin.
- Global background and foreground colors.
- A line height of 1.7.
- Inherited link colors and disabled text decoration.

### 4.3 Layout System

The site uses native CSS layout primitives.

| Component | Layout mechanism |
|---|---|
| `.topbar` | Flexbox |
| `nav` | Flexbox |
| `.hero` | Column-oriented Flexbox |
| `.section` | CSS Grid |
| `.project` | Flexbox |
| `.interest-list` | CSS Grid |
| `footer` | Flexbox |

The principal content width is limited to 1120px.

The main content and header use centered layouts with horizontal
padding to maintain readable spacing.

### 4.4 Typography and Responsive Sizing

The stylesheet uses `clamp()` for fluid typography.

Examples include:

- Hero heading: `clamp(4rem, 10vw, 8rem)`
- Subtitle: `clamp(1rem, 2vw, 1.25rem)`
- Section headings: `clamp(1.8rem, 4vw, 3rem)`

This allows font sizes to scale with the viewport while
respecting minimum and maximum values.

### 4.5 Component Selector Reference

| Selector | Responsibility |
|---|---|
| `:root` | Global design tokens and font stack |
| `*` | Global box-sizing |
| `html` | Smooth scrolling |
| `body` | Base page appearance |
| `a` | Global link behavior |
| `.topbar` | Header layout |
| `.brand` | Brand typography |
| `nav` | Navigation layout |
| `main` | Main content container |
| `.hero` | Introductory section |
| `.eyebrow` | Hero classification |
| `.subtitle` | Introductory subtitle |
| `.intro` | Hero description |
| `.text-link` | Prominent text links |
| `.section` | Main content section layout |
| `.section-label` | Numbered section labels |
| `.section-content` | Section content width |
| `.project` | Project article layout |
| `.project-type` | Project classification |
| `.interest-list` | Interest grid |
| `footer` | Footer layout |

Additional element and pseudo-class selectors provide heading,
paragraph, hover, and nested-span styling.

### 4.6 Responsive Behavior

The stylesheet defines one breakpoint:

`@media (max-width: 650px)`

At this breakpoint:

- Header padding is reduced.
- Navigation spacing is reduced and wrapping is enabled.
- Navigation font size is reduced.
- Main content padding is reduced.
- Hero minimum height changes from 650px to 570px.
- Content sections switch from two columns to one.
- Interest entries switch from two columns to one.
- Footer padding is reduced.

The responsive behavior is implemented entirely in CSS.
No JavaScript viewport detection is necessary.

---

## 5. Runtime and Rendering Model

The application has no JavaScript execution layer.

### 5.1 Rendering Sequence

```mermaid
sequenceDiagram
    participant Browser
    participant Hosting as GitHub Pages
    participant HTML as index.html
    participant CSS as style.css

    Browser->>Hosting: Request website
    Hosting-->>Browser: HTML document
    Browser->>HTML: Parse document
    HTML->>Browser: Discover stylesheet reference
    Browser->>Hosting: Request style.css
    Hosting-->>Browser: CSS stylesheet
    Browser->>Browser: Construct DOM and CSSOM
    Browser->>Browser: Calculate layout and paint
    Browser-->>Browser: Display rendered page
```

The browser performs document parsing, style calculation,
layout, painting, and native navigation.

### 5.2 Navigation Model

Navigation is based on HTML fragment identifiers.

The four primary destinations are:

- `#about`
- `#projects`
- `#interests`
- `#contact`

The stylesheet enables smooth scrolling.

There is no route state, client-side navigation framework,
or dynamically generated page content.

### 5.3 External Resources

The current HTML references one local stylesheet.

External destinations are limited to the GitHub project
and profile links.

No third-party JavaScript, analytics script, external API,
or remotely hosted font is referenced in the source document.

---

## 6. Dependency and Build Model

### 6.1 Runtime Dependencies

The website has no third-party runtime dependencies.

It relies on browser-native HTML and CSS support.

### 6.2 Build Dependencies

There is no compilation or bundling process.

No package manager, dependency installation, transpilation,
or asset generation is required.

### 6.3 Local Development

Python 3 can provide a local HTTP server:

```bash
python3 -m http.server 8000
```

The website can then be accessed at:

`http://localhost:8000`

An alternative port can be used if port 8000 is occupied.

The local server serves files; it does not compile or transform
the application.

---

## 7. Hosting and Deployment Architecture

### 7.1 Hosting Platform

The repository is published through GitHub Pages.

The `CNAME` file contains:

`lemashon.de`

The custom domain must also be configured in the GitHub Pages
repository settings, with the corresponding DNS configuration
at the domain provider.

### 7.2 Deployment Flow

```mermaid
flowchart TD
    DEV["Developer"]
    GIT["Local Git Repository"]
    PUSH["Push to origin/main"]
    REPO["GitHub Repository"]
    PAGES["GitHub Pages"]
    DOMAIN["lemashon.de"]
    VISITOR["Visitor Browser"]

    DEV --> GIT
    GIT --> PUSH
    PUSH --> REPO
    REPO --> PAGES
    DOMAIN --> PAGES
    VISITOR --> DOMAIN
```

A change becomes available through the published website
after it has been pushed and the hosting platform has
completed deployment.

### 7.3 Domain Configuration

`CNAME` contains the custom domain used by GitHub Pages.

DNS records and the repository's Pages configuration are
external hosting settings. They are not implemented in
the HTML or CSS source code.

---

## 8. Security and Operational Boundaries

The current implementation has a deliberately small runtime
surface.

It contains no:

- Authentication mechanism
- User account system
- Database
- Backend API
- Server-side application logic
- Third-party JavaScript runtime
- Package installation process

External links opened in a new tab use
`rel="noopener noreferrer"`.

The absence of backend functionality reduces the number
of application components that require operational
maintenance. It does not constitute a formal security audit.

---

## 9. Current Limitations and Technical Debt

The following points are observations about the current
implementation, not claims that the website is malfunctioning.

1. There is no automated HTML validation.
2. There is no automated accessibility test.
3. There is no automated browser test suite.
4. There is no configured CI pipeline documented in the
   current repository.
5. The stylesheet defines a `--surface` token that is not
   currently used by the documented page components.
6. The brand link points to `#` rather than an explicit
   page-top identifier.
7. The contact section currently provides a GitHub profile
   link rather than a dedicated email contact.
8. The responsive stylesheet defines one explicit breakpoint;
   intermediate viewport behavior should also be tested.
9. The preferred Inter font is not bundled or externally loaded.

These observations can guide future maintenance without
requiring unnecessary architectural complexity.

---

## 10. Recommended Maintenance Workflow

For a source change:

1. Inspect the affected HTML or CSS component.
2. Make the smallest necessary modification.
3. Review the resulting source diff.
4. Validate HTML and CSS syntax.
5. Test the page at desktop and mobile viewport widths.
6. Check internal navigation and external links.
7. Update this document if the architecture or source
   responsibilities have changed.
8. Commit and push the verified changes.

Useful future quality checks include HTML validation,
accessibility review, responsive testing, link verification,
and Lighthouse audits.

---

## 11. Architectural Summary

The website follows a minimal static architecture:

- HTML defines the document and content hierarchy.
- CSS defines presentation, layout, and responsive behavior.
- Git provides version control.
- GitHub hosts the source repository.
- GitHub Pages serves the static website.
- DNS and `CNAME` connect the custom domain.

The separation between content, presentation, and hosting
configuration keeps the codebase understandable and easy
to maintain.

The architecture is intentionally simple. Additional
frameworks, build systems, or backend services should only
be introduced when a concrete functional requirement
justifies their complexity.
