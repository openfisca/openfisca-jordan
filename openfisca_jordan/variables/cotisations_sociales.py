"""Social security contributions of employees, Social Security Law No. 1 of 2014.

Monthly, on the wage capped at the ceiling of art. 20 A. Covers the private-sector employee subject to all
insurances (old age, disability and death; work injury; maternity; unemployment). Voluntary members (art. 7 and
59 A.3) pay the old-age, disability and death insurance only. Not modelled: military insured persons,
hazardous occupations, the reductions for young workers (art. 4 D, 2019-2022; art. 59 C and Regulation No. 45 of
2024) and the suspension of March-May 2020.
"""

from openfisca_core.model_api import MONTH, Variable, min_

from openfisca_jordan.entities import Person

REFERENCE = "Social Security Law No. 1 of 2014, art. 20, 24, 42, 48 and 59"


class salaire_mensuel(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Monthly wage of the person (JOD), base of the social security contributions and of the income tax withholding"


class affilie_securite_sociale(Variable):
    value_type = bool
    default_value = True
    entity = Person
    definition_period = MONTH
    label = "The person is an insured employee of the Social Security Corporation (all insurances)"


class assiette_cotisations_sociales(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Wage on which social security contributions are calculated, capped at the ceiling (JOD)"
    reference = "Social Security Law No. 1 of 2014, art. 20 A"

    def formula_2014_01_01(person, period, parameters):
        plafond = parameters(period).cotisations_sociales.plafond_salaire
        return person("affilie_securite_sociale", period) * min_(person("salaire_mensuel", period), plafond)


class cotisations_sociales_salarie(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Social security contributions withheld from the wage (JOD): old age, disability and death; unemployment"
    reference = REFERENCE

    def formula_2014_01_01(person, period, parameters):
        taux = parameters(period).cotisations_sociales.salarie
        return person("assiette_cotisations_sociales", period) * (taux.vieillesse_invalidite_deces + taux.chomage)


class cotisations_sociales_employeur(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = (
        "Social security contributions paid by the employer (JOD): old age, disability and death; work injury; "
        "maternity; unemployment"
    )
    reference = REFERENCE

    def formula_2014_01_01(person, period, parameters):
        taux = parameters(period).cotisations_sociales.employeur
        return person("assiette_cotisations_sociales", period) * (
            taux.vieillesse_invalidite_deces + taux.accidents_travail + taux.maternite + taux.chomage
        )


class salaire_soumis_cotisation_volontaire(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Monthly wage subject to deduction declared by a voluntary insured person (JOD), within the bylaws (art. 7 D)"


class cotisation_volontaire(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = (
        "Old-age, disability and death contribution paid by a voluntary insured person (JOD), employer's and insured's "
        "shares together, on the declared wage capped at the ceiling of art. 20 A"
    )
    reference = "Social Security Law No. 1 of 2014, art. 7, 20 A and 59 A.3"

    def formula_2014_01_01(person, period, parameters):
        p = parameters(period).cotisations_sociales
        assiette = min_(person("salaire_soumis_cotisation_volontaire", period), p.plafond_salaire)
        return assiette * p.volontaire
