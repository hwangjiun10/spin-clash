# SPIN CLASH

A two-player spinning-top battle game.

## Deploy with GitHub Pages
1. Upload the contents of the provided `SPIN_CLASH_GITHUB_PACKAGE.zip` to the repository root. Extract the ZIP first; do not upload the ZIP as the only file.
2. Preserve the folders `.github/workflows`, `icons`, and `alternatives`.
3. In **Settings → Pages**, set **Build and deployment → Source** to **GitHub Actions**.
4. Open the **Actions** tab and confirm that **Deploy SPIN CLASH to GitHub Pages** completes successfully.
5. Open the Pages URL shown in the workflow deployment summary using Chrome over HTTPS.

## Online battles
Both players must open the same HTTPS Pages URL. One creates a room and shares its room code. Each player selects parts from their own locally owned collection in the shared preparation screen. Both players must mark ready, pull their launcher, and confirm launch before the match starts.

Online mode uses PeerJS from a CDN and therefore requires an internet connection. Local two-player and CPU modes remain available without it.

## App installation
After Pages deployment, open the HTTPS URL in Chrome. Use the browser menu's **Install app** option when it appears.

## Audio
The game stops audio when the page is hidden or closed. A BroadcastChannel coordinates audio between tabs in the same browser.
