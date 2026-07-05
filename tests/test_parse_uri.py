import base64
import json
import os
import types

_src = open(os.path.join(os.path.dirname(__file__), "..", "tools", "podkop-ctl", "files", "podkop-ctl")).read()
_mod = types.ModuleType("podkop_ctl")
exec(compile(_src, "podkop-ctl", "exec"), _mod.__dict__)
parse_uri = _mod.parse_uri

class TestParseUri:
	def test_vless(self):
		uri = "vless://uuid@1.2.3.4:443?type=tcp&security=reality#myserver"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "vless"
		assert r["host"] == "1.2.3.4"
		assert r["port"] == 443
		assert r["name"] == "myserver"
		assert r["raw"] == uri

	def test_trojan(self):
		uri = "trojan://password@example.com:443#home"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "trojan"
		assert r["host"] == "example.com"
		assert r["port"] == 443
		assert r["name"] == "home"

	def test_hy2(self):
		uri = "hy2://password@1.2.3.4:8443?sni=example.com#fast"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "hy2"
		assert r["port"] == 8443

	def test_hysteria2_alias(self):
		uri = "hysteria2://password@1.2.3.4:8443#test"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "hysteria2"

	def test_vmess(self):
		payload = {"add": "1.2.3.4", "port": "8080", "ps": "vmess-server", "id": "uuid", "aid": 0}
		encoded = base64.b64encode(json.dumps(payload).encode()).decode()
		uri = f"vmess://{encoded}"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "vmess"
		assert r["host"] == "1.2.3.4"
		assert r["port"] == 8080
		assert r["name"] == "vmess-server"

	def test_vmess_invalid_base64(self):
		r = parse_uri("vmess://notvalidbase64!!!")
		assert r is None

	def test_ss_modern(self):
		uri = "ss://method:password@1.2.3.4:8388#shadowsocks"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "ss"
		assert r["host"] == "1.2.3.4"
		assert r["port"] == 8388
		assert r["name"] == "shadowsocks"

	def test_ss_legacy_base64(self):
		inner = "chacha20-ietf-poly1305:mypassword@1.2.3.4:8388"
		encoded = base64.b64encode(inner.encode()).decode().rstrip("=")
		uri = f"ss://{encoded}#legacy"
		r = parse_uri(uri)
		assert r is not None
		assert r["scheme"] == "ss"
		assert r["host"] == "1.2.3.4"
		assert r["port"] == 8388

	def test_unknown_scheme(self):
		assert parse_uri("http://example.com") is None

	def test_empty(self):
		assert parse_uri("") is None
		assert parse_uri(None) is None

	def test_no_scheme(self):
		assert parse_uri("just-some-text") is None

	def test_name_url_encoded(self):
		uri = "vless://uuid@1.2.3.4:443#%D0%A1%D0%B5%D1%80%D0%B2%D0%B5%D1%80"
		r = parse_uri(uri)
		assert r is not None
		assert r["name"] == "Сервер"

	def test_no_fragment(self):
		uri = "vless://uuid@1.2.3.4:443?type=tcp"
		r = parse_uri(uri)
		assert r is not None
		assert r["name"] == ""
