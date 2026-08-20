import pytest
import allure
from data.test_data import OrderData

@allure.epic("Главная страница")
@allure.feature("Раздел 'Вопросы о важном'")
class TestHomePage:

    @allure.title("Проверка, что ответ в аккордеоне становится виден после клика на вопрос")
    @allure.description("Проверка, что при клике на вопрос открывается блок с ответом")
    @pytest.mark.parametrize("question_index, expected_answer",
        [(i, OrderData.FAQ_DATA[i][1]) for i in range(len(OrderData.FAQ_DATA))],
        ids=[f"question_{i+1}" for i in range(len(OrderData.FAQ_DATA))]
    )
    def test_accordion_answer_is_visible(self, home_page, question_index, expected_answer):
        home_page.click_accordion_question(question_index)

        assert home_page.is_accordion_answer_visible(question_index), f"Ответ на вопрос {question_index+1} не виден"

    @allure.title("Проверка текста ответа в аккордеоне")
    @allure.description("Проверка, что текст открывшегося ответа соответствует ожидаемому")
    @pytest.mark.parametrize("question_index, expected_answer",
        [(i, OrderData.FAQ_DATA[i][1]) for i in range(len(OrderData.FAQ_DATA))],
        ids=[f"question_{i+1}" for i in range(len(OrderData.FAQ_DATA))]
    )
    def test_accordion_answer_text(self, home_page, question_index, expected_answer):
        home_page.click_accordion_question(question_index)
        actual_answer = home_page.get_accordion_answer_text(question_index)

        assert actual_answer == expected_answer, f"Ожидался ответ: '{expected_answer}', получен: '{actual_answer}'"
    
    @allure.title("Проверка количества вопросов в аккордеоне")
    @allure.description("Проверка, что в аккордеоне 8 вопросов")
    def test_accordion_questions_count(self, home_page):
        questions = home_page.get_all_question_texts()
        assert len(questions) == 8, f"Ожидалось 8 вопросов, получено {len(questions)}"