"""Exempt income of art. 4 A of the income tax law: pensions, end-of-service benefits, disability.

Temporary Law No. 28 of 2009 (2010-2014), Law No. 34 of 2014 as enacted (2015-2018), as amended by Law No. 38 of
2018 (from 2019). The monthly withholding on pensions (Executive Instructions No. 2 of 2019, art. 8) is in
impot_revenu.py.
"""

from openfisca_core.model_api import ADD, MONTH, YEAR, Variable, max_, not_, set_input_divide_by_period

from openfisca_jordan.entities import Person


class pension_brute_mensuelle(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    set_input = set_input_divide_by_period
    label = "Gross monthly pension of the person, disability pension (al-ma'luliya) included (JOD)"


class pension_imposable(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Part of the gross monthly pension above the exempt amount of art. 4 A (JOD)"
    reference = "Law No. 28 of 2009, art. 4 A.15; Law No. 34 of 2014, art. 4 A.13 as enacted, A.14 as amended by Law No. 38 of 2018"

    def formula_2010_01_01(person, period, parameters):
        exoneree = parameters(period).impot_revenu.revenus_exoneres.pension_mensuelle
        return max_(person("pension_brute_mensuelle", period) - exoneree, 0)


class aveugle_ou_incapacite_totale(Variable):
    value_type = bool
    entity = Person
    definition_period = YEAR
    label = "Blind person or person totally incapacitated for work, whose income is exempt (art. 4 A)"
    reference = "Law No. 28 of 2009, art. 4 A.16; Law No. 34 of 2014, art. 4 A.14 as enacted, A.15 as amended by Law No. 38 of 2018"


class nombre_personnes_handicapees(Variable):
    value_type = int
    entity = Person
    definition_period = YEAR
    label = (
        "Number of persons with a continuous or permanent disability among the taxpayer, the spouse and the dependent "
        "children, holding the card of the disability law"
    )


class exoneration_handicap(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Exempt income for persons with a continuous or permanent disability (JOD), art. 4 A.20"
    reference = "Law No. 34 of 2014, art. 4 A.20, added by Law No. 38 of 2018, art. 4; Executive Instructions No. 2 of 2019, art. 9"

    def formula_2019_01_01(person, period, parameters):
        montant = parameters(period).impot_revenu.revenus_exoneres.handicap
        return montant * person("nombre_personnes_handicapees", period)


class indemnite_fin_service_avant_2010(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "End-of-service benefit received in the year, part due for services before 1 January 2010 (JOD)"


class indemnite_fin_service_2010_2014(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "End-of-service benefit received in the year, part due for services from 2010 to 2014 (JOD)"


class indemnite_fin_service_depuis_2015(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "End-of-service benefit received in the year, part due for services from 1 January 2015 (JOD)"


class indemnite_fin_service_imposable(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = (
        "Taxable part of the end-of-service benefit (JOD): added to income and taxed on the schedule until 2018, "
        "taxed apart at 9 % from 2019. The services before 2010 are exempt in full"
    )
    reference = "Law No. 28 of 2009, art. 4 A.14; Law No. 34 of 2014, art. 4 A.12 as enacted, A.13 as amended by Law No. 38 of 2018"

    def formula_2010_01_01(person, period, parameters):
        # Loi 28/2009 : services postérieurs à son entrée en vigueur (1/1/2010) exonérés à 50 %.
        p = parameters(period).impot_revenu.revenus_exoneres.fin_de_service
        apres_2010 = person("indemnite_fin_service_2010_2014", period) + person("indemnite_fin_service_depuis_2015", period)
        return apres_2010 * (1 - p.part_exoneree_services_2010_2014)

    def formula_2015_01_01(person, period, parameters):
        p = parameters(period).impot_revenu.revenus_exoneres.fin_de_service
        apres_2010 = person("indemnite_fin_service_2010_2014", period) + person("indemnite_fin_service_depuis_2015", period)
        return max_(apres_2010 - p.franchise_services_depuis_2010, 0)

    def formula_2019_01_01(person, period, parameters):
        p = parameters(period).impot_revenu.revenus_exoneres.fin_de_service
        services_2010_2014 = person("indemnite_fin_service_2010_2014", period) * (1 - p.part_exoneree_services_2010_2014)
        depuis_2015 = max_(person("indemnite_fin_service_depuis_2015", period) - p.franchise_services_depuis_2015, 0)
        return services_2010_2014 + depuis_2015


class impot_indemnite_fin_service(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Separate tax of 9 % on the taxable part of the end-of-service benefit (JOD), from 2019"
    reference = "Law No. 34 of 2014, art. 4 A.13 d, as amended by Law No. 38 of 2018, art. 4"

    def formula_2019_01_01(person, period, parameters):
        taux = parameters(period).impot_revenu.revenus_exoneres.fin_de_service.taux
        return taux * person("indemnite_fin_service_imposable", period)


class revenu_brut_imposable(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = (
        "Gross income subject to the schedule before the exemptions of art. 9 (JOD): wages, taxable part of pensions "
        "and, until 2018, of the end-of-service benefit, less the exempt income of art. 4 A"
    )
    reference = "Law No. 28 of 2009, art. 4 A; Law No. 34 of 2014, art. 4 A"

    def formula_2010_01_01(person, period, parameters):
        revenu = (
            person("revenu_annuel", period)
            + person("pension_imposable", period, options=[ADD])
            + person("indemnite_fin_service_imposable", period)
        )
        return revenu * not_(person("aveugle_ou_incapacite_totale", period))

    def formula_2019_01_01(person, period, parameters):
        revenu = person("revenu_annuel", period) + person("pension_imposable", period, options=[ADD])
        revenu = max_(revenu - person("exoneration_handicap", period), 0)
        return revenu * not_(person("aveugle_ou_incapacite_totale", period))


class contribution_solidarite_fin_service(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = (
        "National solidarity contribution withheld from the end-of-service benefit (JOD): 1 % of each dinar above "
        "200,000 JOD of the benefit after its exempt part"
    )
    reference = (
        "Executive Instructions No. 2 of 2019 on income tax withholding, art. 4 C: « على صاحب العمل أن يقتطع لحساب "
        "المساهمة الوطنية ما نسبته (1%) عن كل دينار يزيد على 200000 دينار من مكافأة نهاية الخدمة المستحقة بعد إجراء "
        "التنزيل الوارد في الفقرة (أ) من هذه المادة »; Law No. 34 of 2014, art. 11 F.1.f, as replaced by Law No. 38 of 2018"
    )

    def formula_2019_01_01(person, period, parameters):
        # Même seuil et même taux que l'art. 11 F.1.f (paramètre contribution_solidarite), appliqués à la part de
        # l'indemnité qui reste après l'exonération (art. 4 A des instructions = art. 4 A.13 b-c de la loi).
        bareme = parameters(period).impot_revenu.contribution_solidarite
        return bareme.calc(person("indemnite_fin_service_imposable", period))
