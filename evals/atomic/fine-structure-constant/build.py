"""One case: the CODATA 2022 fine-structure constant, asked as a prediction."""


def build(ctx):
    value, uncertainty, _ = ctx.pack_module().codata(ctx)["fine-structure constant"]
    return {"cases": [{"id": "alpha", "inputs": {}, "targets": {"alpha": value}, "sigma": {"alpha": uncertainty},
                       "meta": {"inverse": 1 / value}}]}
