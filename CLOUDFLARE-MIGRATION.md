# Version 1.3.19: Cloudflare-driven content

Keep native navigation, app identity, interactive trainer and platform integrations. Move Home, Schedule, Explore and Contact content to stable HTTPS Cloudflare routes. Use a shared remote configuration for dynamic labels, links and descriptions, including Aiki Learning Lab. Preserve existing authentication and calendar behavior. Restrict WebView navigation to trusted origins; open external links safely. Provide loading, retry and offline fallback; refresh on foreground. Do not cache stale links indefinitely. Preserve accessibility and native trainer functionality.

## Implementation sequence
1. Inventory existing native pages and Cloudflare routes; define shared route contract.
2. Implement and test Cloudflare pages in staging before switching clients.
3. Replace duplicated native content with remote pages, retaining native trainer and navigation.
4. Test Android and iOS, including external links, back navigation, offline, calendar and trainer.
5. Increment release version/build numbers and run existing APK and TestFlight workflows after review.

Do not merge or deploy production changes until validated. Current release remains unchanged.
