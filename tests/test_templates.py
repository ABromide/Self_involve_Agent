from self_involve_agent.template_manager import TemplateManager


def test_default_system_prompt_is_loaded_from_template() -> None:
    templates = TemplateManager()

    prompt = templates.system_prompt()

    assert "中文助手" in prompt
    assert "current_time" in prompt
    assert len(templates.system_prompt_sha256()) == 64
