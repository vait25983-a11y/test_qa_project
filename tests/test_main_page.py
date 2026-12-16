import allure


@allure.feature("Stardew Valley Wiki")
class TestMainPage:

    @allure.story("Открытие главной страницы")
    def test_open_main_page(self, driver):
        """Просто открываем сайт и проверяем заголовок."""
        driver.get("http://ru.stardewvalleywiki.com")
        assert driver.title != "", "Заголовок страницы пустой"
        assert "Stardew" in driver.title, (
            f"Неожиданный заголовок: {driver.title}"
        )
