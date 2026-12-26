"""Build and check everything in this folder, from the frozen paper data.

    set PYTHONPATH=<certo checkout>\\src
    python build.py /path/to/reference-tree [--lean]

For the distributed short traces use python check_short.py instead.

Reads the paper folder and never writes there. Writes certs/, lean/ and
report.json here. Exit 0 only if every comparison holds.
"""
import hashlib
import json
import subprocess
import sys
import time
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "specs"))

import certo  # noqa: E402
from certo import CNF, CNFSpec, Limits, leanexport, verify  # noqa: E402
from certo.certificate import Certificate  # noqa: E402
from certo.engines import sat  # noqa: E402
from certo.engines.closure import closure  # noqa: E402
from certo.obligation import same_obligation  # noqa: E402
from twostars import PROFILES, closure_spec  # noqa: E402

LIM = Limits(timeout_ms=60_000)
COUNTS = {(3, 0): (40, 8, 206, 4584, 22343), (2, 0): (20, 12, 56, 372, 1184),
          (3, 1): (20, 6, 70, 658, 1628), (2, 1): (8, 6, 14, 44, 74)}
KEYS = ("targets", "initial", "exclusions", "responses", "choices")
bad = []


def need(ok, what):
    print("[{}] {}".format("ok" if ok else "XX", what), flush=True)
    if not ok:
        bad.append(what)
    return ok


def save(cert, name):
    text = json.dumps(cert.to_dict(), ensure_ascii=False, separators=(",", ":"))
    (HERE / "certs" / name).write_text(text, encoding="utf-8", newline="\n")
    return len(text)


def trace_lean(t, p, rounds):
    """The paper's Trace file for these rounds, whole: the same text its
    generator writes, so equality with the frozen file is equality of data."""
    tag = "{}{}".format(t, p)
    rs = []
    for rd in rounds:
        rows = []
        for step in rd:
            w, (a, b) = step.split(":")
            rows.append("([" + ",".join(w) + "]," + a + "," + b + ")")
        rs.append("[\n    " + ",\n    ".join(rows) + "]")
    return """-- Generated from audit/s6-certificate.json by generate_traces.py
import Switch
namespace TwoStars.Switch
set_option maxHeartbeats 20000000
set_option maxRecDepth 20000

def rounds{tag} : List (List Step) := {data}

theorem replay{tag} : replay {t} {p} (lifts {t} {p}) rounds{tag} = true := by
  decide +kernel

theorem progress{tag} : Progress {t} {p} :=
  progress_of_replay _ _ _ replay{tag}
end TwoStars.Switch
""".format(tag=tag, t=t, p=p, data="[\n  " + ",\n  ".join(rs) + "]")


