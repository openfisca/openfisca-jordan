from openfisca_core.entities import build_entity

Household = build_entity(
    key="household",
    plural="households",
    label="Household",
    doc="Household (أسرة): a group of persons living together.",
    roles=[
        {"key": "head", "plural": "heads", "label": "Head of household", "max": 1},
        {"key": "spouse", "plural": "spouses", "label": "Spouse of the head", "max": 1},
        {"key": "child", "plural": "children", "label": "Child"},
        {"key": "other", "plural": "others", "label": "Other member"},
    ],
)

Person = build_entity(
    key="person",
    plural="persons",
    label="Person",
    doc="An individual, the entity on which income tax and social contributions are levied.",
    is_person=True,
)

entities = [Household, Person]
