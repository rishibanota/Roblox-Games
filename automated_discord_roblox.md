# Discord + Roblox automation

This guide records the current Rishi Games Discord and the repeatable steps for keeping its Roblox links current.

## Current setup

- Discord server: **Rishi Games**
- Invite: https://discord.gg/hSuH2Agbsn
- Link directory channel: `#roblox-links`
- Update channel: `#game-updates`
- Community channels: `#general`, `#announcements`, `#support`, `#bug-reports`, `#suggestions`, `#off-topic`, `#clips-and-highlights`
- Voice: `Lobby`, `Gaming`, `playtest-lobby`
- Bots: Carl-bot (moderation/role automation) and Bloxlink (Roblox account linking/verification). Review their role permissions in Discord periodically; Bloxlink was not granted broad server administration permissions.
- A Discord invite social link was added to the Roblox Creator Dashboard experiences that were visible during setup. When publishing a new experience, add the same Discord social link there too.

## Public games currently listed

These links came from the `rishibanota/Roblox-Games` README on 2026-12-25. Refresh them from that repository when titles or links change.

| Game | Roblox link |
| --- | --- |
| 😱 IMPOSSIBLE TOUGH OBBY! [100 LEVELS] 🧗 | https://www.roblox.com/join/bpx1o |
| 😱 SURVIVE THE LAVA TOWER! [99% FAIL] 🌋 | https://www.roblox.com/join/8vzji |
| 🚜 FRUIT HARVEST FARM SIMULATOR! [TYCOON] 🌱 | https://www.roblox.com/join/d79ia |
| 🚨 ESCAPE THE MONSTER MAZE! [HORROR] 👹 | https://www.roblox.com/join/s3x0b |
| ✨ FLOATING CARPET OBBY! [130 STAGES] 🧞‍♂️ | https://www.roblox.com/join/vjyn4 |
| ⚡ 7X SPEED RACE! [INFINITY ROAD] 🏃💨 | https://www.roblox.com/join/ufqzj |
| 🎁 FREE UGC! [SLAP & BATTLE SIMULATOR] 💪 | https://www.roblox.com/join/wzu9a |
| 🏝️ SURVIVE SCARY MONSTER ISLAND! [HORROR] | https://www.roblox.com/join/wsbeo |
| 🏆 SURVIVE OR GET ELIMINATED! [KNOCKOUT] | https://www.roblox.com/join/0pxm3 |
| ⚡ CART RUSH 3X! [SPEED ESCAPE] | https://www.roblox.com/join/73jux |
| 🏆 Ganpati Seva 🐘🪔 | https://www.roblox.com/join/n4hig |

## What is automated

The GitHub Actions workflow and publisher script are now committed to `main` in `rishibanota/Roblox-Games`. When the public game table changes on `main`, the workflow runs `scripts/update_discord_game_directory.py` and posts the latest table to the Discord webhook for `#roblox-links`. It also supports a manual run from the GitHub Actions page. GitHub hosts the workflow, so it can run while you are offline. The publisher cannot post until the one-time `DISCORD_ROBLOX_WEBHOOK` secret is set.

### One-time setup required

1. Copy `.github/workflows/discord-game-directory.yml` and `scripts/update_discord_game_directory.py` into the `rishibanota/Roblox-Games` repository, preserving these paths, then commit them to `main`.
2. In Discord, open **Server Settings → Integrations → Webhooks → New Webhook**, choose `#roblox-links`, and copy its URL. Treat the URL as a password; do not put it in a file or message.
3. In GitHub, open the repository **Settings → Secrets and variables → Actions → New repository secret**. Name it `DISCORD_ROBLOX_WEBHOOK` and paste the webhook URL as its value.
4. In GitHub **Settings → Actions → General**, allow repository workflows to run. The workflow only needs read access to repository contents.
5. Run the workflow once manually from **Actions → Update Discord Roblox game directory → Run workflow**. Confirm the latest list appears in `#roblox-links`.

The secret cannot be safely supplied by this guide or committed into the public repository. Until the secret is added, the current Discord directory remains a manually posted snapshot; after setup, edits to the README game table trigger the update automatically.

## Adding or changing a game later

1. Publish the Roblox experience and copy its current share link.
2. Add or edit one row in the `🎮 Play the games` table in the repository `README.md`. Keep the title in column one and make the final column a link, for example:

   `| 🆕 MY NEW GAME | Genre · Tags | Short description | [Play on Roblox →](https://www.roblox.com/join/yourcode) |`

3. Commit the README change to `main`. GitHub Actions posts the refreshed full list to `#roblox-links` automatically.
4. In Creator Dashboard for that experience, add the Discord social link `https://discord.gg/hSuH2Agbsn` with title `Rishi Games Discord`.
5. For a real game release/update announcement, post truthful release details in `#game-updates`; the directory workflow does not invent update notes.

## Practical boundaries

- GitHub Actions can update the Discord link directory when the README changes; it does not publish Roblox builds or change Creator Dashboard settings.
- The GitHub webhook must be created once and stored as the repository secret. If it is rotated or deleted, update the secret.
- Discord webhooks post as a bot-style webhook and cannot answer questions, moderate users, or verify Roblox accounts. Keep Carl-bot and Bloxlink configured for those jobs.
- Do not put bot tokens or webhook URLs in the public repository, README, or this guide.


