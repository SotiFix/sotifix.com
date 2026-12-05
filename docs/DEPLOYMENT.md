# Deployment and acceptance

- Use Docker Compose with a persistent SQLite volume, one Gunicorn worker, a dedicated non-root container user, and a TLS reverse proxy. The default port binds only to host loopback. Set DEBUG=0, random secret, allowed hosts, and TRUST_PROXY=1 only if your trusted reverse proxy strips untrusted forwarded headers and sets X-Forwarded-Proto itself. Never expose the upstream directly.
- Keep registration closed until email verification, password recovery, anti-abuse policy and shared rate limiting are configured. Accounts currently use username and password; no email service is configured. Create users through Django admin for controlled testing.
- Use staff permissions narrowly, back up SQLite consistently (SQLite backup API or stop the service before copying), and test restoration. Never commit .env or database files.
- Community MVP: moderated flat posts, not threaded discussions. Support MVP: private tickets and one staff reply field, not a full correspondence system. Admin manages users, posts, tickets and database news; static project/FAQ/download catalogs are edited in Git.
- Downloads link to real release listings; automatic asset sync, platform filtering and checksums are deferred until releases exist. Do not invent binaries.
- Existing static pages retain previous analytics; authenticated portal templates omit analytics. Before launch, review consent, privacy policy, retention, accessibility and SEO. Sitemap covers static public pages only.
- Rate limit login and submissions in the proxy as well as the local cache. The SQLite/single-worker MVP is not designed for heavy traffic.
- Run the tests, check deployment settings, exercise registration, moderation, tickets, and news on a real browser (desktop/mobile), confirm TLS and backup/restore, then obtain owner approval before merging to main.
