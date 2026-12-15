import yaml

from pe import constants
from pe.evals import Eval as Base, Request


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("gpb.yaml").read_text())
        self.mu = float(d["mu_earth"])
        self.r = float(d["r_earth"]) + float(d["altitude"])
        c = constants.CODATA["c"][0]
        self.schiff = 1.5 * self.mu ** 1.5 / (c * c * self.r ** 2.5)      # rad/s, idealised orbit
        g = d["geodetic"]
        self.published = float(g["gr_prediction"])
        self.y, self.sigma = [g["measured"]], [g["sigma"]]

    def requests(self):
        return [Request("gyro", "gravity.gyroscope.geodetic_precession", mu=self.mu, r=self.r)]

    def model(self, answers):
        # published prediction for the real orbit, scaled by theory/Schiff for the idealised one
        return [self.published * answers["gyro"]["rate"] / self.schiff]
