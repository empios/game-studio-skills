# Szablony CI/CD gry (`build-and-devops-engineer`)

> Kopiuj i dostosuj pod docelowy silnik/repo gry. **Nigdy nie wklejaj kluczy API ani haseł do repo — wyłącznie GitHub Secrets!**

## 1. Szkielet `butler` (`itch.io`) — kanał `staging` przed `public`
```sh
# Wymaga sekretu: BUTLER_API_KEY
butler push ./dist/html5  <user>/<game-slug>:html5-staging  --userversion "$VERSION"
butler push ./dist/linux  <user>/<game-slug>:linux-staging  --userversion "$VERSION"
butler push ./dist/win64  <user>/<game-slug>:win64-staging  --userversion "$VERSION"
```

## 2. Szkielet SteamPipe (`app_build.vdf`) — najpierw gałąź `beta`!
```vdf
"AppBuild"
{
  "AppID"        "YOUR_APP_ID"
  "Desc"         "v1.0.0 beta candidate"
  "SetLive"      "beta"
  "ContentRoot"  "../dist/"
  "BuildOutput"  "../steam_out/"
  "Depots"
  {
    "YOUR_DEPOT_ID"
    {
      "FileMapping"
      {
        "LocalPath" "*"
        "DepotPath" "."
        "Recursive" "1"
      }
      "FileExclusion" "*.pdb"
    }
  }
}
```
*Rollback:* w panelu Steamworks przywróć poprzedni `BuildID` na gałęzi `default` — **zachowuj co najmniej 2 ostatnie buildy**!

## 3. Minimalny `build-manifest.json` (generowany per artefakt)
```json
{
  "version": "1.0.0",
  "gitSha": "0000000",
  "builtAtUtc": "2026-12-29T16:00:00Z",
  "platform": "linux-steamos",
  "sha256": "<checksum>"
}
```