def main(paper, with_lean):
    before = {f: hashlib.sha256(f.read_bytes()).hexdigest()
              for f in sorted(paper.rglob("*")) if f.is_file()}
    t0 = time.perf_counter()
    js = json.loads(subprocess.run(["node", str(paper / "audit" / "check.js")],
                                   capture_output=True, text=True, check=True).stdout)
    js_s = time.perf_counter() - t0
    need(js == json.loads((paper / "audit" / "report.json").read_text("utf-8")),
         "the JavaScript verifier reproduces its frozen report")
    js_of = {(r["t"], r["p"]): r for r in js["s6"]}
    frozen = json.loads((paper / "audit" / "s6-certificate.json").read_text("utf-8"))
    out = {"certo": certo.__version__, "javascript_seconds": round(js_s, 3),
           "profiles": []}
    for rec in frozen["profiles"]:
        t, p = rec["t"], rec["p"]
        tag = "{}{}".format(t, p)
        row = {"t": t, "p": p}
        for name, rounds in (("imported", rec["rounds"]), ("short", None)):
            t0 = time.perf_counter()
            r = closure(closure_spec(t, p), LIM, rounds=rounds)
            made = time.perf_counter() - t0
            if not need(r.certificate is not None and r.verdict.value == "proved",
                        "{} {}: closed".format(tag, name)):
                continue
            size = save(r.certificate, "{}_{}.json".format(name, tag))
            # read back from the file, as anybody else would
            again = Certificate.from_dict(json.loads(
                (HERE / "certs" / "{}_{}.json".format(name, tag)).read_text("utf-8")))
            t0 = time.perf_counter()
            rep = verify(again)
            checked = time.perf_counter() - t0
            need(rep.ok and rep.degree == "complete" and rep.solver_free,
                 "{} {}: verified from the file, complete, no solver".format(tag, name))
            need(same_obligation(again, closure_spec(t, p))["same"] is True,
                 "{} {}: it is about this spec".format(tag, name))
            n = r.meta["counts"]
            row[name] = dict(n, rounds=r.meta["rounds"], bytes=size,
                             make_seconds=round(made, 3),
                             verify_seconds=round(checked, 3), id=again.digest())
            lean = trace_lean(t, p, r.certificate.payload["rounds"])
            if name == "imported":
                got = tuple(n[k] for k in KEYS)
                need(got == COUNTS[t, p], "{}: the counts asked for {}".format(tag, got))
                j = js_of[t, p]
                need(got == (j["targets"], j["initial"], j["deletions"],
                             j["pairings"], j["switchAttempts"]) and j["remaining"] == 0,
                     "{}: the same counts as the JavaScript verifier".format(tag))
                need(lean == (paper / "lean" / "Trace{}.lean".format(tag)).read_text("utf-8"),
                     "{}: Trace{}.lean reproduced byte for byte".format(tag, tag))
            else:
                (HERE / "lean" / "Short{}.lean".format(tag)).write_text(
                    lean.replace("Generated from audit/s6-certificate.json by "
                                 "generate_traces.py", "Generated from a certo "
                                 "certificate, id " + again.digest()), encoding="utf-8", newline="\n")
                d = again.to_dict()
                d["digest"] = again.digest()
                (HERE / "lean" / "Certo{}.lean".format(tag)).write_text(
                    leanexport.EXPORTERS["state_closure"](d), encoding="utf-8",
                    newline="\n")
        out["profiles"].append(row)
    total = [sum(r["imported"][k] for r in out["profiles"]) for k in KEYS]
    need(total == [88, 32, 346, 5658, 25229], "totals {}".format(total))
    out["negative"] = negatives(frozen)
    out["extremal"] = extremal(js["examples"])
    if with_lean:
        out["lean"] = compile_lean(paper)
    after = {f: hashlib.sha256(f.read_bytes()).hexdigest()
             for f in sorted(paper.rglob("*")) if f.is_file()}
    need(before == after, "the paper folder is untouched")
    out["ok"] = not bad
    (HERE / "report.json").write_text(json.dumps(out, indent=1), encoding="utf-8",
                                      newline="\n")
    print("\n{} problem(s)".format(len(bad)))
    return 1 if bad else 0


def negatives(frozen):
    """Every exclusion of the frozen certificates removed, then every round
    merged into the one before: which of those does certo refuse?"""
    counts = {"dropped": 0, "dropped_refused": 0, "merged": 0, "merged_refused": 0}
    from certo import closure as C

    for rec in frozen["profiles"]:
        m = C.WordModel(closure_model(rec["t"], rec["p"]))
        rounds = C.read_rounds(rec["rounds"])
        targets = set(m.targets())

        def closed(rs):
            rep = C.replay(m, rs)
            return rep["problem"] is None and all(s in rep["excluded"] for s in targets)

        for j, rd in enumerate(rounds):
            for i, (s, _mv) in enumerate(rd):
                if s not in targets:
                    continue
                rs = [list(x) for x in rounds]
                rs[j].pop(i)
                counts["dropped"] += 1
                counts["dropped_refused"] += not closed([x for x in rs if x])
            if j:
                rs = rounds[:j - 1] + [rounds[j - 1] + rd] + rounds[j + 1:]
                counts["merged"] += 1
                counts["merged_refused"] += not closed(rs)
    need(counts["dropped"] == counts["dropped_refused"] and counts["dropped"] > 0,
         "every target left out is noticed ({})".format(counts["dropped"]))
    need(counts["merged"] == counts["merged_refused"] and counts["merged"] > 0,
         "every pair of rounds merged is refused ({})".format(counts["merged"]))
    return counts


