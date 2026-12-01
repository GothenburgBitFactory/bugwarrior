import datetime

from pydantic import Field, ValidationError
import pytest
from taskw import TaskWarriorShellout

from bugwarrior.task import Date, Duration, Numeric, String, Task, Udas


class SampleUdas(Udas):
    PREFIX = "sample"
    UNIQUE_KEY = ("url",)

    number: Numeric = Field(title="Sample Number")
    url: String = Field(title="Sample URL")
    created: Date = Field(title="Sample Created")
    spent: Duration = Field(title="Sample Spent")


class SampleTask(Task):
    udas: SampleUdas


def sample_udas(**overrides):
    values = {
        "number": None,
        "url": "http://example.com",
        "created": None,
        "spent": None,
    }
    values.update(overrides)
    return SampleUdas(**values)


def test_core_attributes_are_coerced():
    task = SampleTask(
        udas=sample_udas(), priority="", status="pending", due="2026-05-20"
    )

    data = task.to_task_data()
    assert data["priority"] is None  # blank priority means no priority
    assert data["status"] == "pending"
    assert data["due"].tzinfo is not None  # naive input gets UTC
    assert data["due"].microsecond == 0  # sub-second precision dropped


@pytest.mark.parametrize(("field", "value"), [("priority", "m"), ("status", "PENDING")])
def test_core_attributes_reject_noncanonical_values(field, value):
    with pytest.raises(ValidationError):
        SampleTask(udas=sample_udas(), **{field: value})


def test_unset_core_attributes_are_omitted():
    # Only explicitly set core attributes are emitted, so legacy sparse records
    # are preserved.
    data = SampleTask(project="foundation", udas=sample_udas()).to_task_data()

    assert data["project"] == "foundation"
    assert "description" not in data


def test_udas_are_flattened_and_always_emitted():
    task = SampleTask(project="foundation", udas=sample_udas(number=7))

    assert task.to_task_data() == {
        "project": "foundation",
        # every UDA is emitted, even the unset one
        "samplenumber": 7,
        "sampleurl": "http://example.com",
        "samplecreated": None,
        "samplespent": None,
    }


def test_a_string_uda_accepts_none():
    # A service often leaves a field empty. Rejecting the null would fail the
    # whole target, not only this one record.
    class NullableUdas(Udas):
        PREFIX = "nullable"
        UNIQUE_KEY = ("url",)

        url: String = Field(title="Nullable URL")
        topic: String = Field(title="Nullable Topic")

    udas = NullableUdas(url="http://example.com", topic=None)

    assert udas.to_task_data()["nullabletopic"] is None


def test_serialize_is_derived_from_the_udas_model():
    assert SampleUdas.serialize() == {
        "samplenumber": {"type": "numeric", "label": "Sample Number"},
        "sampleurl": {"type": "string", "label": "Sample URL"},
        "samplecreated": {"type": "date", "label": "Sample Created"},
        "samplespent": {"type": "duration", "label": "Sample Spent"},
    }


def test_udas_rejects_an_unsupported_annotation():
    with pytest.raises(TypeError, match="unsupported UDA types: values"):

        class UnsupportedUdas(Udas):
            UNIQUE_KEY = ("name",)

            name: String = Field(title="Name")
            values: list[str] | None = Field(title="Values")


# Taskwarrior rejects Python's own "3:30:00" rendering of a timedelta, which is
# how https://github.com/GothenburgBitFactory/bugwarrior/pull/967 arose. It
# reads ISO 8601 but saves it in days, hours, minutes and seconds, so that is
# what we write: see test_duration_round_trips_through_taskwarrior.
DURATIONS = [
    (datetime.timedelta(hours=3.5), "PT3H30M"),
    (datetime.timedelta(0), "PT0S"),  # a zero duration is still a duration
    (datetime.timedelta(days=1, hours=1, minutes=1, seconds=1), "P1DT1H1M1S"),
    (datetime.timedelta(days=7), "P7D"),  # whole days carry no time part
    (datetime.timedelta(hours=2), "PT2H"),
    (datetime.timedelta(seconds=90), "PT1M30S"),
    (datetime.timedelta(seconds=1.6), "PT1S"),  # fractions are rejected
    (datetime.timedelta(seconds=-60), "PT0S"),  # negatives are rejected
]


