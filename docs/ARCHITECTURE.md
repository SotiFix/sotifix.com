# Architecture

Static pages and shared design tokens remain the frontend; dynamic account, community, support and managed news use Django templates and server-side forms. SQLite stores Django users/sessions, posts, tickets and news. WhiteNoise serves only collected assets; URL configuration allowlists static pages rather than serving the repository directory. Django admin handles authentication, permissions and moderation. See [deployment](DEPLOYMENT.md) for constraints and acceptance checks. Relative URLs remain supported in offline static pages. No production merge without owner approval.
