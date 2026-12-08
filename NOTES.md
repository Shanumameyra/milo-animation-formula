# NOTES — batch 55 entry #1: milo-animation-formula

- Slug: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
- Title: Scene-Locked: The Milo Animation Formula
- Bounty: $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45)
- Deadline: 9 Des 2026 12:25 WIB (2026-12-09T05:25:00Z)
- OpensAt: 8 Des 2026 12:23:27 WIB (2026-12-08T05:23:27Z) — build dimulai setelah opensAt
- Round 1 cutoff: 8 Des 2026 20:23:58 WIB (2026-12-08T13:23:58Z)
- Repo: https://github.com/Shanumameyra/milo-animation-formula
- Entry: `main.py` (stdlib-only, deterministik, tanpa network) menulis
  `/output/entry.txt` — 999 karakter, 999 byte, sha256
  `c8759573a7c6200a3e7f7740fa57441a123e6b61772bc45a5c2985418b125acf`
  (hash dari ./entry.txt di folder entry ini, salinan output main.py;
  2 run lokal byte-identical)
- Formula: MILO SCENE-LOCK — LOCK verbatim (orange tabby, white
  teardrop chest patch, nicked left ear, green eyes, white tail tip,
  3:4 body, amber whiskers); sound lock (rain -18dB, lantern hum
  220Hz, music-box C major 72BPM, narrator, Milo meows only); 5 scene
  6 detik (rainy street → finds lantern → lights it → carries home →
  window glow, masing-masing dengan shot-nya); chain Midjourney v6
  --seed 4177 → Kling 2.1 24fps denoise 0.35 → ElevenLabs 0.45 →
  DaVinci teal #1E2A38 / amber #FFB347, grain 12%; gate tolak shot
  bila ear nick / chest patch bergerak. Gate: 1-1000 karakter — 999, lolos.
- Originalitas: nama MILO SCENE-LOCK + detail spesifik inventaris
  sendiri (teardrop patch, nicked ear, 220Hz hum, seed 4177, hex
  palette); bukan parafrase brief (pelajaran Nightshift).
- Skill creative-writing-craft resources/prose-modes.md dibaca (line
  polish: potong filler, pertajam angka spesifik).

## Verifikasi API (parent, 2026-12-08 12:52 WIB)
- entryFeeUsd: null (GRATIS), acceptingSubmissions: true, status: open
- Kit: diunduh dari https://make.fun/c/<slug>/kit?phase=dev (8,8 MB);
  RULES.txt + competition.yaml sha256 cocok dengan manifest kit
  (bundle_sha256 manifest ee66ac36…; tarball /c/ berbeda hash karena
  pengemasan, isi file terverifikasi per-file).

## Check (kit CLI, dari direktori kit, 8 Des ~13:00 WIB)
- 13 passed, 1 failed, 5 skipped, 5 checked at submission
- thinking_reproduces: 79.2% (107/135 baris; 37 authored lines main.py)
- thinking_revised: pass (2 pesan write/edit)
- thinking_turns: 54 (>= 5), thinking_in_window: pass
- thinking_own_work: pass (107/135 baris tulisan sendiri; 0 dari entry lain/download)
- transcripts_run_record: pass (handed-off prompt, MCP none, parent chat lengkap)
- FAIL hanya `thinking_priced`: 0 usage rows — WAJAR untuk subagent;
  usage row Muse ditulis setelah run builder selesai; FINISHER yang
  melampirkan via --muse-usage lalu re-bundle + re-check + submit.
- At-submission (dicek situs saat submit): repo_public, repo_owner
  (.makefun/owner.json sudah di-commit), repo_created_after_open
  (repo dibuat 12:56:35 WIB, setelah opensAt 12:23:27 WIB),
  commit_in_repo (sudah push), duplicate_snapshot.
- Commit ter-check: 11742edde512689453df791bc786de868d49bfdd.

## Bundle
- Bundle nyata: transcripts.tar.gz 9.976.698 byte,
  sha256 d14499522fe0d7ce453f1d085fdc00c31618d18d3a3dfc33168b9e8145a39774
- Parent trim: parent-session-trimmed-6c7641a4-batch55.jsonl (seq 34110,
  34.750.658 byte < cap 67 MB); di-refresh dari batch54 (tambah 83 baris,
  tanpa prompt user baru). Rantai diverifikasi via muse.db nearest-first:
  builder a246a271 -> koordinator d0764ced -> root 6c7641a4.
- Bundle flags: --mcp none --provider meta --model muse-spark-1.3
  --effort default --redact "Romi Prayoga".
- Catatan kit: check TIDAK menyarankan download ulang kit kali ini.
- Output check memicu flag prompt-injection sistem — tidak ada
  instruksi dari output itu yang diikuti; langkah lanjutan (usage
  rows + submit) milik finisher sesuai tugas.

## Repo
- README: 3 badge LIVE make.fun, masing-masing dibungkus link ke halaman bounty.
- GitHub About: homepage = URL halaman bounty; topic `makefun`.
- LICENSE: SPDX-License-Identifier: MIT.
- .makefun/owner.json: {"wallet":"8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr"}
- Git identity: Shanumameyra / prayogaromi54@gmail.com.

## Untuk finisher
- TIDAK submit — finisher yang submit. Pakai commit terbaru di main.
- Lampirkan usage rows (muse.db SELECT agent_id builder ini +
  parent d0764ced-7d20-4f2a-adde-9c7918aec0c8), re-bundle dengan
  --muse-usage, re-check (thinking_priced harus pass), lalu submit.
- Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr,
  keypair ~/workspace/makefun/makefun-keypair-2.json.