@pytest.mark.parametrize(("spent", "expected"), [*DURATIONS, (None, None)])
def test_duration_is_emitted_as_iso_8601(spent, expected):
    task = SampleTask(udas=sample_udas(spent=spent))

    assert task.to_task_data()["samplespent"] == expected


@pytest.mark.parametrize(("spent", "expected"), DURATIONS)
def test_duration_round_trips_through_taskwarrior(config_environment, spent, expected):
    """
    Taskwarrior must store a duration exactly as we write it.

    It accepts several forms but saves only one of them. Write another one
    and the task looks changed on every sync, and is updated again and again.
    """
    emitted = SampleTask(udas=sample_udas(spent=spent)).to_task_data()["samplespent"]
    tw = TaskWarriorShellout(
        config_filename=str(config_environment.taskrc),
        config_overrides={"uda": {"samplespent": {"type": "duration"}}},
        marshal=True,
    )
    tw.task_add(description="round trip", samplespent=emitted)

    _, task = tw.get_task(description="round trip")

    assert emitted == expected
    assert task["samplespent"] == emitted


@pytest.mark.parametrize(("flag", "expected"), [(True, 1), (False, 0)])
def test_boolean_is_stored_as_an_integer_in_a_numeric_uda(flag, expected):
    # Services pass JSON booleans such as GitHub's "draft" to numeric UDAs.
    number = SampleTask(udas=sample_udas(number=flag)).to_task_data()["samplenumber"]

    assert type(number) is int
    assert number == expected


@pytest.mark.parametrize("flag", [True, False])
def test_boolean_numeric_uda_is_accepted_by_taskwarrior(config_environment, flag):
    """
    Taskwarrior must accept a boolean which a service gave to a numeric UDA.

    Taskwarrior rejects "True" and "False" as numeric values, so the boolean
    must reach it as 0 or 1.
    """
    emitted = SampleTask(udas=sample_udas(number=flag)).to_task_data()["samplenumber"]
    tw = TaskWarriorShellout(
        config_filename=str(config_environment.taskrc),
        config_overrides={"uda": {"samplenumber": {"type": "numeric"}}},
        marshal=True,
    )
    tw.task_add(description="flag", samplenumber=emitted)

    _, task = tw.get_task(description="flag")

    assert task["samplenumber"] == int(flag)


def test_date_field_accepts_a_date():
    task = SampleTask(udas=sample_udas(), due=datetime.date(2024, 1, 1))

    assert task.due == datetime.datetime(2024, 1, 1, tzinfo=datetime.UTC)


def test_date_field_rejects_an_unsupported_type():
    # A raw TypeError would escape the handlers which report a ValidationError.
    with pytest.raises(ValidationError):
        SampleTask(udas=sample_udas(), due=1704067200)


def test_base_udas_has_no_udas():
    assert Udas.serialize() == {}


def test_task_exposes_the_udas_of_its_udas_model():
    assert SampleTask.get_udas_model() is SampleUdas
    assert SampleTask.serialize() == SampleUdas.serialize()
    assert Task.serialize() == {}


def test_get_unique_key():
    assert SampleTask.get_unique_key() == ("sampleurl",)


def test_udas_fields_are_required():
    with pytest.raises(ValidationError):
        SampleUdas(url="http://example.com")


def test_unique_key_rejects_a_null_value():
    with pytest.raises(ValidationError, match="cannot be None"):
        sample_udas(url=None)


def test_unique_key_rejects_a_misspelled_uda():
    with pytest.raises(TypeError, match="UNIQUE_KEY names undeclared fields: urll"):

        class MisspelledUdas(Udas):
            UNIQUE_KEY = ("urll",)

            url: String = None


def test_unique_key_rejects_a_core_attribute():
    with pytest.raises(TypeError, match="UNIQUE_KEY names undeclared fields: project"):

        class CoreAttributeKeyUdas(Udas):
            UNIQUE_KEY = ("project",)

            url: String = None


def test_unique_identifier_covers_only_the_unique_key():
    task = SampleTask(project="foundation", udas=sample_udas(number=7))

    # Sorted keys, so the identifier is stable regardless of field order, and
    # limited to the unique key, so unrelated edits do not orphan the task.
    assert task.unique_identifier() == '{"sampleurl": "http://example.com"}'


def test_a_schema_without_a_unique_key_is_an_error():
    with pytest.raises(AttributeError):
        Task.get_unique_key()


def test_unknown_field_is_rejected():
    with pytest.raises(ValidationError):
        SampleTask(udas=sample_udas(), bogus="nope")
