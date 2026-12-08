def analyze_log(log_content):

    if "ModuleNotFoundError" in log_content:
        return {
            "error_type": "Missing Python Dependency",
            "root_cause": "A required Python package is not installed.",
            "solution": "Check requirements.txt and install the missing package."
        }

    elif "SyntaxError" in log_content:
        return {
            "error_type": "Python Syntax Error",
            "root_cause": "The Python code contains invalid syntax.",
            "solution": "Review the code for syntax mistakes."
        }

    elif "PermissionError" in log_content:
        return {
            "error_type": "Permission Error",
            "root_cause": "The process does not have sufficient permissions.",
            "solution": "Check file permissions and access rights."
        }

    elif "ConnectionError" in log_content:
        return {
            "error_type": "Connection Error",
            "root_cause": "The application could not establish a connection.",
            "solution": "Check network connectivity and service availability."
        }

    else:
        return {
            "error_type": "Unknown Error",
            "root_cause": "The system could not identify the failure.",
            "solution": "Review the Jenkins build log manually."
        }
