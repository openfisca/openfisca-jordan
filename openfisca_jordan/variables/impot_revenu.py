from openfisca_core.model_api import MONTH, YEAR, Variable, max_, min_
import numpy as np

from openfisca_jordan.entities import Person


class revenu_annuel(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Annual wages of the person (JOD); pensions and end-of-service benefits are separate inputs"


class a_des_personnes_a_charge(Variable):
    value_type = bool
    entity = Person
    definition_period = YEAR
    label = "The taxpayer supports a spouse or children (exemption of art. 9 A.2 of Law No. 34 of 2014)"


class part_exoneration_personnes_a_charge(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    default_value = 1
    label = (
        "Share of the exemption for dependants claimed by this taxpayer when several breadwinners claim it: share of "
        "the support shown by invoices or documents, otherwise equal shares (art. 9 E, from 2019)"
    )
    reference = (
        "Law No. 34 of 2014, art. 9 E (هـ), as replaced by Law No. 38 of 2018, art. 7 — Official Gazette p. 7291: "
        "« وفي حال التقدم للاستفادة من هذا الإعفاء من اكثر من مكلف معيل يتم تقاسمها حسب نسبة الاعالة شريطة تقديم "
        "فواتير او مستندات معززه لذلك والا فانه يتم تقاسمها بالتساوي بين المعيلين »"
    )


class nombre_enfants_a_charge(Variable):
    value_type = int
    entity = Person
    definition_period = YEAR
    label = "Number of children supported by the taxpayer (deduction of art. 9 A.3.c of Law No. 34 of 2014)"


class frais_justifies_contribuable(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = (
        "Documented medical, education, rent, housing-loan interest and murabaha expenses of the taxpayer (JOD); "
        "2015-2018: of the whole household, technical, engineering and legal services included"
    )


class frais_justifies_conjoint(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Documented expenses of the taxpayer's spouse (JOD), same kinds as frais_justifies_contribuable"


class frais_justifies_enfants(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Documented expenses of the children supported by the taxpayer (JOD), same kinds"


class deduction_frais_justifies(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Deduction for documented expenses (JOD), art. 9 A.2 (2015-2018) or A.3 (from 2019) of Law No. 34 of 2014"
    reference = "Income Tax Law No. 34 of 2014, art. 9 A.2 as enacted; art. 9 A.3 as replaced by Law No. 38 of 2018"

    def formula_2015_01_01(person, period, parameters):
        frais = (
            person("frais_justifies_contribuable", period)
            + person("frais_justifies_conjoint", period)
            + person("frais_justifies_enfants", period)
        )
        return min_(frais, parameters(period).impot_revenu.frais_justifies.plafond_menage)

    def formula_2019_01_01(person, period, parameters):
        p = parameters(period).impot_revenu.frais_justifies
        enfants = min_(
            person("frais_justifies_enfants", period),
            min_(p.par_enfant * person("nombre_enfants_a_charge", period), p.plafond_enfants),
        )
        return (
            min_(person("frais_justifies_contribuable", period), p.contribuable)
            + min_(person("frais_justifies_conjoint", period), p.conjoint)
            + enfants
        )


class exonerations_impot_revenu(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Exemptions of art. 9 A of the income tax law (JOD), within the ceiling of art. 9 B (and C from 2015)"
    reference = "Temporary Income Tax Law No. 28 of 2009, art. 9 A-B (2010-2014); Income Tax Law No. 34 of 2014, art. 9 A, B and C, and E from 2019"

    def formula_2010_01_01(person, period, parameters):
        p = parameters(period).impot_revenu
        exonerations = (
            p.exoneration_personnelle
            + p.exoneration_personnes_a_charge * person("a_des_personnes_a_charge", period)
            + person("deduction_frais_justifies", period)
        )
        return min_(exonerations, p.plafond_exonerations)

    def formula_2019_01_01(person, period, parameters):
        # Art. 9 E (2019) : l'exemption des personnes à charge se partage entre les soutiens de famille qui la
        # demandent ; la femme soutien de famille y a droit.
        p = parameters(period).impot_revenu
        exonerations = (
            p.exoneration_personnelle
            + p.exoneration_personnes_a_charge
            * person("a_des_personnes_a_charge", period)
            * person("part_exoneration_personnes_a_charge", period)
            + person("deduction_frais_justifies", period)
        )
        return min_(exonerations, p.plafond_exonerations)


class revenu_imposable(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Annual taxable income (JOD), after the exemptions of art. 9, rounded down to the dinar"
    reference = "Temporary Income Tax Law No. 28 of 2009, art. 9 and 11 D (2010-2014); Income Tax Law No. 34 of 2014, art. 9 and 11 E"

    def formula_2010_01_01(person, period, parameters):
        exonerations = person("exonerations_impot_revenu", period)
        return np.floor(max_(person("revenu_brut_imposable", period) - exonerations, 0))


class impot_revenu(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "Income tax of the person (JOD), schedule of art. 11 A of the income tax law"
    reference = "Temporary Income Tax Law No. 28 of 2009, art. 11 A (2010-2014); Income Tax Law No. 34 of 2014, art. 11 A"

    def formula_2010_01_01(person, period, parameters):
        return parameters(period).impot_revenu.bareme.calc(person("revenu_imposable", period))


class contribution_solidarite(Variable):
    value_type = float
    entity = Person
    definition_period = YEAR
    label = "National solidarity contribution of the person (JOD), 1 % of taxable income above 200,000 JOD"
    reference = "Income Tax Law No. 34 of 2014, art. 11 F.1.f, as replaced by Law No. 38 of 2018"

    def formula_2019_01_01(person, period, parameters):
        return parameters(period).impot_revenu.contribution_solidarite.calc(person("revenu_imposable", period))


WITHHOLDING_REFERENCE = "Executive Instructions No. 2 of 2019 on income tax withholding, art. 3 A"


class base_retenue_salaire(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Monthly wage above one twelfth of the exemptions of art. 9 A.1 and A.2, base of the withholding (JOD)"
    reference = WITHHOLDING_REFERENCE

    def formula_2019_01_01(person, period, parameters):
        p = parameters(period).impot_revenu
        exonerations = p.exoneration_personnelle + p.exoneration_personnes_a_charge * person(
            "a_des_personnes_a_charge", period.this_year
        )
        return max_(person("salaire_mensuel", period) - exonerations / 12, 0)


class retenue_impot_revenu_salaire(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Income tax withheld from the monthly wage by the employer (JOD), a payment on account of the annual tax"
    reference = "Executive Instructions No. 2 of 2019 on income tax withholding, art. 3 A.1"

    def formula_2019_01_01(person, period, parameters):
        bareme = parameters(period).impot_revenu.retenue_salaires.bareme
        return bareme.calc(person("base_retenue_salaire", period))


class retenue_contribution_solidarite_salaire(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "National solidarity contribution withheld from the monthly wage (JOD), 1 % above 16,666 JOD a month"
    reference = "Executive Instructions No. 2 of 2019 on income tax withholding, art. 3 A.2"

    def formula_2019_01_01(person, period, parameters):
        bareme = parameters(period).impot_revenu.retenue_salaires.contribution_solidarite
        return bareme.calc(person("base_retenue_salaire", period))


class base_retenue_pension(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = (
        "Part of the gross monthly pension above the exempt amount and above one twelfth of the exemptions of art. 9 A.1 "
        "and A.2, base of the withholding by the payer of the pension (JOD)"
    )
    reference = "Executive Instructions No. 2 of 2019 on income tax withholding, art. 8, referring to art. 3 A"

    def formula_2019_01_01(person, period, parameters):
        # Art. 8 : retenue « وفقاً لأحكام الفقرة (أ) من المادة (3) » sur ce qui dépasse 2 500 JD ; lu comme le renvoi
        # à tout l'art. 3 A, abattement d'un douzième des exemptions compris (pas d'autre lecture dans les textes vus).
        p = parameters(period).impot_revenu
        exonerations = p.exoneration_personnelle + p.exoneration_personnes_a_charge * person(
            "a_des_personnes_a_charge", period.this_year
        )
        return max_(person("pension_imposable", period) - exonerations / 12, 0)


class retenue_impot_revenu_pension(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Income tax withheld from the monthly pension by the legal person that pays it (JOD), a payment on account"
    reference = "Executive Instructions No. 2 of 2019 on income tax withholding, art. 8 and 3 A.1"

    def formula_2019_01_01(person, period, parameters):
        bareme = parameters(period).impot_revenu.retenue_salaires.bareme
        return bareme.calc(person("base_retenue_pension", period))


class retenue_contribution_solidarite_pension(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "National solidarity contribution withheld from the monthly pension (JOD), 1 % above 16,666 JOD a month"
    reference = "Executive Instructions No. 2 of 2019 on income tax withholding, art. 8 and 3 A.2"

    def formula_2019_01_01(person, period, parameters):
        bareme = parameters(period).impot_revenu.retenue_salaires.contribution_solidarite
        return bareme.calc(person("base_retenue_pension", period))
