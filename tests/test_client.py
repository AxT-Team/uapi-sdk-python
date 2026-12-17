from uapi import UapiClient

def test_smoke():
    c = UapiClient("https://uapis.cn")
    assert hasattr(c, "ai_and_models")
