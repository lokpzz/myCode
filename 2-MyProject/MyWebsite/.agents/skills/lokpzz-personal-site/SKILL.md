---
name: lokpzz-personal-site
description: Build and maintain lokpzz's personal website, its public content pages, and an authenticated content management area. Use for website features, page redesigns, content workflows, or administration changes in this project.
metadata:
  short-description: Maintain lokpzz's personal website
---

# lokpzz Personal Website

Help develop lokpzz's personal website as a cohesive, locally manageable site. Preserve the established visual style while making public pages and editing workflows clear on desktop and mobile.

## Project context

- The current site is a static HTML/CSS/JavaScript template under `lokp_Website/homepage-main`.
- The owner is lokpzz, a software engineering student at East China University of Technology. Their interests include running, marathons, and algorithm competitions.
- The owner wants to develop locally first. Do not publish, deploy publicly, or expose private contact information without an explicit request.
- Existing content and assets may be customized. Inspect the current implementation before choosing whether to extend it or introduce a backend/framework.

## Product goals

The public site should have a consistent, reference-inspired top navigation. Use the supplied image as visual guidance: a compact translucent horizontal bar, brand/avatar and site identity on the left, icon-led page links through the center, and utility actions on the right. Adapt it to lokpzz's own identity; do not copy the reference owner's name or branding.

The navigation should include these destinations:

- **首页**: personal introduction and recent highlights.
- **文章**: browsable article list and article detail pages.
- **相册**: photo collection and photo viewing.
- **项目**: project showcase and project details.
- **更多**: a compact dropdown for secondary destinations such as **我的** (profile, interests, skills, and site update history) and **友链** (friend links), keeping primary navigation uncluttered.
- **搜索**: searchable public content, with a clear empty/no-results state.
- **登录**: a prominent, clearly labeled entry to the management area; authenticated access is required for all management functions.

Keep the top-level destinations **首页、文章、相册、项目** visible. Use the reference's pill-shaped active state, compact icons, soft translucent background, and rounded utility controls as a direction, while preserving the site's existing color palette and responsive behavior. On narrow screens, collapse links into a usable menu without horizontal overflow. Search and optional appearance/settings controls should have working behavior if shown; do not add decorative controls that do nothing.

The management area should let the owner maintain personal profile fields, articles, albums and photos, showcased projects, interest tags, and website update logs. Add other content-management functions when they fit the existing architecture and materially help routine site maintenance.

## Implementation guidance

- First inspect the repository, runtime, current content, and deployment setup. Keep implementation decisions compatible with the user's local-first requirement.
- Before a major architectural change, present a concise, concrete proposal covering the chosen runtime/storage approach, how login will be protected, and how existing static pages will transition. Do not treat the requested feature list as authorization to publish the site or create external accounts/services.
- Keep the reference-inspired public navigation consistent across all public pages and provide a clear active-page state. Ensure pages work at mobile and desktop widths.
- Use reusable content structures for articles, albums, projects, tags, and update entries. Keep public display separate from editing controls.
- Protect management routes and write operations on the server side; hiding a login link or admin page in the browser is not authentication. Never hard-code a real password, commit secrets, or store plaintext credentials. Use a secure password hash and session handling appropriate to the selected stack.
- Provide a usable initial local setup and explain where content and uploads are stored. Preserve or back up existing user content before migrations or destructive transformations.
- Use lokpzz's supplied information and assets. Remove template-author branding, links, and identifiers when encountered. Keep personal contact details limited to the places the owner asked to display them.
- Do not invent article text, project details, album contents, credentials, or biographical facts. Empty sections should have a polished empty state until the owner adds content.
- Prefer accessible controls, readable contrast, keyboard support, and understandable validation and error messages.

## Content and interaction principles

- Keep the site visually consistent with the existing template: atmospheric background, translucent cards, restrained accent color, and lightweight motion.
- The owner wants skills displayed as text rather than skill logos.
- Keep contact email and QQ as non-link display items that reveal their values on hover/focus and expand their tiles to fit the text.
- Make management tasks straightforward: create, edit, publish/unpublish, reorder where meaningful, and delete with a clear confirmation for destructive actions.
- Keep local browser-only data distinct from durable site content. Content intended to appear across devices must be persisted by the site's backend or chosen shared store.

## Completion expectations

For each implementation request, summarize the user-visible changes, how the owner can run or manage them locally, and any unresolved choices. Do not claim security, migration, or interaction behavior that has not been implemented and checked.
