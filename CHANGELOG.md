# Changelog

## 0.13.0

* National solidarity contribution on end-of-service benefits from 2019 (MOD-04), Executive Instructions No. 2 of
  2019, art. 4 C: 1 % of each dinar above 200,000 JOD of the benefit after its exempt part, with the threshold and
  rate of art. 11 F.1.f of the law. Variable contribution_solidarite_fin_service. 2 tests.

## 0.12.0

* Monthly withholding on pensions from 2019 (MOD-04), Executive Instructions No. 2 of 2019, art. 8: the legal person
  that pays a pension withholds on the part of the gross monthly pension above 2,500 JOD, under art. 3 A (monthly
  schedule after one twelfth of the exemptions of art. 9 A.1-A.2, read as part of the reference; 1 % above 16,666
  JOD). Variables base_retenue_pension, retenue_impot_revenu_pension, retenue_contribution_solidarite_pension. 3 tests.

## 0.11.0

* Suspension of old-age insurance in March, April and May 2020 (MOD-04), Defence Order No. 1 of 2020, items 1 and 2
  (Official Gazette No. 5626, 19 March 2020, p. 1918, read in the reproduction of Workers House): employees of private
  firms under the Labour Code pay no old-age share; the firm pays 1 % for disability and death instead of its
  old-age share, unless it keeps the employee in old-age insurance. New inputs secteur_prive_code_travail and
  maintien_assurance_vieillesse_2020; variables suspension_vieillesse_2020, hors_assurance_vieillesse and
  taux_invalidite_deces_substitution, shared with the exclusion of young workers of art. 4 D. 5 tests.

## 0.10.0

* Old-age contributions of young workers (MOD-04). Art. 4 D of Law No. 1 of 2014, added by Law No. 24 of 2019 (art. 2,
  Gazette p. 5554 read) from 1 October 2019 and repealed by Law No. 11 of 2023 (art. 2) from 1 January 2023: a firm of
  25 employees or fewer, registered after the law and for at most five years, may exclude workers aged 28 or under
  from old-age insurance, paying 1 % for disability and death. Art. 59 C (Law No. 11 of 2023) and Regulation No. 45
  of 2024 (art. 2-4, read in the SSC edition), from 1 August 2024: on request, the employer's old-age contribution is
  reduced by 40 % (25 employees or fewer) or 20 % (26 to 50) for Jordanians under 30 not previously insured. New
  inputs age, effectif_entreprise, jordanien, deja_assure_auparavant and the requests of the firm. 7 tests.

## 0.9.0

* Voluntary insured persons of the Social Security Corporation (MOD-04), Social Security Law No. 1 of 2014, art. 7
  and 59 A.3: cotisation_volontaire on the declared wage (input salaire_soumis_cotisation_volontaire) capped at the
  ceiling of art. 20 A; rate 14.5 % raised by 0.75 point each January from 2014 up to 17.5 % (15.25 % in 2014, 17.5 %
  from 2017), unchanged by Law No. 11 of 2023. Arabic text read in the SSC edition of the law (p. 54) and in the
  Adaleh reproduction of Law No. 11 of 2023. 3 tests.

## 0.8.0

* Art. 9 E of Law No. 34 of 2014, from 2019 (Law No. 38 of 2018, art. 7; Arabic text read on the Gazette, p. 7291):
  the exemption for dependants is shared between the breadwinners who claim it, a female breadwinner included; new
  input part_exoneration_personnes_a_charge (share of the support shown by documents, otherwise equal shares;
  default 1). The 2014 text (Gazette p. 7402) has no such rule. 3 tests.

## 0.7.0

* Exempt income of art. 4 A (MOD-04), 2010 onwards: exempt part of the gross monthly pension (4,000 JOD under Law
  No. 28 of 2009, 3,500 JOD under Law No. 34 of 2014, 2,500 JOD from 2019); end-of-service benefit (services before
  2010 exempt; 50 % of later services in 2010-2014; above 5,000 JOD taxable on the schedule in 2015-2018; from 2019,
  50 % of the services of 2010-2014 and the first 15,000 JOD of later services exempt, the rest taxed apart at 9 %);
  income of the blind and of persons totally incapacitated; 2,000 JOD per person with a disability from 2019 (art.
  4 A.20). New variable revenu_brut_imposable, base of revenu_imposable. Arabic text read on the Gazette pages
  reproduced by the ISTD (p. 7396 for 2014; p. 7288-7289 for Law No. 38 of 2018) and in the ISTD reproduction of
  Law No. 28 of 2009 (p. 9-10). 9 tests.

## 0.6.0

* Income tax of 2010-2014, temporary Law No. 28 of 2009 (MOD-04): schedule of art. 11 A (7 % up to 12,000 JOD,
  14 % above), exemptions of art. 9 A (12,000 JOD for the taxpayer, 12,000 JOD for the dependants) and ceiling of
  art. 9 B (24,000 JOD per family); formulas of exonerations_impot_revenu, revenu_imposable and impot_revenu start in
  2010. Arabic text read in the ISTD reproduction of the law, p. 16-17; Gazette reference not seen. 3 tests.
* Monthly withholding on wages from 2019, Executive Instructions No. 2 of 2019, art. 3 A: base_retenue_salaire,
  retenue_impot_revenu_salaire (brackets of 416 JOD, last threshold 83,333 JOD, after one twelfth of the exemptions of
  art. 9 A.1-A.2) and retenue_contribution_solidarite_salaire (1 % above 16,666 JOD a month); parameters
  impot_revenu.retenue_salaires. Text read in the Sarh tax library; Gazette No. 5558 as given by secondary sources.
  4 tests, which show the gap between twelve withholdings and the annual tax (1,502.40 against 1,500 JOD).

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
