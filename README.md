# SPIN CLASH

A two-player spinning-top battle game.

## One-file upload and automatic deployment
1. Download the provided `SPIN_CLASH_GITHUB_PACKAGE.zip` from the ChatGPT conversation.
2. Open this repository and choose **Add file → Upload files**.
3. Upload the ZIP file itself to the repository root (do not extract it).
4. Commit the upload to the `main` branch.
5. Open the **Actions** tab and watch **Deploy SPIN CLASH to GitHub Pages**. The workflow automatically extracts the ZIP, checks the game files, enables Pages, and deploys the site.
6. When the workflow completes successfully, open the Pages URL shown in the deployment summary.

## Online battles
Both players must open the same HTTPS Pages URL. One creates a room and shares its six-character code. Each player selects from their own locally owned parts in the shared preparation screen. Both must mark ready, pull their launcher, and confirm launch before the match begins.

Online mode loads PeerJS from a CDN, so matchmaking requires an internet connection. Local two-player and CPU modes remain available without this online library.

## App installation
After Pages deployment, open the HTTPS URL in Chrome. Choose **Install app** from the browser menu when it appears.

## Audio
The game stops audio when the page is hidden or closed. A BroadcastChannel coordinates audio between tabs in the same browser.
