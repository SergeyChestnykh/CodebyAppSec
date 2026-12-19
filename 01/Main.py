import re


def validate_password(password: str) -> tuple[bool, str]:
    password = password.replace(" ", "")
    if len(password) < 8:
        return False, password
    is_valid = all([
        re.search(r"[A-Z]", password),
        re.search(r"[a-z]", password),
        re.search(r"\d", password),
        re.search(r"[!@#$%^&*]", password)
    ])
    if not is_valid:
        return False, password

    return True, password


def scan_ports(port: int) -> str:
    vulnerable_ports = [23, 135]
    save_ports = [80, 22, 443, 21, 3389]
    if port in vulnerable_ports:
        return f"Port {port} is OPEN and considered VULNERABLE!"
    elif port in save_ports:
        return f"Port {port} is OPEN."
    else:
        return f"Port {port} is closed."


def find_suspicious_activity(logs: list[str]) -> tuple[list[str], list[str]]:
    scanners = []
    suspicious = []

    for i in logs:
        code = i.split()[-1]
        if "404" == code:
            scanners.append(i.split()[0])
        if "403" == code:
            suspicious.append(i.split()[0])

    return list(set(scanners)), list(set(suspicious))


def create_user(username: str, password: str) -> dict:
    account = {
        "username": username,
        "password_hash": hash(password),
        "failed_login_attempts": 0,
        "is_locked": False
    }
    return account


def authenticate_user(user: dict, input_password: str) -> str:
    if user["is_locked"]:
        return "Account locked"

    if hash(input_password) == user["password_hash"]:
        user["failed_login_attempts"] = 0
        return "Login successful"

    user["failed_login_attempts"] += 1
    if user["failed_login_attempts"] >= 3:
        user["is_locked"] = True
    return "Invalid password"


def test_auth():
    # valid
    user = create_user("user", "pass")
    assert authenticate_user(user, "pass") == "Login successful"
    # 1 wrong attempt
    user = create_user("user", "pass")
    assert authenticate_user(user, "pass1") == "Invalid password"
    assert user["failed_login_attempts"] == 1
    assert user["is_locked"] == False
    assert authenticate_user(user, "pass") == "Login successful"
    assert user["failed_login_attempts"] == 0
    # 3 wrong attempts
    user = create_user("user", "pass")
    assert authenticate_user(user, "pass1") == "Invalid password"
    assert user["failed_login_attempts"] == 1
    assert user["is_locked"] == False
    assert authenticate_user(user, "pass2") == "Invalid password"
    assert user["failed_login_attempts"] == 2
    assert user["is_locked"] == False
    assert authenticate_user(user, "pass3") == "Invalid password"
    assert user["failed_login_attempts"] == 3
    assert user["is_locked"] == True
    assert authenticate_user(user, "pass4") == "Account locked"


def test_validate_pass():
    # check validate_password
    assert validate_password("hello")[0] == False  # short pass
    assert validate_password("HelloWorld1")[0] == False  # without symbol
    assert validate_password("helloworld1!")[0] == False  # without big letter
    assert validate_password("HELLOWORLD1!")[0] == False  # without small letter
    assert validate_password("HELLOWORLD!")[0] == False  # without number
    assert validate_password("Hello     1! ")[0] == False  # good short pass
    assert validate_password("Hello World1! ")[0] == True  # good pass
    assert validate_password("Hello World1! ")[1] == "HelloWorld1!"  # good pass


def test_ports():
    # check ports
    assert scan_ports(80) == "Port 80 is OPEN."
    assert scan_ports(443) == "Port 443 is OPEN."
    assert scan_ports(23) == "Port 23 is OPEN and considered VULNERABLE!"
    assert scan_ports(2131) == "Port 2131 is closed."


def test_logs():
    # check logs
    logs = [
        "192.168.1.1 - - [01/Jan/2024] 'GET /index.html HTTP/1.1' 200",
        "10.0.0.5 - - [01/Jan/2024] 'POST /login.php HTTP/1.1' 404",
        "192.168.1.1 - - [01/Jan/2024] 'GET /admin/panel HTTP/1.1' 403",
        "192.168.1.1 - - [01/Jan/2024] 'GET /admin/panel HTTP/1.1' 403",
        "10.0.0.5 - - [01/Jan/2024] 'GET /index.html HTTP/1.1' 200",
        "192.168.1.1 - - [01/Jan/2024] 'POST /login.php HTTP/1.1' 200"
    ]
    scanners, suspicious = find_suspicious_activity(logs)
    assert "10.0.0.5" in scanners
    assert "192.168.1.1" in suspicious


if __name__ == '__main__':
    test_validate_pass()

    test_ports()

    test_logs()

    test_auth()
