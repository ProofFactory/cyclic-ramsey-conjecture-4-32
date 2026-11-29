"""Sequentially reproduce the manuscript's checks, using only standard Python."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
APPENDIX = HERE / "appendix"


def run(script, *args):
    subprocess.run([sys.executable, "-B", str(script), *args], check=True)


if __name__ == "__main__":
    run(APPENDIX / "verify.py")
    run(HERE / "notes" / "round_nine" / "triangles" / "check_closure_audit.py")
    run(APPENDIX / "check_small_critical.py")
    run(APPENDIX / "check_even.py")
    run(APPENDIX / "check_full_ranks.py")
    run(APPENDIX / "check_balanced_split.py")
    run(APPENDIX / "check_round_seven.py")
    run(APPENDIX / "check_two_stacks.py")
    run(HERE / "notes" / "propagation" / "audit_two_stacks.py")
    run(HERE / "notes" / "two_rank" / "height_three.py")
    run(HERE / "notes" / "two_rank" / "all_cuts.py")
    run(HERE / "notes" / "propagation" / "check_eight_cuts.py")
    run(APPENDIX / "eight" / "check.py")
    run(HERE / "notes" / "propagation" / "check_trimmed.py")
    run(HERE / "notes" / "two_rank" / "all_cuts_bridge.py")
    run(HERE / "notes" / "two_rank" / "all_cuts_any_gap.py")
    run(APPENDIX / "five" / "check.py")
    run(APPENDIX / "four" / "replay.py")
    run(APPENDIX / "check_lower_short.py")
    run(HERE / "notes" / "round_eight" / "check_five_translate.py")
    run(HERE / "notes" / "round_eight" / "check_five_seed.py")
    run(APPENDIX / "six" / "check_six.py")
    run(APPENDIX / "seven" / "check.py")
    run(HERE / "notes" / "round_eight" / "check_rank_position.py")
    run(APPENDIX / "check_critical_cycles.py")
    run(HERE / "notes" / "round_eight" / "check_four_window.py")
    run(HERE / "notes" / "round_eight" / "check_local_pair.py")
    target = APPENDIX / "target28"
    with TemporaryDirectory() as tmp:
        run(target / "generate.py", tmp)
        for filename in ("upper.cnf", "upper.lrat"):
            with (Path(tmp) / filename).open("rb") as fresh, (target / filename).open("rb") as archived:
                while True:
                    chunk = fresh.read(65536)
                    if chunk != archived.read(65536):
                        raise ValueError("Regeneration disagrees for " + filename)
                    if not chunk:
                        break
    run(target / "check.py", str(target))
    print("All manuscript checks passed.")
