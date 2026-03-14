# Setting Up Your ANTHROPIC\_API\_KEY Permanently

This guide walks you through how to set your Anthropic API key as a permanent environment variable so you never have to enter it every time you open a terminal.

\---

## Getting Your API Key

1. Go to [console.anthropic.com](https://console.anthropic.com/settings/keys)
2. Sign up or log in
3. Click "Create Key"
4. Copy the key (starts with `sk-ant-...`)
5. Save it somewhere safe — you won't be able to see it again

\---

## Windows

### Option A — Through Settings (Recommended)

1. Press the **Windows key** and search for **"Environment Variables"**
2. Click **"Edit the system environment variables"**
3. Click the **"Environment Variables"** button at the bottom of the window
4. Under **"User variables for (your username)"**, click **New**
5. Set the following:

   * **Variable name:** `ANTHROPIC\\\_API\\\_KEY`
   * **Variable value:** `sk-ant-your-key-here`
6. Click **OK** on all open windows
7. **Close and reopen** any terminal windows for the change to take effect

### Option B — Through PowerShell (One-Time Command)

Run this in PowerShell to set it permanently for your user account:

```powershell
\\\[System.Environment]::SetEnvironmentVariable("ANTHROPIC\\\_API\\\_KEY", "sk-ant-your-key-here", "User")
```

Close and reopen your terminal after running this.

### Option C — Through Command Prompt

```cmd
setx ANTHROPIC\\\_API\\\_KEY "sk-ant-your-key-here"
```

Close and reopen your terminal after running this.

### Verify It Worked (Windows)

Open a **new** terminal and run:

PowerShell:

```powershell
echo $env:ANTHROPIC\\\_API\\\_KEY
```

Command Prompt:

```cmd
echo %ANTHROPIC\\\_API\\\_KEY%
```

If it prints your key, you're good.

\---

## macOS

### Option A — Using .zshrc (Recommended for macOS Catalina and newer)

1. Open Terminal
2. Run:

```bash
echo 'export ANTHROPIC\\\_API\\\_KEY="sk-ant-your-key-here"' >> \\\~/.zshrc
```

3. Apply the change:

```bash
source \\\~/.zshrc
```

### Option B — Using .bash\_profile (Older macOS versions)

1. Open Terminal
2. Run:

```bash
echo 'export ANTHROPIC\\\_API\\\_KEY="sk-ant-your-key-here"' >> \\\~/.bash\\\_profile
```

3. Apply the change:

```bash
source \\\~/.bash\\\_profile
```

### Verify It Worked (macOS)

Open a **new** terminal and run:

```bash
echo $ANTHROPIC\\\_API\\\_KEY
```

If it prints your key, you're good.

\---

## Linux (Ubuntu / Debian / Kali / etc.)

### Option A — Using .bashrc (Recommended)

1. Open Terminal
2. Run:

```bash
echo 'export ANTHROPIC\\\_API\\\_KEY="sk-ant-your-key-here"' >> \\\~/.bashrc
```

3. Apply the change:

```bash
source \\\~/.bashrc
```

### Option B — Using .profile (Applies to all shells)

1. Open Terminal
2. Run:

```bash
echo 'export ANTHROPIC\\\_API\\\_KEY="sk-ant-your-key-here"' >> \\\~/.profile
```

3. Log out and log back in for it to take effect.

### Option C — System-Wide (All users on the machine)

1. Open Terminal
2. Run:

```bash
sudo sh -c 'echo "ANTHROPIC\\\_API\\\_KEY=sk-ant-your-key-here" >> /etc/environment'
```

3. Reboot or log out and back in.

### Verify It Worked (Linux)

Open a **new** terminal and run:

```bash
echo $ANTHROPIC\\\_API\\\_KEY
```

If it prints your key, you're good.

\---

## Raspberry Pi (Kali Linux / Raspbian)

Same steps as Linux above. If you're running Kali on your Pi, use the **.bashrc** method:

```bash
echo 'export ANTHROPIC\\\_API\\\_KEY="sk-ant-your-key-here"' >> \\\~/.bashrc
source \\\~/.bashrc
```

\---

## Security Tips

* **Never hardcode your API key** directly in your Python code
* **Never push your key to GitHub** — make sure `.env` and any files containing keys are in your `.gitignore`
* If you accidentally expose your key, go to [console.anthropic.com](https://console.anthropic.com/settings/keys) and revoke it immediately, then create a new one
* For team projects, consider using a `.env` file with the `python-dotenv` library instead of system environment variables

\---

## Troubleshooting

|Problem|Fix|
|-|-|
|Key not found after setting it|Make sure you opened a **new** terminal window|
|`set` command didn't persist on Windows|Use `setx` instead of `set`, or use the Settings method|
|`export` didn't persist on Mac/Linux|Make sure you added it to `.zshrc` or `.bashrc`, not just ran it in terminal|
|Authentication error in CyberSentinel|Double check your key is correct — no extra spaces or quotes|
|Key works in one terminal but not another|You set it temporarily — follow the permanent steps above|



