# Tray Icon Toggle

My hidden icons menu (the `^` next to the clock) kept filling up with icons I never click. Windows lets you move them between the taskbar and that menu, but not get rid of them, and the Windhawk mod I'd been using for this wanted each app's executable name typed into its settings. So I made this: right-click the arrow, flip a switch, and the icon is gone.

<img src="docs/demo-1.1.gif" width="640" alt="Demo">

## How it works

Right-click the `^` and the hidden icons menu opens along with a list of your apps. If the menu is already open, you can also right-click any empty spot in it. Turn an app off and its icon leaves the menu right away; turn it back on and it returns. Click anywhere else to close the list.

The apps you see in the menu at that moment come first, under "Running". Hidden ones stay in that group too, so you can always bring them back. Below them is every other app that has ever put an icon in the tray and is still installed, taken from the history Windows keeps. You can hide one of those before it even starts.

Each app shows up with its real name and icon instead of the tooltip text, since tooltips change all the time ("Connected", "Syncing", and so on). If a name is too long to fit, hover it to read the whole thing.

The "Safely Remove Hardware" and Bluetooth icons are in the list too, on Windows 11 24H2 and newer.

## A few details

When an icon is hidden, the others move over to fill its place, so the menu doesn't end up with gaps. The app itself keeps running normally.

The list matches your Windows theme (light or dark) and accent color. It also uses your Windows display language if it's one of these: English, Spanish, Portuguese, French, German, Italian, Dutch, Polish, Russian, Ukrainian, Turkish, Chinese, Japanese or Korean. Anything else falls back to English.

This only touches the hidden icons menu. Icons that sit directly on the taskbar stay where they are, and you can still drag icons between the two places as usual.

If you disable or uninstall the mod, every hidden icon comes back immediately.

I've tested it on Windows 11 26H2 (build 26300). It hooks into internal parts of the taskbar, so a big Windows update could break it. If that happens, please open an issue.

## Similar mods

[Disable Tray Icons](https://windhawk.net/mods/disable-tray-icons) stops the listed apps from creating tray icons at all, so they're gone from the taskbar too, and you type each executable name in its settings. Tray Icon Toggle only touches the hidden icons menu, and you pick apps from a list.

[System Tray Folders](https://windhawk.net/mods/system-tray-folders) sorts the icons in the same menu into folders, and [Nested Tray Drawer](https://windhawk.net/mods/nested-tray-drawer) moves the ones you drag onto its arrow into a second drawer. Both keep every icon reachable; this mod is for the ones you never want to see.

## Installing

Get it from the Windhawk mod catalog. If you'd rather try this version, create a new mod in Windhawk, paste in [`tray-icon-toggle.wh.cpp`](tray-icon-toggle.wh.cpp) and compile it.

## License

The mod is released under the [GPL-3.0](LICENSE).

The demo above is an animated mockup built from [`docs/demo/demo.html`](docs/demo/demo.html) by [`build.py`](docs/demo/build.py). Its icons come from [gilbarbara/logos](https://github.com/gilbarbara/logos) (CC0), [Phosphor](https://github.com/phosphor-icons/core) (MIT) and [Material Symbols](https://github.com/google/material-design-icons) (Apache 2.0), loaded through [Iconify](https://iconify.design). App logos belong to their owners and are only there to show what tray icons look like.
