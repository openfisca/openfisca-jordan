# Changelog

## 0.5.1

* Brackets of `impot_revenu/bareme.yaml` and `impot_revenu/contribution_solidarite.yaml` written in the long form
  `{value: x}` (`ppg-explorer fix --tier A`, OUT-11): json-model 5.2.0 rejects the short form `date: value`. Values
  unchanged.

## 0.5.0

* Social security contributions of employees, Social Security Law No. 1 of 2014 (MOD-04): monthly variables
  salaire_mensuel, affilie_securite_sociale, assiette_cotisations_sociales, cotisations_sociales_salarie and
  cotisations_sociales_employeur. Rates of art. 59 A (old age, disability and death: 9.5 / 5.75 % in 2014 rising to
  11 / 6.5 % in 2017; confirmed unchanged by Law No. 11 of 2023), art. 24 A (work injury 2 %), art. 42 A.1
  (maternity 0.75 %) and art. 48 (unemployment 0.5 / 1 %); wage ceiling of art. 20 A (3,000 JOD, indexation of
  art. 20 B not applied: values not found). Arabic text read in the SSC edition of the law; Gazette No. 5267 as
  given by secondary sources. 5 tests.

## 0.4.1

* `openfisca_jordan/units.yaml`: units of the parameters (`/1`, `currency-JOD`, year, month, day), required by
  json-model and the legislation explorer.

## 0.4.0

* Deductions for documented expenses: 4,000 JOD for the household (art. 9 A.2 as enacted, 2015-2018); from 2019
  (art. 9 A.3 as replaced by Law No. 38 of 2018), 1,000 JOD for the taxpayer and 1,000 for the spouse from 2020,
  1,000 per child up to 3,000 from 2019. Ceiling on exemptions: 28,000 JOD (2015-2018), 23,000 JOD (art. 9 B-C,
  from 2019). Variables exonerations_impot_revenu, deduction_frais_justifies and their inputs.
* References: the Gazette pages of Law No. 34 of 2014 (p. 7402) and Law No. 38 of 2018 (p. 7290-7291) read in the
  ISTD reproduction of the Gazette.

## 0.3.0

* National solidarity contribution of natural persons, 1 % of taxable income above 200,000 JOD (art. 11 F.1.f,
  Law No. 38 of 2018, from 2019).
* CI: ruff, yamllint and openfisca test on Python 3.11 and 3.12.

## 0.2.0

* Lot 1 (MOD-04): income tax of individuals, Law No. 34 of 2014 — exemptions of art. 9 A.1 and A.2 (2015, 2019,
  2020), taxable income rounded down (art. 11 E), schedule of art. 11 A (2015; Law No. 38 of 2018 from 2019).
* Test cases of the Jordan Tax-Benefit Guide (2016, 2019, 2025). Skeleton input `salaire_brut` removed.

## 0.1.0

* Skeleton (MOD-04): entities (household, person), empty parameter tree, gross wage input variable, smoke test.
