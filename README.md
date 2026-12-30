# syumai’s Homebrew tap

## mymo

[mymo](https://github.com/syumai/mymo) is an independent desktop Markdown viewer powered by [k1LoW/mo](https://github.com/k1LoW/mo) and [MyGo](https://github.com/egoist/mygo). Thank you to [k1LoW](https://github.com/k1LoW) and the mo contributors for the viewer, live preview, search and original logo.

On macOS or Linux with Homebrew, run

```sh
brew install syumai/tap/mymo
mymo README.md
```

Homebrew verifies the release archive and builds the native app locally with Go. The archive includes the compiled web UI and Go dependencies. You don’t need Node.js or pnpm.

- **macOS** — Run `open "$(brew --prefix mymo)/mymo.app"` to launch the bundle. Homebrew keeps it in its own prefix and leaves Applications untouched.
- **Linux** — Install GTK 3 and WebKitGTK 4.1 with your distribution’s package manager. On Ubuntu 24.04 run `sudo apt install libwebkit2gtk-4.1-0`.

Quit mymo before upgrading. Homebrew manages updates for this build.

```sh
brew update
brew upgrade syumai/tap/mymo
```

To uninstall, run `brew uninstall syumai/tap/mymo`.

## Maintenance

[GitHub Actions](https://github.com/syumai/homebrew-tap/actions/workflows/mymo.yml) checks the latest public stable mymo release every six hours and on manual dispatch. A new version must pass installation and tests on macOS and Linux before the workflow commits the URL and SHA-256. Drafts and prereleases are excluded. A changed checksum for the same version requires manual review.

The formula is MIT licensed. See [mymo’s installation guide](https://github.com/syumai/mymo/blob/main/DOWNLOAD.md) for other platforms and installers.
