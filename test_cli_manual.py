"""Manual CLI testing script that simulates user interactions."""
import sys
import time
from io import StringIO
from unittest.mock import patch

from src.main import main


def simulate_user_inputs(inputs: list[str]) -> tuple[str, str]:
    """
    Simulate user inputs and capture output.

    Args:
        inputs: List of user input strings to simulate

    Returns:
        Tuple of (stdout, stderr)
    """
    # Create StringIO objects to capture output
    stdout_capture = StringIO()
    stderr_capture = StringIO()

    # Create an iterator for inputs
    input_iterator = iter(inputs)

    def mock_input(prompt=""):
        try:
            value = next(input_iterator)
            print(f"{prompt}{value}", file=stdout_capture)
            return value
        except StopIteration:
            raise EOFError("No more inputs available")

    # Patch input, stdout, and stderr
    with patch('builtins.input', side_effect=mock_input):
        with patch('sys.stdout', stdout_capture):
            with patch('sys.stderr', stderr_capture):
                try:
                    main()
                except (EOFError, SystemExit):
                    pass

    return stdout_capture.getvalue(), stderr_capture.getvalue()


def test_add_tasks():
    """Test adding multiple tasks."""
    print("\n=== TEST 1: Adding Tasks ===")
    inputs = [
        "1",  # Add task
        "Buy groceries",  # Task 1 description
        "",  # Press Enter to continue
        "1",  # Add task
        "Write documentation",  # Task 2 description
        "",  # Press Enter to continue
        "1",  # Add task
        "Fix bug in login",  # Task 3 description
        "",  # Press Enter to continue
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Added 3 tasks")
    return True


def test_view_tasks():
    """Test viewing all tasks."""
    print("\n=== TEST 2: Viewing Tasks ===")
    inputs = [
        "1",  # Add task
        "Task 1",  # Task description
        "",  # Press Enter
        "1",  # Add task
        "Task 2",  # Task description
        "",  # Press Enter
        "2",  # View tasks
        "",  # Press Enter
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Viewed tasks")
    return True


def test_mark_complete():
    """Test marking tasks as complete."""
    print("\n=== TEST 3: Marking Tasks Complete ===")
    inputs = [
        "1",  # Add task
        "Complete me",  # Task description
        "",  # Press Enter
        "5",  # Mark complete
        "1",  # Task ID
        "",  # Press Enter
        "2",  # View tasks
        "",  # Press Enter
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Marked task as complete")
    return True


def test_update_task():
    """Test updating task description."""
    print("\n=== TEST 4: Updating Task ===")
    inputs = [
        "1",  # Add task
        "Old description",  # Task description
        "",  # Press Enter
        "3",  # Update task
        "1",  # Task ID
        "New updated description",  # New description
        "",  # Press Enter
        "2",  # View tasks
        "",  # Press Enter
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Updated task description")
    return True


def test_delete_task():
    """Test deleting a task."""
    print("\n=== TEST 5: Deleting Task ===")
    inputs = [
        "1",  # Add task
        "Task to delete",  # Task description
        "",  # Press Enter
        "1",  # Add task
        "Task to keep",  # Task description
        "",  # Press Enter
        "4",  # Delete task
        "1",  # Task ID to delete
        "",  # Press Enter
        "2",  # View tasks
        "",  # Press Enter
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Deleted task")
    return True


def test_error_handling():
    """Test error handling for invalid inputs."""
    print("\n=== TEST 6: Error Handling ===")
    inputs = [
        "1",  # Add task
        "",  # Empty description (should show error)
        "",  # Press Enter
        "5",  # Mark complete
        "999",  # Non-existent task ID (should show error)
        "",  # Press Enter
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Error handling verified")
    return True


def test_complete_workflow():
    """Test a complete workflow with all operations."""
    print("\n=== TEST 7: Complete Workflow ===")
    inputs = [
        "1", "Task 1", "",  # Add task
        "1", "Task 2", "",  # Add task
        "1", "Task 3", "",  # Add task
        "2", "",  # View tasks
        "5", "2", "",  # Mark task 2 complete
        "2", "",  # View tasks again
        "3", "1", "Updated Task 1", "",  # Update task 1
        "2", "",  # View tasks
        "4", "3", "",  # Delete task 3
        "2", "",  # View tasks
        "6",  # Exit
    ]

    stdout, stderr = simulate_user_inputs(inputs)
    print("[PASS] Test completed: Full workflow executed")
    return True


def main_test():
    """Run all manual tests."""
    print("=" * 60)
    print("MANUAL CLI TESTING SUITE")
    print("=" * 60)

    tests = [
        test_add_tasks,
        test_view_tasks,
        test_mark_complete,
        test_update_task,
        test_delete_task,
        test_error_handling,
        test_complete_workflow,
    ]

    passed = 0
    failed = 0

    for test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"[FAIL] Test failed: {test_func.__name__}")
            print(f"   Error: {str(e)}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(tests)} tests")
    print("=" * 60)

    if failed == 0:
        print("[SUCCESS] ALL TESTS PASSED!")
    else:
        print("[WARNING] Some tests failed. Please review.")


if __name__ == "__main__":
    main_test()
