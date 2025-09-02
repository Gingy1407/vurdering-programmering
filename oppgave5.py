class Motorsykkel:
    def __init__(self, merke, hastighet, antallKm):
        self.merke = merke
        self.hastighet = hastighet
        self.antallKm = antallKm

    def kjor(self, nyDistanse):
        self.antallKm += nyDistanse

    def hent_info(self):
        return f"Motorsykkel {self.merke}, {self.antallKm} km kjørt."

sykkel = Motorsykkel("Yamaha", 120, 5000)
sykkel.kjor(200)
print(sykkel.hent_info())
