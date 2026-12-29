# Tray Icon Toggle

Choose which icons show up in the hidden icons menu, the one that opens from the `^` next to the clock. Right-click the arrow, turn an app off, and its icon is gone from the menu.

<img src="docs/demo-1.2.gif" width="600" alt="Demo">

## Installing

Get it from the [Windhawk mod catalog](https://windhawk.net/mods/tray-icon-toggle). To try the code in this repository instead, create a new mod in Windhawk, paste in [`tray-icon-toggle.wh.cpp`](tray-icon-toggle.wh.cpp) and compile it.

## How to use it

1. **Right-click the `^`.** The menu opens with a list of your apps next to it.
2. **Turn off the apps you don't want to see.** Their icons leave the menu right away.
3. **Click anywhere else** to close it.

If the menu is already open, you can also right-click any empty spot in it.

To bring an icon back, open the list again and turn the app on. The reset button at the top brings every icon back at once. There's no undo.

### What's in the list

The list has two tabs.

**Running** has the apps with an icon in the menu right now. The ones you've hidden stay here while they're running, so you can always bring them back.

**Other apps** has everything else you have installed that has ever put an icon in the tray. You can hide one of these before it even starts.

## Good to know

- Hiding an icon doesn't close the app. It keeps running as usual.
- Only the hidden icons menu changes. Icons on the taskbar itself stay where they are, and you can still drag icons between the two.
- If you disable or uninstall the mod, every icon comes back right away.
- The list follows your Windows theme, accent color, language and animation settings. You can also choose the theme and the language yourself in the mod's settings. It comes in 15 languages and uses English for the rest.
- If the list opens when you don't mean it to, the settings can make the right-click work only while you hold Ctrl, Shift or Alt.
- It works with the taskbar on any side of the screen.

## Compatibility

Windows 11 only. I use it on version 26H2 (build 26300). On versions older than 24H2, icons are matched by the app's name instead of its executable, which is less exact, and Windows' own icons, such as Bluetooth, aren't in the list.

The mod hooks into internal parts of the taskbar, so a Windows update can break it.

## Something not working?

[Report it with this form](https://github.com/LeandroRibeir0/tray-icon-toggle/issues/new?template=problem.yml). It asks for your Windows version and shows how to get the log, which usually points to the cause. You need a GitHub account to send it.

## Have an idea?

[Share it with this form](https://github.com/LeandroRibeir0/tray-icon-toggle/issues/new?template=suggestion.yml). You can suggest a feature or just tell me what you think of the mod. You need a GitHub account for this one too.

## Why I made it

My hidden icons menu kept filling up with icons I never click. Windows lets you move them between the taskbar and that menu, but not get rid of them. The mod I'd been using for this wanted each app's executable name typed into its settings, so I made one where you just flip a switch.

## Similar mods

[Disable Tray Icons](https://windhawk.net/mods/disable-tray-icons) stops an app from creating its icon at all, so it's gone from the taskbar too. You type the executable names in its settings.

[System Tray Folders](https://windhawk.net/mods/system-tray-folders) sorts the icons in the same menu into folders.

[Nested Tray Drawer](https://windhawk.net/mods/nested-tray-drawer) moves the icons you drag onto its arrow into a second drawer.

The last two keep every icon within reach. This one is for the icons you never want to see.

I tested this mod together with Nested Tray Drawer 0.1.14. If you have a problem using both, [report it](https://github.com/LeandroRibeir0/tray-icon-toggle/issues/new?template=problem.yml). With System Tray Folders, use one at a time.

## License and credits

The mod is released under the [GPL-3.0](LICENSE). Its reset icon is from [Lucide](https://lucide.dev) (ISC).

The demo above is an animated mockup built from [`docs/demo/demo.html`](docs/demo/demo.html) by [`build.py`](docs/demo/build.py). Its icons come from [gilbarbara/logos](https://github.com/gilbarbara/logos) (CC0), [Phosphor](https://github.com/phosphor-icons/core) (MIT), [Lucide](https://lucide.dev) (ISC) and [Material Symbols](https://github.com/google/material-design-icons) (Apache 2.0), loaded through [Iconify](https://iconify.design). App logos belong to their owners and are only there to show what tray icons look like.
