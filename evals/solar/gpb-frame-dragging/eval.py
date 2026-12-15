import yaml

from pe import constants
from pe.evals import Eval as Base, Request


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("gpb.yaml").read_text())
        self.mu = float(d["mu_earth"])
        self.r = float(d["r_earth"]) + float(d["altitude"])
        c = constants.CODATA["c"][0]
        f = d["frame_dragging"]
        self.published = float(f["gr_prediction"])
        # Effective spin angular momentum per unit mass: the value for which Schiff's formula on the
        # idealised orbit gives the published prediction (it absorbs the guide-star projection).
        rate = abs(self.published) * float(d["mas"]) / float(d["year"])
        self.j = rate * 2.0 * c * c * self.r ** 3 / self.mu
        self.schiff = self.mu * self.j / (2.0 * c * c * self.r ** 3)
        self.y, self.sigma = [f["measured"]], [f["sigma"]]

    def requests(self):
        return [Request("gyro", "gravity.gyroscope.frame_dragging", mu=self.mu, j=self.j, r=self.r)]

    def model(self, answers):
        return [self.published * answers["gyro"]["rate"] / self.schiff]
