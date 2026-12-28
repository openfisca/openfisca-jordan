# OpenFisca Jordan

OpenFisca model of the Jordanian tax and benefit system (MOD-04).

This version is a skeleton: entities, an empty parameter tree and one input variable. The legislation
(income tax, social security contributions, cash transfers) will come in lots, each parameter value citing
the Arabic text that sets it and its reference in the *Official Gazette* (الجريدة الرسمية). The legal analysis
is documented in the [Jordan Tax-Benefit Guide](https://public-policy-guides.github.io/jordan/).

## Install and test

```sh
uv sync --extra dev
uv run openfisca test --country-package openfisca_jordan tests
```

## License

AGPL-3.0.
