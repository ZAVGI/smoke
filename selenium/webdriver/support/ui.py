import time


class WebDriverWait:
    def __init__(self, driver, timeout):
        self.driver = driver
        self.timeout = timeout

    def until(self, method):
        end = time.time() + self.timeout
        while time.time() < end:
            result = method(self.driver)
            if result:
                return result
            time.sleep(0.05)
        raise TimeoutError("Element was not visible in time")
