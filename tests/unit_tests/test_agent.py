import pytest
from gui.app import handle_agent_message


def test_agent_add_secret_word_response():
    """
    Validate that the AI agent correctly guides the user when they ask
    about adding a secret word. This ensures the system meets the
    requirement for clear instructions on blacklist management.
    """
    response = handle_agent_message("How do I add a secret word?")
    print("AI response (add):", response)
    assert "add a secret word" in response.lower()


def test_agent_explains_why_masking_happens():
    """
    Validate that the AI agent explains why content is masked when the
    user asks 'why'. This ensures transparency in the masking logic,
    which is a core stakeholder requirement.
    """
    response = handle_agent_message("Why was this masked?")
    print("AI response (why):", response)
    assert "masked" in response.lower()
    assert "blacklist" in response.lower() or "sensitive" in response.lower()


def test_agent_explains_how_system_works():
    """
    Validate that the AI agent provides a clear explanation of how the
    masking system works when the user asks 'how'. This supports the
    requirement for user education and system clarity.
    """
    response = handle_agent_message("How does this system work?")
    print("AI response (how):", response)
    assert "masking" in response.lower()
    assert "add secret words" in response.lower()


def test_agent_help_request():
    """
    Validate that the AI agent offers guidance when the user explicitly
    asks for help. This ensures the agent fulfills the requirement of
    assisting users with security and masking tasks.
    """
    response = handle_agent_message("Help me please")
    print("AI response (help):", response)
    assert "guide" in response.lower() or "help" in response.lower()


def test_agent_fallback_response():
    """
    Validate that the AI agent provides a safe and informative fallback
    message when the input does not match any known intent. This ensures
    the system behaves predictably and supports users even with unclear
    queries.
    """
    response = handle_agent_message("blabla123")
    print("AI response (fallback):", response)
    assert "didn't fully understand" in response.lower()
    assert "masking" in response.lower()
