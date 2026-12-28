import pytest
from task49 import Task, task_from_dict
from task50 import TaskManager


def make_manager():
    m = TaskManager()
    m.add("Купить хлеб", 2)
    m.add("Сдать отчёт", 1)
    m.add("Позвонить маме", 3)
    m.add("Купить молоко", 1)
    m.mark_done(2)
    return m


def ids(lst):
    return [t.id for t in lst]

def test_task_init_strips_title():
    task = Task(1, "  Купить хлеб ", 2)
    assert task.title == "Купить хлеб" and not task.done

def test_task_empty_title():
    with pytest.raises(ValueError, match="название не может быть пустым"):
        Task(1, "", 9)

def test_task_bad_priority():
    with pytest.raises(ValueError, match="приоритет должен быть от 1 до 3"):
        Task(1, "title", 0)

    with pytest.raises(ValueError, match="приоритет должен быть от 1 до 3"):
        Task(1, "title", 4)

def test_task_mark_done_and_str():
    task = Task(1, "title", 1)
    assert task.__str__() == f"[ ] 1. title (приоритет 1)"
    task.mark_done()
    assert task.__str__() == f"[x] 1. title (приоритет 1)"

def test_task_dict_roundtrip():
    t = Task(1, "title", 1)

    assert task_from_dict(t.to_dict()).to_dict() == t.to_dict()

    with pytest.raises(ValueError, match="неверные данные задачи"):
        task_from_dict({})

    with pytest.raises(ValueError, match="неверные данные задачи"):
        task_from_dict(None)

def test_manager_add_and_next_id():
    m = TaskManager()
    m.add("Купить хлеб", 2)
    m.add("Сдать отчёт", 1)
    m.add("Позвонить маме", 3)
    assert ids(m.tasks) == [1, 2, 3]
    m.delete(2)
    assert m.next_id() == 4

def test_manager_mark_done_and_delete():
    m = TaskManager()
    m.add("Купить хлеб", 2)
    m.add("Сдать отчёт", 1)
    assert m.mark_done(1) is True
    assert m.mark_done(99) is False

    assert m.get(1).done is True

    m.delete(1)

    assert 1 not in ids(m.tasks)

def test_manager_filter_and_sort():
    m = make_manager()
    filtered = m.filter_tasks(status="pending", priority=1)

    assert ids(filtered) == [4]

    sorted_tasks = m.sort_tasks("title")

    assert ids(sorted_tasks) == [4, 1, 3, 2]

    assert ids(m.tasks) == [1, 2, 3, 4]