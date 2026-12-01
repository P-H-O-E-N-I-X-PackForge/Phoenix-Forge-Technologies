# Mod pins, Pakku builds and dev builds

How the pack's mod list works, how to change it, and how to turn it into zips: on your own machine, and through GitHub.

**The short version**

| I want to… | Do this |
| --- | --- |
| Use a newly uploaded version of one of my mods | `pakku update <slug>` ([section 3](#3-updating-a-pin)) |
| Add a mod | `pakku add prj --cf <slug>` ([section 4](#4-adding-a-mod)) |
| Remove a mod | `pakku rm <slug>` ([section 5](#5-removing-a-mod)) |
| Check the pack on my machine | `pakku export`, then use `build/` ([section 6](#6-building-the-zips-on-your-own-machine)) |
| Get a build testers can download | Run **PFT dev build** on GitHub ([section 8](#8-a-dev-build-through-github)) |

---

## 1. How it fits together

The pack is a **Pakku** project (Pakku v1.5.0). Three things in the repo matter:

| File or folder | What it is | You edit it by |
| --- | --- | --- |
| `pakku-lock.json` | The **pins**: every mod, and the exact CurseForge file of it. Also the Minecraft version (1.21.1) and loader (NeoForge 21.1.262). | Pakku commands. Do not edit by hand. |
| `pakku.json` | Pack settings: name, version, the folders copied into the pack (`config`, `defaultconfigs`, `kubejs`) and which mods are client-only (`"side": "CLIENT"`). | By hand, or `pakku cfg`. |
| `config/`, `defaultconfigs/`, `kubejs/` | Copied into every zip as overrides. | By hand (see the config notes in `conflux-editing.md` and the cookbook). |

Every mod comes from **CurseForge**, including all of ours. That means:

- a new version of one of our mods has to be **uploaded to CurseForge first**; the pack never sees a local jar;
- the zips contain exactly the files pinned in `pakku-lock.json`;
- the lock file is what you commit. Pushing it is how a pin change reaches the GitHub build.

A mod is identified by its **slug**, the last part of its CurseForge page address (`curseforge.com/minecraft/mc-mods/<slug>`). Our own:

| Mod | Slug |
| --- | --- |
| PhoenixCore | `phoenixcore` |
| Conflux | `phoenixconflux` |
| Continuum | `continuum-space` |
| Solaris | `solaris-map` |
| Fission | `phoenixs-fission` |
| Wiki | `phoenixwiki` |
| Chronicles | `phoenix-chronicles-quests` |
| Essentials | `phoenix-essentials` |
| Excavate | `phoenix-excavate` |
| Tesla Network | `phoenix-tesla-network` |
| Guilds | `phoenix-guilds` |
| Domains | `phoenix-domains` |
| Archive | `phoenixs-archives` |
| Blueprint | `phoenix-blueprint` |

`pakku ls` prints every slug in the pack.

---

## 2. Setting up Pakku on your machine

You need **Java 21**. Pakku is one jar, kept at `C:\Users\conno\tools\pakku\pakku.jar` (version 1.5.0, the same one the GitHub build uses).

Run it from the pack repo folder (`Phoenix-Forge-Technologies`). In PowerShell, with a Java 21 on the path:

```powershell
java -jar C:\Users\conno\tools\pakku\pakku.jar status
```

That is long to type, so it helps to make a shortcut for the session:

```powershell
function pakku { java -jar C:\Users\conno\tools\pakku\pakku.jar @args }
```

Everything below is written as `pakku <command>`. If `java` is an older version, point at a JDK 21 directly:

```powershell
& "C:\Program Files\Eclipse Adoptium\jdk-21.0.8.9-hotspot\bin\java.exe" -jar C:\Users\conno\tools\pakku\pakku.jar status
```

**CurseForge key.** Pakku needs a CurseForge API key to look mods up and download them:

```powershell
pakku credentials set --cf-api-key <your key>
```

It is stored on your machine, not in the repo. (The GitHub build has its own copy, a repository secret; see section 8.)

**Questions with a yes/no.** Pakku asks "Do you want to…?" for most changes. Add `-y` right after `pakku` to say yes to everything, for example `pakku -y update phoenixcore`.

Useful read-only commands:

| Command | Shows |
| --- | --- |
| `pakku ls` | Every mod in the pack |
| `pakku ls -c` | The same, with which ones have a newer version available |
| `pakku status` | Whether the pack and the lock file agree |
| `pakku insp <slug>` | One mod: its files, side, dependencies |

---

## 3. Updating a pin

This is what you do after uploading a new version of one of our mods (or to take a newer version of any mod).

1. **Upload the new file to CurseForge** and let it finish processing (it has to be an approved release for Minecraft 1.21.1 and NeoForge).
2. In the pack repo:
   ```powershell
   pakku -y update phoenixcore
   ```
   You can name several at once: `pakku -y update phoenixcore phoenixconflux continuum-space solaris-map`.
3. **Check what it picked.** Open `pakku-lock.json` and look at the mod's `file_name` and file `id`, or run `pakku insp phoenixcore`. It must be the file you just uploaded. A file name with an old version number means CurseForge has not finished processing yet, or the upload was marked for another game version. Wait and run the update again.
4. Commit `pakku-lock.json`.

Things to know:

- `update` always takes the **newest** file CurseForge offers for the pack's Minecraft version and loader. Pakku cannot be told "use file 12345" from the command line. If you must stay on an older file, freeze that mod with `pakku cfg prj <slug> -u NONE` so a later `update` leaves it alone (`-u LATEST` puts it back).
- `pakku -y update --all` updates **everything**. Do it deliberately, on its own commit, and test the pack after: third-party mods change behaviour.
- The in-game pack is separate. Updating the lock file changes what the **zips** contain; it does not change your CurseForge instance. To test a local jar in your own instance, copy it into that instance's `mods` folder with the game closed.
- When two of our mods depend on each other (Core needs Fission, Conflux needs Wiki and so on), update them together so the pins agree.

---

## 4. Adding a mod

```powershell
pakku -y add prj --cf <slug-or-project-id>
```

`prj` plus `--cf` means "exactly this CurseForge project". The project id works as well as the slug (it is the number on the CurseForge page, in the sidebar's "About Project").

Pakku also pulls in the mod's **required dependencies** and lists them. Examples from earlier: adding `integrated-dynamics` brought `cyclops-core` and `common-capabilities`. To add the mod alone use `-D`: `pakku -y add prj --cf <slug> -D`.

After adding:

1. Open `pakku-lock.json` and check the file that was picked is for 1.21.1 NeoForge.
2. **Set its side if it is not needed everywhere.** Pakku decides from CurseForge's data; for a mod that only makes sense on one side, mark it in `pakku.json`:
   ```json
   "projects": {
       "some-client-mod": { "side": "CLIENT" }
   }
   ```
   or run `pakku cfg prj <slug> -s CLIENT`. Sides: `CLIENT` (left out of the server zip), `SERVER`, `BOTH`. A client-only mod on a server is a crash, which is why the server zip drops the `CLIENT` ones. Test the server zip (section 7) after adding anything that touches rendering or the GUI.
3. Commit `pakku-lock.json` and, if you changed it, `pakku.json`.
4. If the mod has a config you want the pack to ship, run the game once so it writes the file, tune it, and copy it into the repo's `config/` folder (the pack copies `config/` into every zip).

If a mod is **not on CurseForge** (or you need a file CurseForge does not host), Pakku cannot pin it. Options: put the jar in the pack's overrides (not recommended, it is outside the lock), or add it through `--mr` (Modrinth) or `--gh` (a GitHub release) with the same `add prj` command. The GitHub build downloads from whatever the lock file says, but our setup is CurseForge-only, so keep to CurseForge where you can.

---

## 5. Removing a mod

```powershell
pakku -y rm <slug>
```

Pakku also offers to remove dependencies that nothing else uses. Use `-D` to leave dependencies alone.

Afterwards:

- If the mod had entries in `pakku.json`'s `projects`, delete them.
- Its config files in `config/` are not removed. Delete them by hand if you do not want them shipped.
- **Look for things that referred to it**: recipes, gates and quests. For example, our recipes that need a mod that is no longer in the pack are skipped at load and logged as `[PFT] skipped recipe … needs item …` (and `skipped crafting recipe`). Start a server, search `latest.log` for those lines, and remove or fix every one that names the removed mod. PhoenixCore's recipe code is in `src/main/java/net/phoenix/core/common/data/recipe/pft/`.
- Commit `pakku-lock.json`.

---

## 6. Building the zips on your own machine

```powershell
pakku export
```

This reads the lock file, downloads every mod (once; they are cached in `build\.cache`), and writes two zips:

| Zip | Where | What it is |
| --- | --- | --- |
| Client / full pack | `build\curseforge\Phoenix Forge Technologies-<version>.zip` | A CurseForge-format pack: the manifest plus the overrides (`config`, `defaultconfigs`, `kubejs`). Import it into the CurseForge app or Prism. It does **not** contain the mod jars; the launcher downloads them from the manifest. |
| Server pack | `build\serverpack\Phoenix Forge Technologies-<version>.zip` | A ready server folder: the mod jars (without the `CLIENT`-only mods) and the overrides. About 190 MB. |

`build/` is ignored by git, so these never get committed.

Options:

- `pakku export --no-server` builds only the client zip (faster; skips the server pack).

The version in the zip names comes from `"version"` in `pakku.json`. Raise it there when you cut a build you want to tell apart.

**Trying the client zip.** In the CurseForge app: Create Custom Profile, then Import, choose the client zip. Or in Prism: Add Instance, Import from zip. Start it and check it reaches the main menu and a world loads.

---

## 7. Testing the server zip

A server pack that unzips is not a server pack that starts. The point of this step is to prove every mod loads on a dedicated server (client-only classes in a mod crash it). Do this after adding mods, and before sending a build to anyone.

1. Make a new empty folder, for example `C:\Users\conno\Desktop\PFT Core\pft-server-test` (the existing one there is set up for this).
2. Unzip `build\serverpack\…zip` into it. You get `mods`, `config` and friends.
3. **Install NeoForge 21.1.262** into that folder once: download the installer from NeoForge's site and run
   ```powershell
   java -jar neoforge-21.1.262-installer.jar --installServer
   ```
   (it needs Java 21; it creates `libraries` and `run.bat`.)
4. Set memory in `user_jvm_args.txt` (the line `-Xmx5G -Xms1G` was enough for a 12-thread laptop).
5. **Accept the Minecraft EULA yourself**: start the server once; it stops and writes `eula.txt`; open it and set `eula=true`. (Only you should do this.)
6. Start it:
   ```powershell
   .\run.bat nogui
   ```
7. Wait for `Done (…)! For help, type "help"`. A fresh start takes a minute or two.
8. Read `logs\latest.log` and `crash-reports\`. What to look for:
   - a crash report, or `Mod loading issue for: <modid>` at the top: that mod failed to load;
   - `Attempted to load class … for invalid dist DEDICATED_SERVER`: a client-only class was reached on the server. If it is one of ours, it needs `@OnlyIn(Dist.CLIENT)` (or the code moved out of the way); if it is someone else's, mark that mod `CLIENT` in `pakku.json` (and check nothing needs it on the server);
   - `[PFT] skipped recipe …` lines: recipes dropped because an ingredient does not exist. Each is a bug or a leftover (section 5).
9. Stop it with `stop` in the console.

To test your **own unreleased jar** on the server before uploading it, drop it into the server's `mods` folder in place of the pinned one (delete the old file with the same mod id, or you get a duplicate-mod error).

---

## 8. A dev build through GitHub

A dev build is a client zip and a server zip, built on GitHub from the lock file and published so a tester can download them without Pakku.

**What it does** (`.github/workflows/pft-dev-build.yml`, named **PFT dev build**):

1. Checks out the repo and installs Java 21.
2. Downloads Pakku v1.5.0 and checks its hash.
3. Writes the version `<pakku.json version>-dev.<run number>`, for example `0.1.0-dev.7`.
4. Logs in to CurseForge with the `CF_API_KEY` secret.
5. Runs `pakku export`, and renames the results to `PFT-client-<version>.zip` and `PFT-server-<version>.zip`.
6. Uploads both as a workflow artifact, and replaces a **rolling pre-release** called `pft-dev` on the repo's Releases page, with both zips attached.

**One-time setup**

- Add the secret: GitHub repo, **Settings, Secrets and variables, Actions, New repository secret**. Name `CF_API_KEY`, value your CurseForge API key. (Without it the export step fails.)
- The workflow needs permission to write releases. It already asks for `contents: write`; if the repo's **Settings, Actions, General, Workflow permissions** is on read-only, set it to read and write.

**Running one**

Before you start: commit and push the pins (`pakku-lock.json`), `pakku.json` and any config changes. The build uses what is on GitHub, not what is on your disk.

Either:

- **By hand:** repo, **Actions** tab, **PFT dev build** in the list, **Run workflow**, pick `main`, **Run workflow**; or
- **By tag:** push a tag that starts with `dev-` or `v`:
  ```powershell
  git tag dev-12
  git push origin dev-12
  ```
  The workflow does not run on ordinary pushes, only on these two.

It takes a few minutes (it downloads every mod). When it is green:

- the zips are on the run's page under **Artifacts**, and
- the **Releases** page has the **PFT dev build** pre-release; send testers that link. Each new build deletes the previous `pft-dev` release, so the link always points at the newest build.

**If it fails**

| Symptom | Likely cause |
| --- | --- |
| Fails at "Set version and CurseForge key" | The `CF_API_KEY` secret is missing or wrong |
| Fails at "Export" naming a mod | That mod's pinned file was removed from CurseForge, or it cannot be redistributed. Run `pakku update <slug>` and push |
| Fails at "Download Pakku" | The hash check failed; the Pakku version or its hash in the workflow has to match |
| "Publish rolling dev release" is denied | Workflow permissions are read-only (see setup) |
| A mod is missing from the client zip | It is marked `SERVER`-only (`pakku.json`); the workflow sets `export_server_side_projects_to_client` to `false` on purpose |

Note the build number only counts GitHub runs, so the version is `0.1.0-dev.<n>` however many times you ran `pakku export` yourself. To change the base version, edit `"version"` in `pakku.json`, commit and push.

---

## 9. Releasing for real

A dev build is not a release. For a real release:

1. Update the pins and test locally (sections 3 to 7).
2. Raise `"version"` in `pakku.json`, commit and push.
3. Run `pakku export` and use `build\curseforge\…zip` as the file you upload to the pack's CurseForge page, and `build\serverpack\…zip` as the server download. (The GitHub zips have a `-dev.<n>` version in the manifest; for a release build the zips on your machine are the ones to upload.)
4. Tag the commit (`git tag v0.1.0`, `git push origin v0.1.0`). The tag also starts a dev build, which is harmless.

---

## 10. A checklist for one update

1. Upload the new mod file(s) to CurseForge and wait for approval.
2. `pakku -y update <slugs>` and check `pakku-lock.json` has the new file names.
3. Add or remove mods if needed (sections 4 and 5), and fix configs.
4. `pakku export`, then start the server zip once (section 7). It must reach `Done`, with no crash report and no new `skipped recipe` lines.
5. Open the client zip in a test profile and load a world.
6. Commit `pakku-lock.json`, `pakku.json` and `config/`, and push.
7. Run **PFT dev build** and send the release link.
