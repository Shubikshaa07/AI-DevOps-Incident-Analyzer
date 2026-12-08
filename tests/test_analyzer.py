
from app.log_analyzer import analyze_log


def test_missing_dependency():
    result = analyze_log("ModuleNotFoundError: No module named requests")

    assert result["error_type"] == "Missing Python Dependency"


def test_syntax_error():
    result = analyze_log("SyntaxError: invalid syntax")

    assert result["error_type"] == "Python Syntax Error"


def test_permission_error():
    result = analyze_log("PermissionError: Access denied")

    assert result["error_type"] == "Permission Error"


def test_connection_error():
    result = analyze_log("ConnectionError: Connection refused")

    assert result["error_type"] == "Connection Error"


def test_unknown_error():
    result = analyze_log("Something went wrong")

    assert result["error_type"] == "Unknown Error"
