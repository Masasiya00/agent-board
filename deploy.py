"""Deploy AgentBoard to BSC mainnet via airdrop-agent v4 sender (burner-1).

Jalankan dari ~/workspace/skills-learn/airdrop-agent-v4:
  .venv/bin/python ~/workspace/agent-id-hackathon/deploy.py
Mode safe -> gate muncul (exit/gate exception) -> parent approve dari DB
-> jalankan perintah PERSIS yang sama lagi (payload identik mengonsumsi gate).
TIDAK mengubah policy.yaml; chain 'bsc' harus sudah ada di policy.yaml.
"""
import json
import sys

sys.path.insert(0, "/home/hatch/workspace/skills-learn/airdrop-agent-v4")

from aa.wallet import send as sender_mod  # noqa: E402
from aa import chains  # noqa: E402

BYTECODE = open("/home/hatch/workspace/agent-id-hackathon/build-bytecode.txt").read().strip()

out = sender_mod.send("bsc", "id-m69csh", "burner-1-v4", None,
                      value_wei=0, calldata=BYTECODE,
                      broadcast=True, contract_creation=True)
print("DEPLOY:", json.dumps(out, indent=2), flush=True)
w3, _ = chains.w3("bsc")
rcpt = w3.eth.get_transaction_receipt(out["tx"])
print("CONTRACT:", rcpt["contractAddress"], flush=True)
print("BLOCK:", rcpt["blockNumber"], "GAS_USED:", rcpt["gasUsed"], flush=True)
with open("/home/hatch/workspace/agent-id-hackathon/deploy-result.json", "w") as f:
    json.dump({"tx": out["tx"], "contract": rcpt["contractAddress"],
               "block": rcpt["blockNumber"], "gas_used": rcpt["gasUsed"]}, f, indent=2)
