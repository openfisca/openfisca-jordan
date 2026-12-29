from openfisca_core.model_api import YEAR, Variable, max_
import numpy as np

from openfisca_jordan.entities import Person


class revenu_annuel(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Annual income of the person before exemptions (JOD), wages only in this version"


class a_des_personnes_a_charge(Variable):
    value_type = bool
    entity = Person
    definition_period = YEAR
    label = "The taxpayer supports a spouse or children (exemption of art. 9 A.2 of Law No. 34 of 2014)"


class revenu_imposable(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Annual taxable income (JOD), after the exemptions of art. 9 A.1 and A.2, rounded down to the dinar"
    reference = "Income Tax Law No. 34 of 2014, art. 9 A and 11 E"

    def formula_2015_01_01(person, period, parameters):
        p = parameters(period).impot_revenu
        exonerations = p.exoneration_personnelle + p.exoneration_personnes_a_charge * person(
            "a_des_personnes_a_charge", period
        )
        return np.floor(max_(person("revenu_annuel", period) - exonerations, 0))


class impot_revenu(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Income tax of the person (JOD), schedule of art. 11 A of Law No. 34 of 2014"
    reference = "Income Tax Law No. 34 of 2014, art. 11 A"

    def formula_2015_01_01(person, period, parameters):
        return parameters(period).impot_revenu.bareme.calc(person("revenu_imposable", period))


class contribution_solidarite(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "National solidarity contribution of the person (JOD), 1 % of taxable income above 200,000 JOD"
    reference = "Income Tax Law No. 34 of 2014, art. 11 F.1.f, as replaced by Law No. 38 of 2018"

    def formula_2019_01_01(person, period, parameters):
        return parameters(period).impot_revenu.contribution_solidarite.calc(person("revenu_imposable", period))
