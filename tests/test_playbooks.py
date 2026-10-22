"""The plugin's system Playbook: shipped in the package, declared on the plugin, and well formed by the SDK's own rules."""

import re
from importlib import resources

import pytest
from marvin_integration_sdk import check_playbook, playbook_warnings
from marvin_integration_sdk.testing import PluginPlaybooksContract

import marvin_storage_s3
from marvin_storage_s3 import plugin as make_plugin


class TestPluginPlaybooks(PluginPlaybooksContract):
    @pytest.fixture
    def plugin(self):
        return make_plugin()


def test_the_plugin_gives_every_workspace_the_bucket_playbook():
    [blueprint] = make_plugin().playbooks
    assert (blueprint.kind, blueprint.slug, blueprint.payload["scope"]) == ("playbook", "s3-workspace-bucket", "system")
    assert check_playbook(blueprint, make_plugin(), scope="system") == []
    assert playbook_warnings(blueprint) == []
    assert set(blueprint.payload["files"]) == {"references/failures.md"}


def test_the_name_starts_with_the_plugin_slug_and_it_is_manual_only():
    [blueprint] = make_plugin().playbooks
    skill = blueprint.payload["skill_md"]
    assert blueprint.slug.startswith(f"{make_plugin().slug}-")
    assert "disable-model-invocation" not in skill  # no key means manual-only (Rule 5)
    assert "allowed-tools" not in skill  # Rule 6
    assert "compose_entry" not in skill and "revise_entry" not in skill  # it drafts nothing; Rule 7


def test_the_playbook_ships_as_package_data():
    """The folder is read from the installed package (hatch ships everything under the package), so it must be there as files."""
    root = resources.files(marvin_storage_s3).joinpath("playbooks", "s3-workspace-bucket")
    assert root.joinpath("SKILL.md").is_file() and root.joinpath("references", "failures.md").is_file()


def test_every_manual_page_it_cites_is_one_core_ships():
    """Core's manual has the page and sections the Playbook sends the agent to (checked there too, against the real manual)."""
    [blueprint] = make_plugin().playbooks
    cited = re.findall(r"`path` `([^`]+)` and `section`\s+`([^`]+)`", blueprint.payload["skill_md"])
    assert cited and {path for path, _ in cited} == {"workspace-storage.md"}
    assert {section for _, section in cited} <= {"how-it-behaves", "setting-up-a-bucket-cloudflare-r2"}
