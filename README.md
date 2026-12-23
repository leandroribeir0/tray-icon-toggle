# Tray Icon Toggle

Choose which icons show up in the hidden icons menu, the one that opens from the `^` next to the clock. Right-click the arrow, turn an app off, and its icon is gone from the menu.

<img src="docs/demo-1.1.gif" width="600" alt="Demo">

## Why I made it

My hidden icons menu kept filling up with icons I never click. Windows lets you move them between the taskbar and that menu, but not get rid of them. The mod I'd been using for this wanted each app's executable name typed into its settings, so I made one where you just flip a switch.

## How to use it

1. **Right-click the `^`.** The menu opens with a list of your apps next to it.
2. **Turn off the apps you don't want to see.** Their icons leave the menu right away.
3. **Click anywhere else** to close it.

To bring an icon back, open the list again and turn the app on. There's nothing to set up first.

If the menu is already open, you can also right-click any empty spot in it.

## What's in the list

**Running** has the apps in the menu right now. The ones you've hidden stay here too, so you can always bring them back.

**Other apps** has everything else you have installed that has ever put an icon in the tray. You can hide one of these before it even starts.

## Good to know

- Hiding an icon doesn't close the app. It keeps running as usual.
- Only the hidden icons menu changes. Icons on the taskbar itself stay where they are, and you can still drag icons between the two.
- If you disable or uninstall the mod, every icon comes back right away.
- The list follows your Windows theme, accent color and language. It's translated into 15 languages and uses English for the rest.
- It works with the taskbar on any side of the screen.

## Compatibility

Windows 11 only. I use it on version 26H2 (build 26300).

On versions older than 24H2, icons are matched by the app's name instead of its executable, which is less exact.

The mod hooks into internal parts of the taskbar, so a Windows update can break it. If something stops working, please [open an issue](https://github.com/LeandroRibeir0/tray-icon-toggle/issues) and tell me your Windows version.

## Similar mods

[Disable Tray Icons](https://windhawk.net/mods/disable-tray-icons) stops an app from creating its icon at all, so it's gone from the taskbar too. You type the executable names in its settings.

[System Tray Folders](https://windhawk.net/mods/system-tray-folders) sorts the icons in the same menu into folders.

[Nested Tray Drawer](https://windhawk.net/mods/nested-tray-drawer) moves the icons you drag onto its arrow into a second drawer.

The last two keep every icon within reach. This one is for the icons you never want to see.

## Installing

Get it from the Windhawk mod catalog. If you'd rather try this version, create a new mod in Windhawk, paste in [`tray-icon-toggle.wh.cpp`](tray-icon-toggle.wh.cpp) and compile it.

## License

The mod is released under the [GPL-3.0](LICENSE).

The demo above is an animated mockup built from [`docs/demo/demo.html`](docs/demo/demo.html) by [`build.py`](docs/demo/build.py). Its icons come from [gilbarbara/logos](https://github.com/gilbarbara/logos) (CC0), [Phosphor](https://github.com/phosphor-icons/core) (MIT) and [Material Symbols](https://github.com/google/material-design-icons) (Apache 2.0), loaded through [Iconify](https://iconify.design). App logos belong to their owners and are only there to show what tray icons look like.
