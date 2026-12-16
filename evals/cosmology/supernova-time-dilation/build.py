"""One case: the exponent b of the DES light-curve widths.  Off-grid probes at other redshift ranges."""
import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("supernova-time-dilation/white2024.yaml").read_text())
    z_min, z_max = data["redshift_range"]
    case = {
        "id": "des-sn5yr-widths",
        "inputs": {"z_min": z_min, "z_max": z_max},
        "targets": {"stretch_exponent": data["b"]},
        "sigma": {"stretch_exponent": data["b_sigma_total_upper"]},
        "meta": {"supernovae": data["supernovae"], "sigma_stat": data["b_sigma_stat"], "sigma_sys": data["b_sigma_sys"]},
    }
    probes = [{"inputs": {"z_min": low, "z_max": high}} for low, high in ((0.01, 0.05), (1.5, 3.0))]
    return {"cases": [case], "probe_inputs": probes}
