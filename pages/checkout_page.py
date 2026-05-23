class CheckoutPage:
    def __init__(self, page):
        self.page = page

    def checkout(self, fname, lname, zipc):
        self.page.locator("#checkout").click()
        self.page.locator("#first-name").fill(fname)
        self.page.locator("#last-name").fill(lname)
        self.page.locator("#postal-code").fill(zipc)
        self.page.locator("#continue").click()
        self.page.screenshot(path="reports/order_summary.png")
        self.page.locator("#finish").click()
        return self.page.locator(".complete-header").inner_text()