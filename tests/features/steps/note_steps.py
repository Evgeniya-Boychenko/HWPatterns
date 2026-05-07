from behave import given, when, then
from tests.factories.note_factory import NoteFactory
from tests.pages.notes_api import NotesAPI

api = NotesAPI()

@given("I have valid data")
def step_have_valid_data(context):
    """Создаем валидные данные для заметки"""
    context.note_data = NoteFactory.create_note(
        title="Test Note",
        content = "Test Content"
    )

@given("I have wrong data")
def step_have_wrong_data(context):
    """Создаем невалидные данные для заметки"""
    context.note_data = NoteFactory.create_note(
        title="",
        content = ""
    )

@given("I don't have a note list")
def step_have_empty_data(context):
    """Ничего не делаем, список и так пуст"""
    pass

@given("I have a note list")
def step_have_a_list(context):
    """Создаем заметку, чтобы список не был пустым"""
    data = NoteFactory.create_note(
        title="Existing",
        content = "Note"
    )
    api.create_note(data)

@given("I have a valid id")
def step_have_valid_id(context):
    """Создаем заметку и запоминаем ее id"""
    data = NoteFactory.create_note(
        title="For ID",
        content = "Test"
    )
    response = api.create_note(data)
    context.note_id = response.json()["id"]

@given("I have a wrong id")
def step_have_wrong_id(context):
    """Используем id, которого нет"""
    context.note_id = 99999

# WHEN

@when("I send the request for creating a new note")
def step_create_note(context):
    """Отправляем POST-запрос на создание заметки"""
    context.response = api.create_note(context.note_data)

@when("I send the request for getting the note list")
def step_get_note_list(context):
    """Отправляем Get запрос на получение всех тзаметок"""
    context.response = api.get_all_notes()

@when("I send the request for getting the note")
def step_get_note(context):
    """Отправляем GET-запрос по ID"""
    context.response = api.get_note_by_id(context.note_id)

@when("I send the request for editing the note")
def step_update_note(context):
    """Отправляем PUT запрос на обновление"""
    new_data = NoteFactory.create_note(title="Updated", content="New")
    context.response = api.update_note(context.note_id, new_data)

@when("I send the request for deleting the note")
def step_delete_note(context):
    """Отправляем DELETE-запрос на удаление"""
    context.response = api.delete_note(context.note_id)

# THEN

@then("The response status code should be 200")
def step_check_200(context):
    """Проверяем, что статус 200"""
    assert context.response.status_code == 200, f"Expected 200, got {context.response.status_code}"


@then("The response status code should be 404")
def step_check_404(context):
    """Проверяем, что статус 404"""
    assert context.response.status_code == 404, f"Expected 404, got {context.response.status_code}"

@then("The response status code should be 422")
def step_check_422(context):
    """Проверяем, что статус 422"""
    assert context.response.status_code == 422, f"Expected 422, got {context.response.status_code}"