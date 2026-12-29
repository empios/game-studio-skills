# Godot 4.x — Starter `.gitignore` & CI Export

## 1. Minimalny `.gitignore`
```gitignore
# Godot 4 cache & local builds
.godot/
*.tmp
build/
export/
.DS_Store
# Nigdy nie ignoruj *.import, jeśli chcesz w pełni odtwarzalny import!
```

## 2. Starter `.github/workflows/godot-export.yml`
> Przypnij dokładnie tę samą wersję `GODOT_VERSION`, której używasz w edytorze i w `export_presets.cfg`.

```yaml
name: Godot CI
on: [push, pull_request]
jobs:
  export:
    runs-on: ubuntu-latest
    env:
      GODOT_VERSION: "4.7.2" # dopasuj do projektu!
    steps:
      - uses: actions/checkout@v6
      - name: Install Godot headless + export templates
        run: |
          echo "Download pinned Godot ${GODOT_VERSION} binary & templates from official releases"
      - name: Headless smoke launch
        run: godot --headless --path . --quit
      - name: Run GUT / GdUnit4 tests
        run: godot --headless --path . -s addons/gut/gut_cmdln.gd -gexit
      - name: Export Linux & Web release
        run: |
          mkdir -p build/linux build/web
          godot --headless --path . --export-release "Linux" build/linux/game.x86_64
          godot --headless --path . --export-release "Web"   build/web/index.html
```
*Dla `Web` multi-threaded:* upewnij się, że hosting zwraca nagłówki `Cross-Origin-Opener-Policy: same-origin` oraz `Cross-Origin-Embedder-Policy: require-corp` (w przeciwnym razie użyj eksportu *single-threaded*).
