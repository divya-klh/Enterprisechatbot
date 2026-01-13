from chatbot.chat_logic import find_reply
from chatbot.company_data import COMPANY_INFO
from chatbot.response_rules import CHAT_RULES


def test_empty_input():
    result = find_reply("", CHAT_RULES, COMPANY_INFO)
    assert result == "Please type something."


def test_whitespace_input():
    result = find_reply("   ", CHAT_RULES, COMPANY_INFO)
    assert result == "Please type something."


def test_long_input():
    long_text = "a" * 600
    result = find_reply(long_text, CHAT_RULES, COMPANY_INFO)
    assert "keep it short" in result.lower()


def test_greeting():
    result = find_reply("hi", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["welcome_message"]


def test_services():
    result = find_reply("what services do you offer", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["info"]["services"]


def test_contact():
    result = find_reply("contact details", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["info"]["contact"]


def test_location():
    result = find_reply("where are you located", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["info"]["location"]


def test_hours():
    result = find_reply("working hours", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["info"]["hours"]


def test_case_insensitive():
    result = find_reply("HELLO", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["welcome_message"]


def test_punctuation_handling():
    result = find_reply("services???", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["info"]["services"]


def test_partial_word_not_matching():
    result = find_reply("shipment", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["default_reply"]


def test_unknown_question():
    result = find_reply("tell me about investors", CHAT_RULES, COMPANY_INFO)
    assert result == COMPANY_INFO["default_reply"]
