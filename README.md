<div align="center">

# 🐱 JN-SubmodUpdaterPlugin

**Keep your Just Natsuki submods up to date without leaving the game.**

See what changed in a new release, update one submod or install several updates together.

🔔 Update alerts · 📦 Bulk updates · 🖥️ PC & Android · 🌎 English & Spanish

[Download ZIP](https://github.com/The-Encoders-Club/JN-SubmodUpdaterPlugin/archive/refs/heads/master.zip) · [Installation](#installation) · [Developer guide](#usage)

</div>

> [!NOTE]
> The **Submods** menu lists submods that register with the plugin. Each author can also connect their submod to GitHub for updates. A missing entry can simply mean the author hasn't added support yet.

## 📖 About

The Encoders Club adapted [Booplicate’s Submod Updater Plugin](https://github.com/Booplicate/MAS-Submods-SubmodUpdaterPlugin) for Just Natsuki. This unofficial port adds a **Submods** button to the side menu, just below **Settings**. You can also open it from **Extras → Submods**.

## ✨ Features

* 🔔 **Update alerts** — Get an in-game notification when a compatible submod has a new release.
* 📝 **Release notes** — Open **What's new?** to read the author's changes before installing.
* ⚙️ **Individual settings** — Choose which submods to check automatically and which ones can send alerts.
* 📦 **Bulk updates** — Install several updates in one go and restart the game once.
* 🧩 **Compatibility checks** — See a warning if an update exceeds the maximum version supported by another registered submod.

<a id="installation"></a>

## 📥 Install

You'll need Just Natsuki on PC or Android and an internet connection to check for and download updates.

1. Close Just Natsuki and [download the ZIP](https://github.com/The-Encoders-Club/JN-SubmodUpdaterPlugin/archive/refs/heads/master.zip).
2. Extract the ZIP and open the outer folder. Copy the **Submod Updater Plugin** folder into `game/submods/`. On Android, use `Just Natsuki/game/submods/` in shared storage.
3. Launch the game and open **Extras → Submods**. Look for **Submod Updater Plugin** in the list.

<details>
<summary>Check your folder layout</summary>

```text
game/
└── submods/
    └── Submod Updater Plugin/
        ├── submod_updater_plugin.rpy
        ├── submod_utils.rpy
        ├── tl/
        │   └── spanish/
        └── … (PNG files)
```

Keep both scripts, the images and the translations together. If you see another folder between `submods` and `Submod Updater Plugin`, move the plugin folder up one level.

</details>

## 🚀 Update your submods

1. Open **Submods** and select **Check updates**.
2. Choose **Select a submod to update** to review available releases. Pick **What's new?** to read the release notes, then **Update now!** to install one update.
3. To install all eligible updates together, choose **Start bulk updating** from the main Submods screen.
4. Confirm your choice, wait for the downloads to finish and restart Just Natsuki.

> [!TIP]
> Use **Adjust settings** to change automatic checks and notifications for individual submods. This option appears once another submod has registered an updater.

## 🔧 Troubleshooting

| What you see | What to check |
| --- | --- |
| The Submods button is missing | Check the folder layout above, then fully close and reopen the game. |
| A submod appears but has no update | The author needs to register an updater and publish a newer GitHub release that the plugin can access. |
| An update fails | Look in `log/submod_log.txt` inside your Just Natsuki folder for the submod name and error details. |

To uninstall the plugin, close the game and remove `game/submods/Submod Updater Plugin/`. Other submods keep the versions you've installed.

<a id="usage"></a>

## 🛠️ For submod developers

The plugin includes a small registration framework for Just Natsuki. Add these blocks to a uniquely named `.rpy` file inside your submod folder. The guards let players use your submod even when the plugin is absent.

```renpy
init -990 python:
    if hasattr(store, "jn_submod_utils"):
        store.jn_submod_utils.Submod(
            author="Your Name",
            name="My Submod",
            description=_("A short description of what your submod does."),
            version="1.0.0"
        )

init -989 python:
    if hasattr(store, "sup_utils"):
        store.sup_utils.SubmodUpdater(
            submod="My Submod",
            user_name="Your-GitHub-Account",
            repository_name="My-Submod"
        )
```

Register the submod at `-990` and its updater at `-989`. Use the exact same name in both blocks, or pass the registered `Submod` object to the updater. You can also supply `coauthors` as a list of names and `settings_pane` as the name of a Ren'Py screen.

### Publish an update

1. Increase the version in your registration block, for example from `1.0.0` to `1.0.1`.
2. Create a ZIP with a single top-level folder containing your submod. The default extractor opens that folder and installs its contents over the existing files.
3. Publish a public GitHub **Release** tagged `1.0.1` or `v1.0.1`. Attach the ZIP as the first release asset. The plugin queries GitHub's latest release endpoint, so a tag alone won't trigger an update.
4. Test from the previous version. Check the release notes, install the update, restart and verify the version shown in **Submods**.

<details>
<summary>SubmodUpdater options</summary>

| Argument | Default | Purpose |
| --- | --- | --- |
| `should_notify` | `True` | Show update alerts. |
| `auto_check` | `True` | Check for updates automatically. |
| `allow_updates` | `True` | Allow installation through the plugin. |
| `submod_dir` | `None` | Override automatic folder detection with a path relative to `game/`. |
| `update_dir` | `None` | Install into the submod folder by default. An empty string targets the game’s base directory. |
| `extraction_depth` | `1` | Number of outer ZIP folder levels to descend before extracting. |
| `attachment_id` | `0` | Zero-based index of the release asset. Use `None` for GitHub’s source archive. |
| `tag_formatter` | `None` | Supply a function that converts a custom tag into a numeric version string. The default handles a leading `v`. |
| `redirected_files` | `None` | Move matching files into the submod folder. Defaults to `readme.md`, `license.md` and `changelog.md`, ignoring case. Pass an empty list to disable. |

</details>

<a id="api"></a>

<details>
<summary>API reference</summary>

Use `store.sup_utils.SubmodUpdater.getUpdater("My Submod")` to retrieve a registered updater. Space requests to GitHub at least an hour apart.

| Task | Methods |
| --- | --- |
| Find an updater or its folder | `getUpdater`, `getUpdaters`, `getDirectory`, `getDirectoryFor` |
| Check availability | `hasUpdate`, `hasUpdateFor`, `hasOutdatedSubmods`, `getUpdatersForOutdatedSubmods`, `isInBetaVersion` |
| Change preferences | `toggleNotifs`, `toggleAutoChecking`, `toggleUpdates` |
| Install a previously detected update | `downloadUpdateInThread` |
| Track progress | `isUpdating`, `hasUpdated`, `isUpdatingAny`, `isBulkUpdating` |
| Open a release page or local folder | `openURL`, `openFolder` |

Release properties can be `None` until a check succeeds. Read `latest_version`, `update_name`, `update_changelog`, `update_page_url` and `update_package_url` for the release details. The updater's `id` matches the registered submod name.

For implementation details, see [the updater source](Submod%20Updater%20Plugin/submod_updater_plugin.rpy) and [the registration framework](Submod%20Updater%20Plugin/submod_utils.rpy). Internal helpers include `_checkUpdate`, `_checkUpdateInThread`, `_downloadUpdate`, `_checkConflicts` and `_notify`.

</details>

## 🙏 Credits

* The Just Natsuki team, for the game.
* [Booplicate](https://github.com/Booplicate), for the original Monika After Story plugin.
* [The Encoders Club](https://github.com/The-Encoders-Club), for the Just Natsuki port and Spanish translation.
