# OpenFisca Jordan

OpenFisca model of the Jordanian tax and benefit system (MOD-04).

Version 0.2 (lot 1) covers the **income tax of individuals** (Income Tax Law No. 34 of 2014, قانون ضريبة
الدخل رقم (34) لسنة 2014): personal exemption and exemption for dependants (art. 9 A.1 and A.2), taxable income
rounded down to the dinar (art. 11 E) and schedule of art. 11 A, as enacted from 2015 and as replaced by Law
No. 38 of 2018 from 2019, and the national solidarity contribution of 1 % above 200,000 JOD (art. 11 F.1.f, from
2019). From version 0.4, the deductions for documented expenses (art. 9 A.2 as enacted, A.3 from 2019) and the
ceiling on all exemptions (art. 9 B-C) are coded too. Not yet coded: monthly withholding, the split of the
dependants' exemption between breadwinners (art. 9 E) and schedules before 2015.

From version 0.5, the **social security contributions** of employees (Social Security Law No. 1 of 2014, قانون
الضمان الاجتماعي رقم (1) لسنة 2014) are coded monthly, from 2014: old age, disability and death (art. 59 A, phased
in to 11 % and 6.5 % in 2017), work injury (art. 24 A), maternity (art. 42 A.1) and unemployment (art. 48), on
the wage capped at 3,000 JOD (art. 20 A; the yearly indexation of art. 20 B is not known and not applied). Not
yet coded: voluntary members, military insured persons, hazardous occupations, young-worker reductions, the
suspension of March-May 2020, rates before 2014, and the tax treatment of the contributions.

Every parameter value cites the Arabic text that sets it, with its reference in the *Official Gazette*
(الجريدة الرسمية), as established in the [Jordan Tax-Benefit Guide](https://public-policy-guides.github.io/jordan/);
the *Gazette* archive is not online, so issue numbers are given as the texts or secondary sources state them.

## Install and test

```sh
uv sync --extra dev
uv run openfisca test --country-package openfisca_jordan tests
```

## License

AGPL-3.0.
