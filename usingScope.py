#making use of scope in fixtures
import pytest


@pytest.fixture(scope="module")
def queue():
    return []

@pytest.fixture
def enqueue(queue):
    queue.append("Apple")
    queue.append("Banana")


class TestModule:
    def test_Module(self,queue):
        assert queue == ["Apple","Banana"]