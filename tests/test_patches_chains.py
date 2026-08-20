import pytest

from wgus import PatchesChains, get_patches_chains

# What WGUS answers for an application that moved to another host, verbatim from
# wgus-wotct.wargaming.net for WOT.CT.PRODUCTION.
REDIRECT_RESPONSE = """<?xml version="1.0" encoding="UTF-8"?>
<protocol name="patches_chain" version="1.11">
    <changed_game_info>
        <redirect_url>https://wgus-eu.wargaming.net</redirect_url>
    </changed_game_info>
</protocol>
"""


@pytest.mark.asyncio
async def test_get_patches_chains():
    await get_patches_chains("wgus-woteu.wargaming.net", "WOT.EU.PRODUCTION")


def test_parse_redirect_response():
    chains = PatchesChains.parse(REDIRECT_RESPONSE)
    assert chains.changed_game_info is not None
    assert chains.changed_game_info.redirect_url == "https://wgus-eu.wargaming.net"
    assert chains.patches_chain == []
    assert chains.version_name is None
