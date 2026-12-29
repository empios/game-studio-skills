#!/usr/bin/env python3
"""Run deterministic smoke tests against helper scripts in skills/*/scripts/."""

from __future__ import annotations

import json
import math
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
    return proc


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # 1. check_contrast.py
        palette = tmp / "palette.json"
        palette.write_text(json.dumps({
            "pairs": [
                {"name": "primary_text", "fg": "#f4f4f5", "bg": "#111113", "min": 4.5},
                {"name": "ui_accent", "fg": "#e5484d", "bg": "#111113", "min": 3.0},
            ]
        }), encoding="utf-8")
        out = run([sys.executable, "skills/game-accessibility-auditor/scripts/check_contrast.py", str(palette)])
        assert "PASS" in out.stdout, out.stdout

        # 2. analyze_audio.py
        wav_path = tmp / "tone.wav"
        sr = 22050
        frames = bytearray()
        for i in range(sr // 2):
            s = int(0.4 * 32767 * math.sin(2.0 * math.pi * 440.0 * i / sr))
            frames.extend(struct.pack("<h", s))
        with wave.open(str(wav_path), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sr)
            wf.writeframes(bytes(frames))
        out = run([sys.executable, "skills/procedural-audio-and-sfx/scripts/analyze_audio.py", str(wav_path)])
        assert "OK" in out.stdout, out.stdout

        # 3. sim_balance.py
        out = run([sys.executable, "skills/economy-balancer/scripts/sim_balance.py", "--runs", "200", "--seed", "42"])
        assert "winrate" in out.stdout.lower(), out.stdout

        # 4. check_i18n.py
        pl_json = tmp / "pl.json"
        en_json = tmp / "en.json"
        pl_json.write_text(json.dumps({
            "card.shotgun.desc": {"text": "Zadaj {dmg} obr.", "maxLen": 30, "humanized": True}
        }), encoding="utf-8")
        en_json.write_text(json.dumps({
            "card.shotgun.desc": {"text": "Deal {dmg} dmg.", "maxLen": 30}
        }), encoding="utf-8")
        out = run([sys.executable, "skills/localization-manager/scripts/check_i18n.py", str(en_json), str(pl_json)])
        assert "OK" in out.stdout, out.stdout

        # 5. audit_provenance.py
        assets_dir = tmp / "assets"
        assets_dir.mkdir()
        (assets_dir / "hero.png").write_bytes(b"fake")
        ledger = tmp / "ledger.json"
        ledger.write_text(json.dumps({
            "schemaVersion": "1.0.0",
            "assets": [{
                "path": "hero.png",
                "tool": "Nano Banana 3",
                "aiCategory": "pre-generated",
                "humanWork": "curated",
                "license": "subscription-commercial"
            }]
        }), encoding="utf-8")
        out = run([sys.executable, "skills/asset-provenance-archivist/scripts/audit_provenance.py", str(assets_dir), str(ledger)])
        assert "OK" in out.stdout, out.stdout

        # 6. check_abi_sync.py
        spec = tmp / "abi.json"
        f_a = tmp / "render.blood"
        f_b = tmp / "host.js"
        f_a.write_text("pub const OFF_HP: u32 = 4\npub const OFF_AMMO: u32 = 8\n", encoding="utf-8")
        f_b.write_text("const OFF_HP = 4;\nconst OFF_AMMO = 8;\n", encoding="utf-8")
        spec.write_text(json.dumps({
            "files": [str(f_a), str(f_b)],
            "constants": {"OFF_HP": 4, "OFF_AMMO": 8}
        }), encoding="utf-8")
        out = run([sys.executable, "skills/engine-architect/scripts/check_abi_sync.py", str(spec)])
        assert "OK" in out.stdout, out.stdout

        # 7. comfyui_batch.py --dry-run
        wf_json = tmp / "workflow_api.json"
        wf_json.write_text(json.dumps({
            "3": {"class_type": "KSampler", "inputs": {"seed": 1, "steps": 20}},
            "6": {"class_type": "CLIPTextEncode", "inputs": {"text": "placeholder"}}
        }), encoding="utf-8")
        out = run([
            sys.executable, "skills/comfyui-local-pipeline/scripts/comfyui_batch.py",
            "--workflow", str(wf_json), "--prompt", "biohazard corridor",
            "--seed", "100", "--count", "2", "--dry-run"
        ])
        assert "DRY-RUN" in out.stdout, out.stdout

        # 8. sprite_tools.py (requires Pillow)
        try:
            from PIL import Image
            sheet = tmp / "sheet.png"
            img = Image.new("RGBA", (64, 32), (255, 0, 255, 255))
            for x in range(8, 24):
                for y in range(8, 24):
                    img.putpixel((x, y), (40, 200, 120, 255))
            for x in range(40, 56):
                for y in range(8, 24):
                    img.putpixel((x, y), (200, 60, 60, 255))
            img.save(sheet)
            out_dir = tmp / "sprites_out"
            out = run([
                sys.executable, "skills/sprite-and-atlas-engineer/scripts/sprite_tools.py",
                "slice-and-peel", str(sheet), "--cols", "2", "--rows", "1",
                "--key", "magenta", "--out", str(out_dir)
            ])
            assert "OK" in out.stdout and (out_dir / "atlas.json").exists(), out.stdout
        except ImportError:
            print("SKIP: Pillow not installed, skipped sprite_tools smoke test")

        # 9. sync_to_project.py dry-run
        out = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "proj_skills"),
            "--skills", "studio-producer,game-ui-designer",
            "--packs", "engines/godot-4",
            "--dry-run"
        ])
        assert "DRY-RUN" in out.stdout and "engines/godot-4" in out.stdout, out.stdout

        # 10. check_tile_seam.py (pass on uniform tile, fail on split edge)
        try:
            from PIL import Image
            good_tile = tmp / "tile_good.png"
            Image.new("RGB", (32, 32), (60, 64, 68)).save(good_tile)
            out = run([sys.executable, "skills/environment-and-tilemap-2d-artist/scripts/check_tile_seam.py", str(good_tile)])
            assert "PASS" in out.stdout, out.stdout

            bad_tile = tmp / "tile_bad.png"
            bt = Image.new("RGB", (32, 32), (10, 10, 10))
            for y in range(32):
                bt.putpixel((31, y), (240, 240, 240))
            bt.save(bad_tile)
            proc = subprocess.run(
                [sys.executable, "skills/environment-and-tilemap-2d-artist/scripts/check_tile_seam.py", str(bad_tile)],
                cwd=ROOT, text=True, capture_output=True,
            )
            assert proc.returncode == 1 and "FAIL" in proc.stdout, (proc.returncode, proc.stdout)
        except ImportError:
            print("SKIP: Pillow not installed, skipped check_tile_seam smoke test")

        # 11. pixel_snap.py (4x upscaled sprite + orphan + OKLab palette snap)
        try:
            from PIL import Image
            pal_path = tmp / "ramps.json"
            pal_path.write_text(json.dumps({
                "outline": "#141016",
                "ramps": {
                    "skin": ["#6a3e2c", "#9c6248", "#cf9172"],
                    "coat": ["#1c2a3a", "#314964", "#52749a"],
                },
            }), encoding="utf-8")

            # Build crisp 8x8 logical sprite upscaled 4x (32x32) with one orphan pixel inside coat.
            base = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
            for y in range(1, 7):
                for x in range(1, 7):
                    base.putpixel((x, y), (49, 73, 100, 255))  # #314964 coat mid
            for x in range(2, 6):
                base.putpixel((x, 2), (156, 98, 72, 255))  # #9c6248 skin mid
            base.putpixel((3, 5), (207, 145, 114, 255))  # isolated orphan inside coat
            upscaled = base.resize((32, 32), Image.NEAREST)
            raw_sprite = tmp / "raw_4x.png"
            upscaled.save(raw_sprite)
            snapped = tmp / "snapped_1x.png"
            rep = tmp / "snap_report.json"
            out = run([
                sys.executable, "skills/sprite-and-atlas-engineer/scripts/pixel_snap.py",
                str(raw_sprite), "--unfaker", "--palette", str(pal_path),
                "--out", str(snapped), "--report-out", str(rep),
            ])
            snap_data = json.loads(rep.read_text(encoding="utf-8"))
            assert "OK" in out.stdout and snap_data["logicalSize"] == [8, 8], (out.stdout, snap_data)
            assert snap_data["detectedScale"] == 4 and snap_data["orphansFixed"] == 1, snap_data

            # 12. check_palette_ramps.py (PASS on clean sprite, FAIL on collision & off-palette pixel)
            out = run([
                sys.executable, "skills/sprite-and-atlas-engineer/scripts/check_palette_ramps.py",
                str(pal_path), "--image", str(snapped),
            ])
            assert "PASS" in out.stdout, out.stdout

            bad_pal = tmp / "bad_ramps.json"
            bad_pal.write_text(json.dumps({
                "ramps": {
                    "skin": ["#314964", "#9c6248"],
                    "coat": ["#314964", "#1c2a3a"],  # shared color + decreasing luma
                },
            }), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, "skills/sprite-and-atlas-engineer/scripts/check_palette_ramps.py", str(bad_pal)],
                cwd=ROOT, text=True, capture_output=True,
            )
            assert proc.returncode == 1 and "FAIL" in proc.stdout, (proc.returncode, proc.stdout)

            bad_sprite = tmp / "off_pal.png"
            bs = Image.open(snapped).convert("RGBA")
            bs.putpixel((4, 4), (255, 0, 255, 255))
            bs.save(bad_sprite)
            proc = subprocess.run(
                [
                    sys.executable, "skills/sprite-and-atlas-engineer/scripts/check_palette_ramps.py",
                    str(pal_path), "--image", str(bad_sprite),
                ],
                cwd=ROOT, text=True, capture_output=True,
            )
            assert proc.returncode == 1 and "FAIL" in proc.stdout, (proc.returncode, proc.stdout)

            # 13. check_saturation_as_drawn.py (PASS balanced, FAIL neon + amber cast + heatmap)
            good_shot = tmp / "good_shot.png"
            Image.new("RGB", (32, 32), (62, 68, 76)).save(good_shot)
            hm = tmp / "heatmap.png"
            out = run([
                sys.executable, "skills/playtest-visual-reviewer/scripts/check_saturation_as_drawn.py",
                str(good_shot), "--max-warm-bias", "0.08", "--heatmap-out", str(hm),
            ])
            assert "PASS" in out.stdout and hm.exists(), out.stdout

            neon_shot = tmp / "neon_shot.png"
            ns = Image.new("RGB", (32, 32), (255, 210, 40))  # ultra-saturated + heavy amber cast
            for x in range(8):
                for y in range(8):
                    ns.putpixel((x, y), (255, 255, 255))  # 6.25% clipped white
            ns.save(neon_shot)
            proc = subprocess.run(
                [
                    sys.executable, "skills/playtest-visual-reviewer/scripts/check_saturation_as_drawn.py",
                    str(neon_shot), "--max-warm-bias", "0.08",
                ],
                cwd=ROOT, text=True, capture_output=True,
            )
            assert proc.returncode == 1 and "FAIL" in proc.stdout, (proc.returncode, proc.stdout)
        except ImportError:
            print("SKIP: Pillow not installed, skipped pixel_snap / palette_ramps / saturation smoke tests")

        # 14. generate_2d_normals.py (2-cell sheet zero-bleed + OpenGL vs DirectX Y-flip)
        try:
            from PIL import Image
            sheet2 = tmp / "norm_src.png"
            ns = Image.new("RGBA", (32, 16), (0, 0, 0, 0))
            for y in range(2, 14):
                for x in range(2, 14):
                    ns.putpixel((x, y), (180, 180, 180, 255))
            # Touch cell-0 right edge (x=15) vs cell-1 left edge (x=16) empty to ensure isolation.
            for y in range(4, 12):
                ns.putpixel((15, y), (200, 200, 200, 255))
            ns.save(sheet2)
            out_gl = tmp / "norm_gl.png"
            out_dx = tmp / "norm_dx.png"
            out = run([
                sys.executable, "skills/sprite-and-atlas-engineer/scripts/generate_2d_normals.py",
                str(sheet2), "--cols", "2", "--rows", "1", "--convention", "opengl", "--out", str(out_gl),
            ])
            assert "OK" in out.stdout and out_gl.exists(), out.stdout
            run([
                sys.executable, "skills/sprite-and-atlas-engineer/scripts/generate_2d_normals.py",
                str(sheet2), "--cols", "2", "--rows", "1", "--convention", "directx", "--out", str(out_dx),
            ])
            igl = Image.open(out_gl).convert("RGBA")
            idx = Image.open(out_dx).convert("RGBA")
            # Top edge of cell-0 dome: OpenGL +Y points up (G > 128), DirectX -Y flips it (G < 128).
            assert igl.getpixel((7, 2))[1] > 128, igl.getpixel((7, 2))
            assert idx.getpixel((7, 2))[1] < 128, idx.getpixel((7, 2))
            # Cell-1 stays fully transparent neutral (no bleed from x=15 in cell-0).
            assert igl.getpixel((16, 7)) == (128, 128, 255, 0), igl.getpixel((16, 7))
        except ImportError:
            print("SKIP: Pillow not installed, skipped generate_2d_normals smoke test")

        # 15. check_i18n.py --require-en-humanized (FAIL on unhumanized EN, PASS when humanized: true)
        proc = subprocess.run(
            [sys.executable, "skills/localization-manager/scripts/check_i18n.py", str(en_json), str(pl_json), "--require-en-humanized"],
            cwd=ROOT, text=True, capture_output=True,
        )
        assert proc.returncode == 1 and "UNHUMANIZED EN" in proc.stderr, (proc.returncode, proc.stderr)
        en_hum = tmp / "en_hum.json"
        en_hum.write_text(json.dumps({
            "card.shotgun.desc": {"text": "Deal {dmg} dmg.", "maxLen": 30, "humanized": True}
        }), encoding="utf-8")
        out = run([
            sys.executable, "skills/localization-manager/scripts/check_i18n.py",
            str(en_hum), str(pl_json), "--require-en-humanized",
        ])
        assert "EN+PL humanized gates PASS" in out.stdout, out.stdout

        # 16. sync_to_project.py --profile (indie=Godot4, indie-core, multiplayer, aa=UE5, aaa=UE5, web-rpg)
        out_ic = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "prof_indie"), "--profile", "indie", "--dry-run",
        ])
        ic_lines = [ln for ln in out_ic.stdout.splitlines() if ln.startswith("[DRY-RUN] sync ")]
        assert len(ic_lines) == 48 and "packs/engines/godot-4" in out_ic.stdout, (len(ic_lines), out_ic.stdout[:400])

        out_core = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "prof_core"), "--profile", "indie-core", "--dry-run",
        ])
        core_lines = [ln for ln in out_core.stdout.splitlines() if ln.startswith("[DRY-RUN] sync ")]
        assert len(core_lines) == 47, len(core_lines)

        out_mp = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "prof_mp"), "--profile", "multiplayer", "--dry-run",
        ])
        mp_lines = [ln for ln in out_mp.stdout.splitlines() if ln.startswith("[DRY-RUN] sync ")]
        assert len(mp_lines) == 51 and "packs/multiplayer/multiplayer-games" in out_mp.stdout, len(mp_lines)

        out_aa = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "prof_aa"), "--profile", "aa", "--dry-run",
        ])
        aa_lines = [ln for ln in out_aa.stdout.splitlines() if ln.startswith("[DRY-RUN] sync ")]
        assert len(aa_lines) == 55 and "packs/engines/unreal-engine-5" in out_aa.stdout, len(aa_lines)

        out_aaa = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "prof_aaa"), "--profile", "aaa", "--dry-run",
        ])
        aaa_lines = [ln for ln in out_aaa.stdout.splitlines() if ln.startswith("[DRY-RUN] sync ")]
        assert len(aaa_lines) == 66 and "packs/engines/unreal-engine-5" in out_aaa.stdout and "packs/aaa/console-porting-and-cert-qa" in out_aaa.stdout, len(aaa_lines)

        out_web = run([
            sys.executable, "scripts/sync_to_project.py",
            "--target", str(tmp / "prof_web"), "--profile", "web-rpg", "--dry-run",
        ])
        web_lines = [ln for ln in out_web.stdout.splitlines() if ln.startswith("[DRY-RUN] sync ")]
        assert len(web_lines) == 49 and "packs/web-games/via-www-game-architect" in out_web.stdout, len(web_lines)

        # 17. test_race_condition.py --selftest (safe endpoint == 1, vulnerable race > 1)
        out_race = run([
            sys.executable, "packs/web-games/via-www-game-architect/scripts/test_race_condition.py",
            "--selftest",
        ])
        assert "OK: selftest passed" in out_race.stdout, out_race.stdout

        # 18. scan_takeover.py (brownfield G0 scanner detects stack, legacy risk & Date.now)
        fake_repo = tmp / "legacy_web_rpg"
        (fake_repo / "locales").mkdir(parents=True)
        (fake_repo / "package.json").write_text("{}", encoding="utf-8")
        (fake_repo / "schema.sql").write_text("CREATE TABLE t (id INT);", encoding="utf-8")
        (fake_repo / "app.js").write_text("const t = Date.now(); localStorage.setItem('auth_token', 'x');", encoding="utf-8")
        (fake_repo / "hero.png").write_bytes(b"png")
        (fake_repo / "locales" / "pl.json").write_text(json.dumps({"a": {"text": "Hej"}}), encoding="utf-8")
        out_scan = run([
            sys.executable, "skills/takeover-and-baseline-auditor/scripts/scan_takeover.py",
            str(fake_repo),
        ])
        scan_data = json.loads(out_scan.stdout)
        assert scan_data["recommendedProfile"] == "web-rpg", scan_data
        assert scan_data["unknownLegacyRisk"] is True, scan_data
        assert scan_data["unhumanizedLocaleKeys"]["locales/pl.json"] == 1, scan_data
        assert len(scan_data["riskHints"]) == 2, scan_data

    print("ALL HELPER SCRIPT SMOKE TESTS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
