# Website foundation

Phase 1 uses static HTML, shared CSS and progressive enhancement with vanilla JavaScript. No framework or backend has been selected. Document-relative URLs with explicit index.html navigation support local file previews, subdirectory hosting and root hosting. Production should serve the repository root or its chosen deployment prefix.

- `assets/css/reset.css`: existing reset.
- `assets/css/base.css`: design tokens, layout, typography and footer.
- `assets/css/header.css`: responsive navigation.
- `assets/js/navigation.js`: mobile disclosure; without JS navigation stays visible.
- Section directories contain explicit under-development pages with noindex until real content is available.

Brand colors: #202020, #00BFF5, #FF81B2, #FFFFFF. Preserve original logo, favicon, Google verification and existing analytics identifiers. Existing error pages remain untouched. HTML navigation and footer are repeated for now; choose a shared template/build mechanism before the site grows substantially.

## Acceptance checklist
- Verify all local navigation and assets resolve.
- Check 320px, 768px, 1024px and desktop widths.
- Check keyboard navigation, Escape, focus visibility and JS-disabled menu.
- Verify existing analytics configuration and production hosting before release.
- Do not merge into main without owner approval.
