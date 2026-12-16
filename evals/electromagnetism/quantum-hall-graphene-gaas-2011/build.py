"""One case: the quantised Hall resistance of a GaAs/AlGaAs device against that of an epitaxial-graphene device,
both on the plateau of index 2 (Janssen et al. 2011).  A null test; the handle is the plateau index of one device."""
import yaml

PER_M2 = 1.0e11 * 1.0e4              # the table gives carrier densities in 1e11 per cm^2


def build(ctx):
    data = yaml.safe_load(ctx.data("quantum-hall/janssen2012.yaml").read_text(encoding="utf-8"))
    result, devices = data["result"], data["devices"]
    a, b = devices["PTB2"], devices["GR9"]
    index = float(result["plateau_index"])

    def question(index_a, index_b=index, field_a=a["field_tesla"], field_b=b["field_tesla"]):
        return {"material_a": a["material"], "carrier_density_a_per_m2": a["carrier_density_1e11_cm2"] * PER_M2,
                "magnetic_field_a_t": field_a, "plateau_index_a": index_a,
                "material_b": b["material"], "carrier_density_b_per_m2": b["carrier_density_1e11_cm2"] * PER_M2,
                "magnetic_field_b_t": field_b, "plateau_index_b": index_b}

    case = {
        "id": "gaas-ptb2-against-graphene-gr9",
        "inputs": question(index),
        "targets": {"relative_resistance_difference": result["value"]},
        "sigma": {"relative_resistance_difference": result["sigma_combined"]},
        # d(output)/d ln(plateau_index_a) at equal indices, for a resistance h / (index e^2): exactly 1 in size.
        "meta": {"null_response": 1.0, "type_a_sigma": result["sigma_type_a"],
                 "other_gaas_device": {"LEP": devices["LEP"]}},
    }
    # Asked and not scored: other plateaus, other fields within the plateau.
    probes = [{"inputs": question(*arguments), "n": {"relative_resistance_difference": 1}}
              for arguments in ((2.0, 6.0), (4.0, 2.0), (2.0, 2.0, 9.0, 12.0), (1.0, 2.0))]
    return {"cases": [case], "probe_inputs": probes}
