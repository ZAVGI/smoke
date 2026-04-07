def visibility_of_element_located(locator):
    def _predicate(driver):
        by, value = locator
        element = driver.find_element(by, value)
        return element if element.is_displayed() else False

    return _predicate
