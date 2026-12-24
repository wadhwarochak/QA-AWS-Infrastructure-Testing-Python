
from src.utilities.config_loader import (
    load_config,
    get_aws_region
)


def test_project_name():
    config = load_config()
    assert config["project"]["name"] == (
        "QA-AWS-Infrastructure-Testing-Python"
    )


def test_aws_region():
    assert get_aws_region() == "ap-south-1"


def test_all_aws_services_enabled():
    config = load_config()

    services = config["services"]

    assert len(services) == 6

    for service, settings in services.items():
        assert settings["enabled"] is True


def test_reporting_configuration():
    config = load_config()

    assert config["reporting"]["format"] == "html"
    assert config["reporting"]["output_directory"] == "reports"
