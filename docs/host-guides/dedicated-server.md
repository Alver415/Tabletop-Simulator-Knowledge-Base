# Dedicated Server Quick Start

A dedicated server keeps a Tabletop Simulator table running while players come and go. Use this guide with the Windows or Linux dedicated server download. If you just want to play with friends while you host from the regular game, host a multiplayer game from the main menu. Only a dedicated host needs a Steam game server login token.

## 1. Get the host tokens

**Steam login.** Sign in to [Steam Game Server Account Management](https://steamcommunity.com/dev/managegameservers) with an account that owns Tabletop Simulator and has a qualifying phone number. Enter **286160** for the App ID, give the server a memo so you can recognize it, and choose **Create**. Copy the login token (GSLT). Use one per running server and reuse it on restarts. Keep it private.

**TTS ownership.** Register the dedicated host so players can join when TTS checks its owner. On a computer running the regular game, sign in to Steam and leave Tabletop Simulator at the main menu. Open a terminal in the **regular game's installation folder**. Run `.\tts.exe server token` in Windows PowerShell or `./tts server token` on Linux. Copy the `token` value from the response. If the tool cannot reach the game, enable **Settings > Other > Tools > AI Assistant Access** and retry. Keep this token private too.

## 2. Start a private table

### Windows

1. Open **Edit environment variables for your account** from Windows Search. Under **User variables**, choose **New**. Name it `TTS_SERVER_LOGIN_TOKEN` and paste the Steam login token as its value.
2. Add a second user variable named `TTS_SERVER_AUTH_TOKEN` with the TTS ownership token. Confirm the dialogs. These settings persist for this Windows user.
3. Open a **new PowerShell window** in the dedicated server folder and run the command below. It writes the log to `tts-server.log` in your user folder.

```powershell
& ".\Tabletop Simulator.exe" -batchmode -nographics -ttsServerPrivate -logFile "$HOME\tts-server.log"
```

### Linux

If you downloaded the Linux archive, run the following in its download folder to extract it with the executable permissions intact.

```bash
tar -xzf TabletopSimulator-DedicatedServer-linux-x86_64.tar.gz
cd tts-dedicated-server
```

In Bash in the dedicated server folder, run the commands below. At each prompt, paste the matching token and press Enter. Input stays hidden. The variables last for this shell session. For a service, set the same variables in its private environment.

```bash
read -rsp 'Steam login token: ' TTS_SERVER_LOGIN_TOKEN
printf '\n'
read -rsp 'TTS ownership token: ' TTS_SERVER_AUTH_TOKEN
printf '\n'
export TTS_SERVER_LOGIN_TOKEN TTS_SERVER_AUTH_TOKEN
./"Tabletop Simulator.x86_64" -batchmode -nographics -ttsServerPrivate -logFile "$HOME/tts-server.log"
```

## 3. Invite a player

Open `tts-server.log` in the host's home folder. Wait for **Hosting on server** followed by the server's Steam ID. Find **Server Passcode** in the same log. Share the ID and six-digit passcode privately with your players. Both hosting tokens stay on the host.

A player using the matching game version can join from the main menu. Press the backquote key (below Esc on a US keyboard) to open the **System Console**. Enter the following command, replacing `SERVER_ID` and `PASSCODE` with the values you sent. Keep the empty quotes for a table with no password.

```text
connect SERVER_ID "" PASSCODE
```

The private table stays out of the server browser. To host a public table, leave `-ttsServerPrivate` out of the launch command. Players can then find it in the server browser.

## If the server stops or players cannot join

- **"Dedicated servers require a Steam game server login token"** means the server process did not receive `TTS_SERVER_LOGIN_TOKEN`. On Windows, open a fresh PowerShell window after setting it. On Linux, launch from the shell or service where you set it. If the server window closed immediately, the launch commands above leave the message in `tts-server.log`.
- **Steam rejects the login.** Check that the token belongs to app **286160** and is used by only one running server. You can regenerate an expired token on the Steam account management page, then update the variable and restart the server.
- **The server is online but shows as unregistered.** Generate a fresh TTS ownership token from the signed-in regular game, update `TTS_SERVER_AUTH_TOKEN` on the host, and restart.
- **Steam cannot initialize on a host without the desktop Steam client.** Follow the runtime setup below for your operating system, then restart the server.
- **A private join fails.** Check the server ID and the latest passcode in the log. By default, restarting the server generates a new passcode.

### Install the Steam runtime on a headless host

Run these commands once as the user who runs the server, with SteamCMD on your path. SteamCMD can download the runtime anonymously. Your host still uses the Steam login token from step 1.

**Windows.** In PowerShell, open the dedicated server folder so the DLLs are copied beside the server executable.

```powershell
steamcmd +force_install_dir "$HOME\tts-steam-runtime" +login anonymous +app_update 1007 validate +quit
Copy-Item "$HOME\tts-steam-runtime\*64.dll" -Destination .
```

**Linux.** In Bash, download the runtime and link both 64-bit libraries into the directory Steam checks. If a link already exists, check that it points to a working copy of the library.

```bash
steamcmd +force_install_dir "$HOME/tts-steam-runtime" +login anonymous +app_update 1007 validate +quit
mkdir -p "$HOME/.steam/sdk64"
ln -s "$HOME/tts-steam-runtime/linux64/steamclient.so" "$HOME/.steam/sdk64/steamclient.so"
ln -s "$HOME/tts-steam-runtime/linux64/libsteamwebrtc.so" "$HOME/.steam/sdk64/libsteamwebrtc.so"
```
