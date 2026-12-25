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
- GitHub Issues has structured bug-report and game-suggestion forms, so players can leave useful reports even while you are offline: https://github.com/rishibanota/Roblox-Games/issues/new/choose
- New issues from those forms are routed by GitHub Actions to `#bug-reports` or `#suggestions` based on their labels.
- A Discord invite social link was added to the Roblox Creator Dashboard experiences that were visible during setup. When publishing a new experience, add the same Discord social link there too.

## Public games currently listed

These links came from the `rishibanota/Roblox-Games` README on 2026-12-25. Refresh them from that repository when titles or links change.

| Game | Roblox link |
| --- | --- |
| 🌊 BEFORE THE TIDE | https://www.roblox.com/games/96485771466078 |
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

The GitHub Actions workflow and publisher script are committed to `main` in `rishibanota/Roblox-Games`. When the README game table changes on `main`, the workflow updates the saved directory message in `#roblox-links`; it does not create a new message each time. GitHub hosts the workflow, so it runs while you are offline. The publisher checks that titles and Roblox game or join URLs are present and unique before sending. The webhook URL is stored in the `DISCORD_ROBLOX_WEBHOOK` secret, and the message ID is stored in the `DISCORD_ROBLOX_MESSAGE_ID` repository variable. A second workflow routes newly opened `bug` and `enhancement` issues to matching Discord channels.

### One-time setup (completed)

The workflow and publisher script are committed to `main`, the Discord webhook is stored as the `DISCORD_ROBLOX_WEBHOOK` secret, and the saved message ID is stored as the `DISCORD_ROBLOX_MESSAGE_ID` repository variable. No Discord window is needed for routine directory updates.

If you regenerate the Discord webhook, replace the GitHub Actions secret with the new URL. Keep the URL out of repository files and public messages. If the saved directory message is deleted, clear the `DISCORD_ROBLOX_MESSAGE_ID` repository variable and run the workflow once; it will post a replacement, and its message ID must then be saved in the variable.

## Adding or changing a game later

1. Publish the Roblox experience and copy its current share link.
2. Add or edit one row in the `🎮 Play the games` table in the repository `README.md`. Keep the title in column one and make the final column a link, for example:

   `| 🆕 MY NEW GAME | Genre · Tags | Short description | [Play on Roblox →](https://www.roblox.com/games/1234567890) |` (or `https://www.roblox.com/join/yourcode`)

3. Commit the README change to `main`. GitHub Actions posts the refreshed full list to `#roblox-links` automatically.
4. In Creator Dashboard for that experience, add the Discord social link `https://discord.gg/hSuH2Agbsn` with title `Rishi Games Discord`.
5. For a real game release/update announcement, post truthful release details in `#game-updates`; the directory workflow does not invent update notes.

## Practical boundaries

- GitHub Actions can update the Discord link directory when the README changes; it does not publish Roblox builds or change Creator Dashboard settings.
- The GitHub webhook URL is stored as a repository secret; never commit it to the public repository.
- Discord webhooks post as a bot-style webhook and cannot answer questions, moderate users, or verify Roblox accounts. Keep Carl-bot and Bloxlink configured for those jobs.
- Do not put bot tokens or webhook URLs in the public repository, README, or this guide.


