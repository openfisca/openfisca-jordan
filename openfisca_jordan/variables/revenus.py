from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_jordan.entities import Person


class salaire_brut(Variable):
    value_type = float
    entity = Person
    definition_period = MONTH
    label = "Gross monthly wage (JOD)"
