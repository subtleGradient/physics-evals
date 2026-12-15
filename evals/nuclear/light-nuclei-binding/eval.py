import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request
from pe.theory import TheoryDeclined

MEV = 1.602176634e-13        # joule per MeV (exact: 1e6 * e)
FLOOR_MEV = 0.5              # declared theory-independent uncertainty floor; see SOURCES.md
MIN_ANSWERED = 4             # fewer nuclides answered than this: no prediction (see SOURCES.md)


class Eval(Base):

    def load(self):
        t = pd.read_csv(self.data_path("binding.csv"), comment="#")
        self.Z, self.N = t["Z"].to_numpy(float), t["N"].to_numpy(float)
        self.y = t["B_keV"].to_numpy(float) / 1000.0                                   # MeV
        self.sigma = np.hypot(FLOOR_MEV, t["unc_keV"].to_numpy(float) / 1000.0)        # floor and measurement in quadrature
        # One question per nuclide, so that a theory can decline one nuclide without declining the rest.
        self.questions = [Request(f"Z={z:.0f},N={n:.0f}", "nucleus.binding_energy", Z=np.array([z]), N=np.array([n]))
                          for z, n in zip(self.Z, self.N)]

    def requests(self):
        return self.questions

    def answers(self, ask):
        """A nuclide the theory declines becomes a point it does not cover (NaN; the eval is 'partial: true').
        A theory that covers fewer than MIN_ANSWERED nuclides has made no prediction here."""
        out, declined = {}, []
        for q in self.questions:
            try:
                out[q.key] = ask(q.capability, q.inputs)
            except TheoryDeclined as reason:
                out[q.key] = None
                declined.append(str(reason))
        if len(self.questions) - len(declined) < MIN_ANSWERED:
            raise TheoryDeclined(f"answers {len(self.questions) - len(declined)} of {len(self.questions)} nuclides "
                                 f"(fewer than {MIN_ANSWERED}); first refusal: {declined[0]}")
        return out

    def model(self, answers):
        values = [np.nan if answers[q.key] is None else np.ravel(answers[q.key]["B"])[0] for q in self.questions]
        return np.asarray(values, dtype=float) / MEV
