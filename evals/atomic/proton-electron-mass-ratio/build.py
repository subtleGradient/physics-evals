"""One case: the CODATA 2022 proton-to-electron mass ratio, asked as a prediction."""


def build(ctx):
    value, uncertainty, _ = ctx.pack_module().codata(ctx)["proton-electron mass ratio"]
    return {"cases": [{"id": "mp-over-me", "inputs": {}, "targets": {"ratio": value}, "sigma": {"ratio": uncertainty}}]}
