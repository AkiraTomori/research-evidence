import asyncio, json, os, sys, time
os.environ["APP_USE_BEDROCK"] = "false"
os.environ.pop("ANTHROPIC_API_KEY", None)
sys.path.insert(0, os.getcwd())
from experiments.run_experiment import _generate_one
pid, dtype, cond, rep = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
t0 = time.time()
r = asyncio.run(_generate_one(pid, dtype, cond, rep, tag="_subscription"))
r["wall_seconds"] = round(time.time() - t0, 1)
print(json.dumps(r, indent=1, default=str))
