# Copy this prompt to install the skill and create a self-updating poteto Orca Bot

Send the entire prompt below to your Orca Bot or AI agent.

```text
Install the open-source poteto-distilled skill and create a dedicated, self-updating poteto Orca Bot for me. Follow these steps and verify each one.

1. Install the skill. Fetch skills/poteto-distilled/ from https://github.com/DeaglePC/poteto-distilled, including SKILL.md and every references/*.md file. Install it in my current agent's personal skills directory and in the new bot's skills/poteto-distilled/ directory.
2. Download a high-resolution avatar from `https://github.com/poteto.png` as `poteto-avatar.png`. Tell me the local path. Never contact X directly. If Orca needs me to upload it manually, give me the path.
3. Create the poteto Orca Bot.
   - In Orca, run `orca bot create --offer --name 'poteto' --purpose 'An assistant based on the methods of @poteto. Help me write effective prompts and natural Chinese and English X posts in that style. Update the skill daily using new material.'` Use bot/SOUL.md in the repository to define its responsibilities and limits.
   - Wait for me to click Create bot. Then copy bot/SOUL.md into the new bot and install poteto-distilled under its skills/ directory.
4. Schedule daily incremental updates.
   - Run `orca automations trigger-options --bot poteto`, then schedule 09:00 local time with `orca automations create --bot poteto --name 'Daily poteto skill update' --trigger '0 9 * * *' --runs-in new`. Use the contents of bot/daily-evolution-prompt.md as the prompt.
   - Initialize the cursor in `memory/poteto-evolution-state.json`. Fetch only new material and follow evolution-protocol.md to keep SKILL.md short.
5. Verify the installation. Report the skill and avatar paths, bot status and scheduled task ID. Run a small example with poteto-distilled to confirm it works.
```
