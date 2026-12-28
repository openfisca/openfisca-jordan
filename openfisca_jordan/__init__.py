"""OpenFisca model of Jordan. Every parameter value cites the text that sets it, in its Arabic version,
with its reference in the Official Gazette (الجريدة الرسمية)."""

import os

from openfisca_core.taxbenefitsystems import TaxBenefitSystem

from openfisca_jordan import entities

COUNTRY_DIR = os.path.dirname(os.path.abspath(__file__))


class CountryTaxBenefitSystem(TaxBenefitSystem):
    def __init__(self):
        super().__init__(entities.entities)
        self.add_variables_from_directory(os.path.join(COUNTRY_DIR, "variables"))
        self.load_parameters(os.path.join(COUNTRY_DIR, "parameters"))
