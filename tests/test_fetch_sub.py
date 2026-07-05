import base64
import os
import types
import urllib.error
from unittest.mock import patch, MagicMock

_src = open(os.path.join(os.path.dirname(__file__), "..", "tools", "podkop-ctl", "files", "podkop-ctl")).read()
_mod = types.ModuleType("podkop_ctl")
exec(compile(_src, "podkop-ctl", "exec"), _mod.__dict__)
fetch_sub = _mod.fetch_sub
parse_uri = _mod.parse_uri

def _mock_response(content: bytes):
	cm = MagicMock()
	cm.__enter__ = lambda s: s
	cm.__exit__ = MagicMock(return_value=False)
	cm.read = MagicMock(return_value=content)
	return cm

class TestFetchSub:
	def test_plain_text(self):
		lines = "vless://uuid@1.2.3.4:443#s1\ntrojan://pwd@5.6.7.8:443#s2\n"
		with patch("urllib.request.urlopen", return_value=_mock_response(lines.encode())):
			result = fetch_sub("http://fake/sub")
		assert len(result) == 2
		assert result[0].startswith("vless://")
		assert result[1].startswith("trojan://")

	def test_base64_encoded(self):
		lines = "vless://uuid@1.2.3.4:443#s1\nhy2://pwd@9.9.9.9:8443#s2"
		encoded = base64.b64encode(lines.encode())
		with patch("urllib.request.urlopen", return_value=_mock_response(encoded)):
			result = fetch_sub("http://fake/sub")
		assert len(result) == 2

	def test_empty_lines_stripped(self):
		content = "\nvless://uuid@1.2.3.4:443#s1\n\n\ntrojan://pwd@5.6.7.8:443#s2\n\n"
		with patch("urllib.request.urlopen", return_value=_mock_response(content.encode())):
			result = fetch_sub("http://fake/sub")
		assert len(result) == 2

	def test_network_error(self):
		with patch("urllib.request.urlopen", side_effect=urllib.error.URLError("connection refused")):
			try:
				fetch_sub("http://fake/sub")
				assert False, "should raise"
			except RuntimeError as e:
				assert "fetch failed" in str(e)

	def test_parse_after_fetch(self):
		lines = "vless://uuid@1.2.3.4:443#ok\ninvalid-line\nhttp://not-proxy.com"
		with patch("urllib.request.urlopen", return_value=_mock_response(lines.encode())):
			uris = fetch_sub("http://fake/sub")
		proxies = [p for p in (parse_uri(u) for u in uris) if p]
		assert len(proxies) == 1
		assert proxies[0]["scheme"] == "vless"
