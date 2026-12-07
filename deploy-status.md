# AgentBoard deploy — status

## 2026-12-07 ~23:1x WIB — GATE MENUNGGU APPROVAL PARENT
- Perintah: `cd ~/workspace/skills-learn/airdrop-agent-v4 && TZ=Asia/Jakarta .venv/bin/python ~/workspace/agent-id-hackathon/deploy.py`
- Gate: **#282** (tx, contract creation)
- From: burner-1-v4 0xCa686F336679FEf83024339706CC4dD8C6cd583b → to: None (contract creation)
- Gas: ~650654, fee ~0.00009760 BNB (gas price ~0,15 gwei — di atas estimasi koordinator 0,05 gwei, masih jauh di bawah cap policy 0,0005 dan saldo burner-1 0,00025 BNB)
- Setelah parent approve dari DB → re-run perintah PERSIS yang sama (payload identik mengonsumsi gate).

## Fix yang diterapkan sebelum gate
- BSC Parlia extraData 280 byte → `ExtraDataLengthError` di web3.py. Fix: `aa/chains.py` `w3()` kini inject `ExtraDataToPOAMiddleware` kalau policy chain punya `poa: true`; `policy.yaml` entri `bsc` ditambah `poa: true`. Tidak mengubah perilaku chain lain.
- `aa doctor`: fail hanya telegram_report, x_api, discord, forge, captcha (tidak menghambat deploy).

## Langkah berikut (setelah deploy sukses)
1. Catat alamat kontrak + tx hash (deploy-result.json).
2. Test post pertama dari agent wallet via `baw contract-call` (butuh gate → lapor parent).
3. Verifikasi source di BscScan (Sourcify dulu; kalau minta API key → blocker, lapor parent).
4. Isi alamat kontrak ke index.html + README, push ke Masasiya00/agent-board, cek GitHub Pages.
5. Lapor parent: alamat kontrak, tx deploy, tx test post, link BscScan verified, link repo + site. JANGAN submit ke form hackathon (URL form masih dicari parent).
