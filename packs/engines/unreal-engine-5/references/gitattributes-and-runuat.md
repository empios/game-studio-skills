# Unreal Engine 5.x — Git LFS Locking (`.gitattributes`) & `RunUAT`

## 1. `.gitattributes` (Git LFS + file locking dla binarnych assetów UE5!)
> Nigdy nie próbuj ręcznie mergować konfliktów w `.uasset` ani `.umap`. W zespole `>= 2` osób użyj Perforce (P4V) albo Git LFS z `lockable`.

```gitattributes
*.uasset  filter=lfs diff=lfs merge=lfs -text lockable
*.umap    filter=lfs diff=lfs merge=lfs -text lockable
*.upk     filter=lfs diff=lfs merge=lfs -text lockable
*.udk     filter=lfs diff=lfs merge=lfs -text lockable
*.fbx     filter=lfs diff=lfs merge=lfs -text lockable
*.png     filter=lfs diff=lfs merge=lfs -text lockable
*.tga     filter=lfs diff=lfs merge=lfs -text lockable
*.exr     filter=lfs diff=lfs merge=lfs -text lockable
*.wav     filter=lfs diff=lfs merge=lfs -text lockable
```

## 2. Minimalny `.gitignore` UE5
```gitignore
Binaries/
DerivedDataCache/
Intermediate/
Saved/
Build/
*.sln
*.vc.db
```

## 3. Starter `RunUAT BuildCookRun` (headless CI)
```sh
"$UE_ROOT/Engine/Build/BatchFiles/RunUAT.sh" BuildCookRun \
  -project="$PWD/MyGame.uproject" \
  -noP4 -platform=Win64 -clientconfig=Shipping \
  -cook -build -stage -pak -archive \
  -archivedirectory="$PWD/Saved/StagedBuilds"
```
*Przed wysyłką:* sprawdź log pod `PSO Precaching`, uruchom testy `Unreal Automation Framework` (`-ExecCmds="Automation RunTests MyGame; Quit" -unattended -nullrhi`) i zweryfikuj `Unreal Insights` na `min-spec`.
