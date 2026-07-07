# mattmireles.com — static mirror on Cloudflare Pages

Static snapshot of the WordPress site (WP Engine), mirrored 2026-07-07 and deployed to Cloudflare Pages.

- **Pages project**: `mattmireles-com` (account: Matt@guerrillacap.com, `dc678e9a2bc3233faab6a99bbb4c4292`)
- **Preview**: https://mattmireles-com.pages.dev
- **Site content**: `public/` (2,100 files, ~84MB — 544 pages, all sitemap URLs + assets verified)
- `public/_redirects` — /sitemap.xml → /sitemap_index.xml
- `public/_headers` — RSS content-type for /feed/ paths
- `public/404.html` — the WordPress 404 page
- `site-archive-*/` — original WP Engine full backup (PHP + mysql.sql), not deployed

## Redeploy

```sh
set -a; source ../gist/.env; set +a
export CLOUDFLARE_ACCOUNT_ID=dc678e9a2bc3233faab6a99bbb4c4292
npx wrangler pages deploy public --project-name mattmireles-com --branch main --commit-dirty=true
```

## DNS cutover (manual, one-time)

The `mattmireles.com` DNS zone lives in a **different** Cloudflare account
(nameservers nina/paul.ns.cloudflare.com) than the API token in gist/.env can access.
In that account's DNS panel, replace the WP Engine records:

- `mattmireles.com`  CNAME → `mattmireles-com.pages.dev` (proxied)
- `www.mattmireles.com` CNAME → `mattmireles-com.pages.dev` (proxied)

Custom domains are already attached to the Pages project and will validate
automatically once DNS points at it.
