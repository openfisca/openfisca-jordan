"""Social security contributions of employees, Social Security Law No. 1 of 2014.

Monthly, on the wage capped at the ceiling of art. 20 A. Covers the private-sector employee subject to all
insurances (old age, disability and death; work injury; maternity; unemployment). Voluntary members (art. 7 and
59 A.3) pay the old-age, disability and death insurance only. Young workers: exclusion from old-age
insurance in small firms (art. 4 D, October 2019 to 2022) and reduction of the employer's old-age contribution
(art. 59 C, Regulation No. 45 of 2024, from August 2024). Not modelled: military insured persons, hazardous
occupations, the suspension of March-May 2020.
"""

from openfisca_core.model_api import MONTH, Variable, min_, not_, select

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

    def formula_2019_10_01(person, period, parameters):
        # Art. 4 D (2019-2022) : le jeune exclu ne cotise pas à l'assurance vieillesse, invalidité et décès.
        taux = parameters(period).cotisations_sociales.salarie
        exclu = person("exclusion_vieillesse_jeune", period)
        return person("assiette_cotisations_sociales", period) * (
            taux.vieillesse_invalidite_deces * (1 - exclu) + taux.chomage
        )

    def formula_2023_01_01(person, period, parameters):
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

    def formula_2019_10_01(person, period, parameters):
        # Art. 4 D (2019-2022) : pour le jeune exclu, 1 % d'invalidité et décès au lieu de l'assurance vieillesse.
        p = parameters(period).cotisations_sociales
        taux = p.employeur
        exclu = person("exclusion_vieillesse_jeune", period)
        vieillesse = (
            taux.vieillesse_invalidite_deces * (1 - exclu) + p.jeunes.exclusion_2019.taux_invalidite_deces * exclu
        )
        return person("assiette_cotisations_sociales", period) * (
            vieillesse + taux.accidents_travail + taux.maternite + taux.chomage
        )

    def formula_2023_01_01(person, period, parameters):
        # Art. 59 C et règlement 45/2024 : réduction de la part patronale vieillesse (nulle avant août 2024).
        taux = parameters(period).cotisations_sociales.employeur
        reduction = person("reduction_vieillesse_employeur_jeune", period)
        return person("assiette_cotisations_sociales", period) * (
            taux.vieillesse_invalidite_deces * (1 - reduction) + taux.accidents_travail + taux.maternite + taux.chomage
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


class age(Variable):
    value_type = int
    entity = Person
    definition_period = MONTH
    label = "Age of the person in completed years"


class effectif_entreprise(Variable):
    value_type = int
    entity = Person
    definition_period = MONTH
    label = "Number of employees of the firm that employs the person"


class jordanien(Variable):
    value_type = bool
    default_value = True
    entity = Person
    definition_period = MONTH
    label = "The person is of Jordanian nationality"


class deja_assure_auparavant(Variable):
    value_type = bool
    entity = Person
    definition_period = MONTH
    label = "The person was covered by the Social Security Law on a compulsory basis before the current employment"


class exclusion_vieillesse_jeune_demandee(Variable):
    value_type = bool
    entity = Person
    definition_period = MONTH
    label = (
        "The firm, registered after Law No. 24 of 2019 and for less than five years, excludes this young worker from "
        "old-age insurance (art. 4 D, 2019-2022)"
    )


class exclusion_vieillesse_jeune(Variable):
    value_type = bool
    entity = Person
    definition_period = MONTH
    label = "Young worker excluded from old-age insurance, the firm paying 1 % for disability and death (art. 4 D)"
    reference = "Social Security Law No. 1 of 2014, art. 4 D, added by Law No. 24 of 2019, art. 2; repealed by Law No. 11 of 2023, art. 2"

    def formula_2019_10_01(person, period, parameters):
        p = parameters(period).cotisations_sociales.jeunes.exclusion_2019
        return (
            person("exclusion_vieillesse_jeune_demandee", period)
            * (person("age", period) <= p.age_maximum)
            * (person("effectif_entreprise", period) <= p.effectif_maximum)
        )

    def formula_2023_01_01(person, period, parameters):
        return person.filled_array(False)


class reduction_vieillesse_jeune_demandee(Variable):
    value_type = bool
    entity = Person
    definition_period = MONTH
    label = "The firm, private and not wholly publicly owned, asks for the reduction of Regulation No. 45 of 2024 (art. 3)"


class reduction_vieillesse_employeur_jeune(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Reduction of the employer's old-age contribution for a young worker, as a share of that contribution"
    reference = (
        "Social Security Law No. 1 of 2014, art. 59 C, added by Law No. 11 of 2023, art. 6; Regulation No. 45 of 2024, "
        "art. 2, 3 and 4"
    )

    def formula_2024_08_01(person, period, parameters):
        p = parameters(period).cotisations_sociales.jeunes.reduction_2024
        eligible = (
            person("reduction_vieillesse_jeune_demandee", period)
            * person("jordanien", period)
            * not_(person("deja_assure_auparavant", period))
            * (person("age", period) < p.age_limite)
        )
        effectif = person("effectif_entreprise", period)
        taux = select(
            [effectif <= p.effectif_petite_entreprise, effectif <= p.effectif_moyenne_entreprise],
            [p.taux_petite_entreprise, p.taux_moyenne_entreprise],
            default=0,
        )
        return eligible * taux
