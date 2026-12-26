import pytest
from tasks import create_task, next_id, mark_done, delete_task, filter_tasks, sort_tasks


def make_tasks():
    return [
        {"id": 1, "title": "Купить хлеб", "priority": 2, "done": False},
        {"id": 2, "title": "Сдать отчёт", "priority": 1, "done": True},
        {"id": 3, "title": "Позвонить маме", "priority": 3, "done": False},
        {"id": 4, "title": "Купить молоко", "priority": 1, "done": False},
    ]


def ids(lst):
    return [t["id"] for t in lst]


def test_next_id_empty():
    assert next_id([]) == 1


def test_create_task_empty_title():
    tasks = []
    with pytest.raises(ValueError, match="название не может быть пустым"):
        create_task(tasks, "   ", 1)
    assert tasks == []

def test_next_id_with_gap():
    assert next_id([{"id": 1}, {"id": 3}]) == 4
    assert next_id([{"id": 5}, {"id": 2}]) == 6

def test_create_task():
    tasks = []
    result = create_task(tasks, "  Купить хлеб ", 2)
    assert tasks == [{"id": 1, "title": "Купить хлеб", "priority": 2, "done": False}]
    assert result == {"id": 1, "title": "Купить хлеб", "priority": 2, "done": False}
    result = create_task(tasks, "Поиграть с котом", 1)
    assert result == {"id": 2, "title": "Поиграть с котом","priority": 1, "done": False}
    assert tasks == [{"id": 1, "title": "Купить хлеб", "priority": 2, "done": False}, {"id": 2, "title": "Поиграть с котом","priority": 1, "done": False}]

def test_create_task_bad_priority():
    tasks = []
    with pytest.raises(ValueError, match="приоритет должен быть от 1 до 3"):
        create_task(tasks, "Чиназик", 0)
    assert tasks == []
    with pytest.raises(ValueError, match="приоритет должен быть от 1 до 3"):
        create_task(tasks, "Чиназес", 4)
    assert tasks == []

def test_mark_done():
    tasks = make_tasks()
    assert mark_done(tasks, 1) is True
    assert tasks[0]["done"] is True
    assert mark_done(tasks, 99) is False

def test_delete_task():
    tasks = make_tasks()
    assert delete_task(tasks, 3) is True
    assert ids(tasks) == [1, 2, 4]
    assert delete_task(tasks, 99) is False

def test_filter_and_sort():
    tasks = make_tasks()
    assert ids(filter_tasks(tasks, status="pending", priority=1)) == [4]
    assert ids(sort_tasks(tasks, by="title")) == [4, 1, 3, 2]
    assert ids(tasks) == [1, 2, 3, 4]
    with pytest.raises(ValueError, match="неизвестный статус"):
        filter_tasks(tasks, status="xxx")
