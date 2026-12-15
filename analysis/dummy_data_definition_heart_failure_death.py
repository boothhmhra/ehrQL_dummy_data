from ehrql import create_dataset
from ehrql.tables.core import patients, ons_deaths
from ehrql.tables.tpp import apcs, practice_registrations

dataset = create_dataset()
dataset.configure_dummy_data(population_size=50)

age = patients.age_on("2022-01-01")

possible_icd10 = ["B70", "I50", "I500", "I501", "I509", "I60"]

cause_of_death = (
    ons_deaths.underlying_cause_of_death.is_in(possible_icd10)
)

dataset.define_population(
    patients.exists_for_patient()
    & cause_of_death.exists_for_patient()
)

# I haven't finished this exercise