def closure_model(t, p):
    from certo.engines.closure import _model

    return _model(closure_spec(t, p)).data


def extremal(examples):
    """Six boundary orders per example, each decided by `cases`: a colouring,
    or a refutation with its DRAT proof."""
    rows = []
    for ex in examples:
        A, L, R = ex["multiplicityMatrix"], ex["leftPorts"], ex["rightPorts"]
        n = len(A)
        edges = [(i, n + j) for i in range(n) for j in range(n) for _ in range(A[i][j])]
        yes = []
        for pi in permutations(range(3)):
            cnf = CNF()
            x = {(e, c): cnf.var("e{}c{}".format(e, c)) for e, c in
                 product(range(len(edges)), range(4))}
            taken = [set() for _ in range(2 * n)]
            for i in range(3):
                taken[L[i]].add(i)
                taken[n + R[pi[i]]].add(i)
            for e, ends in enumerate(edges):
                cnf.add(*[x[e, c] for c in range(4)])
                for v in ends:
                    for c in taken[v]:
                        cnf.add(-x[e, c])
                for f in range(e):
                    if set(ends) & set(edges[f]):
                        for c in range(4):
                            cnf.add(-x[e, c], -x[f, c])
            r = sat.cases(CNFSpec(cnf=cnf), LIM)
            ok = r.certificate is not None and verify(r.certificate).ok
            if not ok:
                need(False, "{} {}: {}".format(ex["name"], pi, r.detail))
                continue
            save(r.certificate, "extremal_{}_{}.json".format(
                ex["signatureCount"], "".join(map(str, pi))))
            if r.certificate.kind == "cnf_model":
                yes.append(list(pi))
        need(len(yes) == ex["signatureCount"] and yes == [
            q["permutation"] for q in ex["results"] if q["realizable"]],
            "{}: exactly {} orders extend, the same ones".format(ex["name"], len(yes)))
        rows.append({"example": ex["name"], "orders": yes})
    return rows


def compile_lean(paper):
    """The short traces against a COPY of the paper's Switch.lean, and certo's
    own files, which import nothing. Side by side, in a temporary folder."""
    import shutil
    import tempfile
    from concurrent.futures import ThreadPoolExecutor

    tmp = Path(tempfile.mkdtemp(prefix="twostars_lean_"))
    shutil.copy(paper / "lean" / "Switch.lean", tmp)
    chain = "leanprover/lean4:v4.35.0-rc3"
    lean = ["elan", "run", chain, "lean"]
    subprocess.run(lean + ["-o", "Switch.olean", "Switch.lean"], cwd=tmp, check=True)
    jobs = []
    for t, p in PROFILES:
        tag = "{}{}".format(t, p)
        for name, thm in (("Short", "TwoStars.Switch.progress" + tag),
                          ("Certo", "Certo.Closure.closed")):
            f = name + tag + ".lean"
            text = (HERE / "lean" / f).read_text("utf-8")
            (tmp / f).write_text(text + "\n#print axioms " + thm + "\n",
                                 encoding="utf-8", newline="\n")
            jobs.append((f, thm))

    def one(job):
        import os

        t0 = time.perf_counter()
        r = subprocess.run(lean + [job[0]], cwd=tmp, capture_output=True, text=True,
                           encoding="utf-8", env=dict(os.environ, LEAN_PATH=str(tmp)))
        return job[0], r.returncode, r.stdout.strip(), time.perf_counter() - t0

    rows = []
    with ThreadPoolExecutor(4) as pool:
        for f, rc, said, secs in pool.map(one, jobs):
            only = said.endswith("depends on axioms: [propext, Classical.choice, Quot.sound]")
            need(rc == 0 and only and "warning" not in said,
                 "{} compiles, standard axioms only".format(f) if only else f + ": " + said[:200])
            rows.append({"file": f, "seconds": round(secs, 1), "said": said[-90:]})
    shutil.rmtree(tmp, ignore_errors=True)
    return {"toolchain": chain, "files": rows}


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]).resolve(), "--lean" in sys.argv))
