"""Check the review queue and prevent premature paper registration."""
import csv
import hashlib
import re
from check import ROOT, load, require


def candidates():
    info = load("workflow/scope.json")
    path = ROOT / "workflow/candidates.csv"
    require(hashlib.sha256(path.read_bytes()).hexdigest() == info["sha256"], "candidate checksum")
    with path.open(encoding="utf-8", newline="") as src:
        records = list(csv.DictReader(src))
    require(len(records) == info["candidate_count"], "incorrect candidate count")
    require(info["namespace"] == load("workflow/baseline.json")["namespace"], "scope identity")
    for key in ("arxiv", "qatlas_id"):
        require(len({r[key] for r in records if r[key]}) == len(records), "duplicate or empty " + key)
    dois = [r["doi"].strip().casefold() for r in records if r["doi"]]
    require(len(dois) == len(set(dois)), "duplicate DOI requires review")
    require(not load("workflow/work-identities.json")["works"], "the initial queue must be unregistered")
    require(load("workflow/admitted.json") == {"papers": []}, "review and bind each admitted paper first")
    batch = 0
    index = 0
    for group in info["groups"]:
        for ordinal in range(1, group["count"] + 1):
            if (ordinal - 1) % 8 == 0:
                batch += 1
            item = records[index]
            require((item["field"], int(item["ordinal"]), int(item["batch"])) ==
                    (group["id"], ordinal, batch), "batch ordering changed")
            require(re.fullmatch(r"qa_[0-9a-z]+", item["qatlas_id"]), "unrecognized work identity")
            require(item["url"] == "https://arxiv.org/abs/" + item["arxiv"], "source link")
            require(item["status"] == "pending_review" and item["title"].strip(), "intake status")
            index += 1
    require(index == len(records) and batch + 1 == info["final_audit_batch"], "missing or extra entries")

    # This work already has a central implementation. Reconcile it before admitting it.
    qsl = [r for r in records if r["field"] == "C09" and r["ordinal"] == "7"]
    require(len(qsl) == 1 and qsl[0]["batch"] == "118" and qsl[0]["arxiv"] == "1810.02260"
            and qsl[0]["qatlas_id"] == "qa_01m0qv7bf22kentz4bypqrte09"
            and qsl[0]["doi"].casefold() == "10.1103/physreva.98.042132", "MixedStartQsl18 identity")
    require(not any((ROOT / "metadata/papers").glob("*.json")), "review existing proofs before registration")
    return records


if __name__ == "__main__":
    print("Candidates", len(candidates()), "admitted 0, registered 0")
